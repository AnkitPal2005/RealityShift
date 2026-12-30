"""Reality Shift Short - "Badgam 1947: Haath Par Plaster, Phir Bhi Morche Par" (Maj Somnath Sharma). PAPER CUT-OUT, 10 scenes.

  1. hook    - The Major's plastered left arm; he walks to the front with his men
  2. badgam  - Staff map: Badgam beside Srinagar, 3 NOV 1947
  3. ghera   - A small company behind a stone wall, attackers from both sides
  4. adda    - Behind them: the Srinagar airfield, Dakotas on the strip
  5. magazine- Under fire he fills magazines and hands them to the gunner
  6. sandesh - Brigade HQ at night, the signaller hears the last message
  7. inch    - "50 yards" ... "not one inch"
  8. gola    - A mortar bomb falls on the post; smoke, his cap on the stones
  9. chhe    - The enemy is held six hours; help lands
 10. end     - First Param Vir Chakra; one word for him

Facts: see SOURCES. The enemy's number is disputed (500/700/1000), so the voice says "hundreds". Which arm: left, in plaster.
"""

from core import delivery
from shorts.jan27_kit import *  # noqa: F401,F403
from shorts.garibpur_1971 import flag
from shorts.rezang_la_1962 import pvc_medal
from shorts.walong_1962 import ammo_box, bomb_arc, calendar, dakota, peaks, sangar

TOPIC = "SOMNATH SHARMA BADGAM 1947 FIRST PARAM VIR CHAKRA PLASTER HAND"
OUTPUTS = {"edge": "somnath_sharma_1947_short.mp4", "files": "somnath_sharma_1947_short.mp4"}
LEGO = {"header": "paper", "caption": "paper_none", "transition": "tear", "palette": "amber", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.40
TAIL_PAD = 0.22
END_HOLD = 1.6
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 90
MUSIC_STYLE = "tension"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 42.0

SOURCES = [
    "Wikipedia, 'Somnath Sharma': 4 Kumaon, left hand in plaster from a hockey injury, insisted on going with his company; Badgam, "
    "3 November 1947; filled magazines and handed them to his men; killed by a mortar shell; first Param Vir Chakra.",
    "Wikipedia, 'Battle of Badgam': the stand kept the attackers from the Srinagar airfield while reinforcements arrived.",
    "honourpoint.in profile of Major Somnath Sharma: last message to brigade HQ - the enemy only 50 yards away, 'I shall not withdraw "
    "an inch'; the enemy advance was delayed for six hours.",
]

SPEC = [
    spec("hook", "The Major's plastered left arm; he walks to the front with his men",
         [("बाएं हाथ पर प्लास्टर चढ़ा था।", "BAAYEIN HAATH PAR PLASTER CHADHA THA."),
          ("फिर भी, वे मोर्चे पर गए।", "PHIR BHI, WE MORCHE PAR GAYE.")], "hook", RED),
    spec("badgam", "Staff map: Badgam beside Srinagar, 3 November 1947",
         [("तीन नवंबर, उन्नीस सौ सैंतालीस।", "TEEN NOVEMBER, UNNEES SAU SAINTAALEES."),
          ("बड़गाम, कश्मीर।", "BADGAM, KASHMIR.")], "tell", GOLD),
    spec("ghera", "A small company behind a stone wall, attackers from both sides",
         [("मेजर सोमनाथ शर्मा की छोटी सी टुकड़ी को,", "MAJOR SOMNATH SHARMA KI CHHOTI SI TUKDI KO,"),
          ("सैकड़ों हमलावरों ने घेर लिया।", "SAIKDON HAMLAVARON NE GHER LIYA.")], "build", RED),
    spec("adda", "Behind them the Srinagar airfield, Dakotas on the strip",
         [("पीछे था,", "PEECHHE THA,"), ("श्रीनगर का हवाई अड्डा।", "SRINAGAR KA HAWAI ADDA.")], "build", SKY),
    spec("magazine", "Under fire he fills magazines and hands them to the gunner",
         [("गोलियां बरस रही थीं।", "GOLIYAN BARAS RAHI THIN."),
          ("और मेजर, खुद मैगज़ीन भरकर", "AUR MAJOR, KHUD MAGAZINE BHARKAR"),
          ("जवानों को दे रहे थे।", "JAWANON KO DE RAHE THE.")], "tell", SAFFRON),
    spec("sandesh", "Brigade HQ at night, the signaller hears the last message",
         [("फिर उनका आखिरी संदेश आया।", "PHIR UNKA AAKHRI SANDESH AAYA.")], "low", GOLD),
    spec("inch", "Fifty yards away; not one inch back",
         [("दुश्मन सिर्फ पचास गज़ दूर है।", "DUSHMAN SIRF PACHAAS GAZ DOOR HAI."),
          ("मैं एक इंच भी पीछे नहीं हटूंगा।", "MAIN EK INCH BHI PEECHHE NAHI HATUNGA.")], "punch", RED),
    spec("gola", "A mortar bomb falls on the post; smoke, his cap on the stones",
         [("कुछ देर बाद,", "KUCHH DER BAAD,"), ("एक गोला वहीं आ गिरा।", "EK GOLA WAHIN AA GIRA.")], "low", RED),
    spec("chhe", "The enemy is held for six hours; help lands",
         [("पर दुश्मन, छह घंटे रुका रहा।", "PAR DUSHMAN, CHHEH GHANTE RUKA RAHA."),
          ("और मदद पहुंच गई।", "AUR MADAD PAHUNCH GAYI.")], "tell", GREEN),
    spec("end", "First Param Vir Chakra; one word for him",
         [("वे बने, देश के पहले परमवीर।", "WE BANE, DESH KE PEHLE PARAMVEER."),
          ("उनके लिए, एक शब्द लिखिए।", "UNKE LIYE, EK SHABD LIKHIYE.")], "ask", SAFFRON),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {"PLASTER": GOLD, "BADGAM": SAFFRON, "SOMNATH": SAFFRON, "DUSHMAN": RED}

# ============================================================ cast
PLASTER = (hexc("#FFFFFF"), hexc("#ECE8DE"), hexc("#A8A294"))
DRAB = (hexc("#A89C6A"), hexc("#766A3E"), hexc("#393218"))
WOOL = (hexc("#9C8468"), hexc("#6A543C"), hexc("#30241A"))
fg.WHO.setdefault("sm_major", {"skin": fg.FAIR, "cloth": DRAB, "hat": "peaked", "hatc": DRAB, "band": "#5A4A2A", "tache": "#1C1614", "hair": "#1C1614",
                               "age": 0.1, "rank": True, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("sm_kumaoni", {"skin": fg.DEEP, "cloth": DRAB, "hat": "helmet", "hatc": fg.OLIVE, "tache": "#17131C", "hair": "#17131C", "age": 0.15,
                                 "iris": "#3A2414"})
fg.WHO.setdefault("sm_lmg", {"skin": fg.TAN, "cloth": DRAB, "hat": "helmet", "hatc": DRAB, "hair": "#17131C", "age": 0.0, "iris": "#4A3018"})
fg.WHO.setdefault("sm_sikh", {"skin": fg.TAN, "cloth": DRAB, "hat": "turban", "hatc": fg.OLIVE, "tache": "#17131C", "beard": "#1E181C", "hair": "#17131C",
                              "age": 0.3, "iris": "#3A2414"})
fg.WHO.setdefault("sm_signal", {"skin": fg.DEEP, "cloth": fg.OLIVE, "hat": "hair", "tache": "#17131C", "hair": "#17131C", "age": 0.05, "iris": "#3A2414"})
fg.WHO.setdefault("sm_brig", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "beret", "hatc": (hexc("#7A3A34"), hexc("#4A1C1A"), hexc("#1E0A0A")), "tache": "#6A625A",
                              "hair": "#5A544E", "age": 0.7, "rank": True, "iris": "#3A2414", "medals": 2})
fg.WHO.setdefault("sm_foe", {"skin": fg.TAN, "cloth": WOOL, "hat": "turban", "hatc": WOOL, "hair": "#17131C", "age": 0.3, "iris": "#3A2414"})


def major(ctx, x, y, s, tq, act="rest", mood="firm", seed=1, enter=None, side=-1, walk=False, pose=0.0):
    """Major Somnath Sharma, never mirrored: his LEFT arm (screen right) is in plaster and a sling. act: rest | mag | radio | point."""
    p = fg.WHO["sm_major"]

    def arms():
        el, wr, kind = {"rest": ((-118, -560), (-106, -446), "fist"), "mag": ((-170, -580), (-250 - 26 * pose, -640), "fist"),
                        "radio": ((-168, -610), (-84, -742), "fist"), "point": ((-190, -650), (-290, -720), "relaxed")}[act]
        fg.sleeve(ctx, p, (-88, -676), el, wr, kind, -1 if act != "rest" else 1)
        if act == "mag":
            magazine(ctx, wr[0] - 6, wr[1] - 40, 0.9)
        if act == "radio":
            rrect(ctx, wr[0] - 26, wr[1] - 84, 40, 110, 12)
            rgba(ctx, hexc("#20241C"))
            ctx.fill()
            line(ctx, [(wr[0] - 6, wr[1] + 24), (-150, -480), (-60, -300)], hexc("#141414"), 5)
        for a, b in (((-34, -738), (-6, -560)), ((44, -738), (120, -560))):       # sling
            line(ctx, [a, b], hexc("#F2ECDC"), 24)
            line(ctx, [a, b], hexc("#C8C0AC"), 3, 0.7)
        fg.tube(ctx, [(88, -676), (116, -620), (128, -566)], [27, 26, 25], p["cloth"])
        fg.hand(ctx, -34, -566, -math.pi / 2, p["skin"], "fist", 0.9, 1)
        fg.tube(ctx, [(132, -560), (60, -548), (-26, -564)], [36, 35, 30], PLASTER)
        for k in range(5):                                                     # bandage turns
            xx = 104 - 28 * k
            line(ctx, [(xx, -588), (xx - 12, -524)], hexc("#B8B2A2"), 3, 0.8)
    piece(ctx, lambda: person(ctx, x, y, s, tq, "sm_major", pose="none", mood=mood, walk=walk, arms=arms), x, y, tq, s=s, w=420, seed=seed, enter=enter, side=side)


# ============================================================ props
def magazine(ctx, x, y, s=1.0, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-24, 50), (-30, -30), (-14, -78), (28, -86), (24, -20), (26, 48)], hexc("#7C8494"), hexc("#20242C"), (-30, 0), (28, 0), k=0.1, w=2)
    line(ctx, [(-6, -82), (22, -88)], hexc("#E8B84A"), 12)
    ctx.restore()


def chinar(ctx, x, y, s, seed=0):
    """Autumn chinar: brown trunk, torn orange crown."""
    r = random.Random(seed)
    line(ctx, [(x, y), (x + 6 * s, y - 210 * s)], hexc("#4A3020"), 30 * s)
    line(ctx, [(x, y - 130 * s), (x - 70 * s, y - 240 * s)], hexc("#4A3020"), 14 * s)
    for k in range(9):
        cx, cy, rad = x + r.uniform(-120, 120) * s, y - r.uniform(230, 430) * s, r.uniform(70, 110) * s
        pts = [(cx + rad * r.uniform(0.82, 1.1) * math.cos(a * math.tau / 12), cy + rad * r.uniform(0.82, 1.1) * math.sin(a * math.tau / 12)) for a in range(12)]
        paper_poly(ctx, pts, ("#D8641E", "#E88A2A", "#B8441A", "#F0A83A")[k % 4], shadow=0.18, edge=k % 3 == 0, down=False)


def cap(ctx, x, y, s, ang=0.0):
    """His peaked cap lying on the stones."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-120, -40), (-130, -110), (0, -150), (130, -110), (120, -40)], DRAB[0], DRAB[2], (0, -150), (0, -40), k=0.14, w=2)
    form(ctx, [(-104, -52), (104, -52), (108, -14), (-108, -14)], hexc("#7A6A42"), hexc("#3A2E18"), (0, -52), (0, -14), k=0.05, w=2)
    form(ctx, [(-100, -16), (100, -16), (70, 22), (0, 34), (-70, 22)], hexc("#3A3026"), hexc("#0E0A08"), (0, -16), (0, 34), k=0.12, w=2)
    circle(ctx, 0, -66, 20, hexc("#E8B84A"))
    ctx.restore()


def wireless(ctx, x, y, s, tq):
    """1940s field wireless set: dials, a glowing valve window, a morse key."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-220, -260), (220, -260), (220, 0), (-220, 0)], hexc("#77805A"), hexc("#2C3220"), (0, -260), (0, 0), k=0.02, w=3)
    for k, dx in enumerate((-140, 0, 140)):
        circle(ctx, dx, -80, 44, hexc("#1A1C14"))
        circle(ctx, dx, -80, 34, hexc("#D8D0B0"))
        a = -1.6 + 1.1 * math.sin(tq * (5 + k) + k)
        line(ctx, [(dx, -80), (dx + 28 * math.cos(a), -80 + 28 * math.sin(a))], hexc("#C8241A"), 5)
    rrect(ctx, -180, -230, 360, 76, 8)
    rgba(ctx, hexc("#FFB23A"), 0.55 + 0.45 * abs(math.sin(tq * 11)))
    ctx.fill()
    for k in range(14):
        h = 8 + 24 * abs(math.sin(tq * 13 + k * 1.7))
        line(ctx, [(-160 + 25 * k, -192 - h), (-160 + 25 * k, -192 + h)], hexc("#5A2A08"), 7)
    ctx.restore()


def clock(ctx, x, y, r, hours):
    pc.disc(ctx, x, y, r, "#FFF8EA")
    ctx.arc(x, y, r, 0, math.tau)
    stroke(ctx, hexc("#5A3A1E"), r * 0.1)
    for k in range(12):
        a = k * math.tau / 12
        line(ctx, [(x + r * 0.76 * math.cos(a), y + r * 0.76 * math.sin(a)), (x + r * 0.88 * math.cos(a), y + r * 0.88 * math.sin(a))], hexc("#2A1E14"), r * 0.05)
    for a, ln, w, c in ((hours * math.tau / 12, 0.5, 0.09, "#2A1E14"), (hours * math.tau, 0.74, 0.05, "#C8241A")):
        line(ctx, [(x, y), (x + r * ln * math.sin(a), y - r * ln * math.cos(a))], hexc(c), r * w)
    circle(ctx, x, y, r * 0.08, hexc("#2A1E14"))


# ============================================================ paper worlds
def valley(ctx, tq, fire=0.0, trees=True):
    """The Kashmir valley in autumn; fire (0..1) turns the sky to battle dusk."""
    cols = tuple(mix(hexc(a), hexc(b), fire) for a, b in zip(("#6FA4C8", "#9CC4DA", "#CFE0E0", "#F4E8CC"), ("#4A1E2A", "#8A3A32", "#CC6A3A", "#F0A858")))
    pc.paper_sky(ctx, cols, seed=311, top=120, span=900)
    pc.disc(ctx, 850, 640, 78, mix(hexc("#FFF2C0"), hexc("#FFB45A"), fire))
    peaks(ctx, 1080, mix(hexc("#8CA0C0"), hexc("#5A3E54"), fire), 312, n=5, h=(200, 420), snowcol=mix(hexc("#F6FAFE"), hexc("#F2C0A0"), fire))
    pc.torn_layer(ctx, 1080, mix(hexc("#9A8A4A"), hexc("#6A4430"), fire), seed=313, amp=22, jag=4, shadow=0.25)
    if trees:
        for k, (x, s) in enumerate(((60, 0.8), (330, 0.55), (760, 0.6), (1030, 0.9))):
            chinar(ctx, x, 1230, s, seed=320 + k)
    pc.torn_layer(ctx, 1220, mix(hexc("#B89A4A"), hexc("#7A5030"), fire), seed=314, amp=12, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1450, mix(hexc("#A07E3E"), hexc("#5E3A24"), fire), seed=315, amp=12, jag=5, shadow=0.32)
    pc.torn_layer(ctx, 1690, mix(hexc("#7E5E30"), hexc("#44281A"), fire), seed=316, amp=10, jag=5, shadow=0.36)


def leaves(ctx, tq, n=20):
    pc.bits(ctx, tq, n=n, seed=33, cols=("#D8641E", "#E88A2A", "#F0A83A"), fall=140, drift=70, size=(7, 16))


def airfield(ctx, tq):
    """Srinagar airfield: valley mountains, a grass strip, a windsock and a control hut."""
    valley(ctx, tq, trees=False)
    pc.torn_layer(ctx, 1240, "#8A9A4E", seed=331, amp=6, jag=3, shadow=0.25)
    paper_poly(ctx, [(430, 1250), (640, 1250), (1300, 2300), (-250, 2300)], "#B8AC94", shadow=0.25, down=False)
    for k in range(6):
        q = k / 6
        y = lerp(1290, 1900, q * q)
        w = lerp(8, 34, q)
        paper_poly(ctx, [(536 - w / 2, y), (536 + w / 2, y), (536 + w * 0.7, y + 20 + 70 * q), (536 - w * 0.7, y + 20 + 70 * q)], "#F6F0E0", shadow=0.0, edge=False, down=False)
    paper_poly(ctx, [(40, 1330), (40, 1180), (150, 1120), (260, 1180), (260, 1330)], "#8A6A44", shadow=0.3, down=False)
    for x in (70, 170):
        rrect(ctx, x, 1210, 60, 50, 4)
        rgba(ctx, hexc("#FFE09A"))
        ctx.fill()
    line(ctx, [(980, 1420), (980, 1120)], hexc("#4A3A2A"), 10)
    sw = 16 * math.sin(tq * 5)
    for k in range(4):
        x0, x1 = 980 - 46 * k, 980 - 46 * (k + 1)
        paper_poly(ctx, [(x0, 1122 + sw * k / 4), (x1, 1128 + sw * (k + 1) / 4), (x1, 1172 - 4 * k + sw * (k + 1) / 4), (x0, 1182 - 4 * k + sw * k / 4)],
                   "#E0301E" if k % 2 == 0 else "#FFFFFF", shadow=0.1, edge=False, down=False)


def tent(ctx, tq):
    """Brigade HQ at night: canvas walls, a hanging lantern, a map board."""
    ctx.set_source_rgb(*hexc("#17110B"))
    ctx.paint()
    for k, c in enumerate(("#2A2018", "#3E3020", "#54402A", "#6A5234")):
        paper_poly(ctx, [(-300 + 130 * k, 2300), (-60 + 110 * k, 260 + 60 * k), (540, 60 + 90 * k), (1140 - 110 * k, 260 + 60 * k), (1380 - 130 * k, 2300)], c, shadow=0.3)
    line(ctx, [(540, 330), (540, 560)], hexc("#1A120A"), 6)
    sw = 8 * math.sin(tq * 1.6)
    glow(ctx, 540 + sw, 640, 640, hexc("#FFC05A"), 0.55)
    pc.disc(ctx, 540 + sw, 630, 46, "#FFE9A8")
    pc.torn_layer(ctx, 1640, "#3A2A1A", seed=341, amp=6, jag=3, shadow=0.35)


def smoke_field(ctx, tq):
    """The post after the shell: a grey hush."""
    pc.paper_sky(ctx, ("#3C3A40", "#5C585C", "#857E7A", "#B8ACA0"), seed=351, top=120, span=1000)
    peaks(ctx, 1150, "#6E6A70", 352, n=4, h=(200, 380), snowcol="#C8C2BE")
    pc.torn_layer(ctx, 1150, "#5E564E", seed=353, amp=16, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1420, "#4A4038", seed=354, amp=14, jag=5, shadow=0.35)


# ============================================================ scenes
class Hook(Shot):
    """Frame 0: close on the plastered arm; MORCHE: he walks to the front, two jawans beside him."""
    CUES = {"m": ("PHIR", 0.5)}
    EV = (("0", 0.0, "thud"), ("m", 0.0, "whoosh"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["m"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 560, 1080, lerp(1.0, 1.10, clamp(tq / b["m"])), k=0.2)
            valley(ctx, tq)
            major(ctx, 520, 2560, 2.1, tq, mood="calm")
            q = 1 + 0.08 * math.sin(tq * 6)                                    # a red pencil ring on the plaster
            ctx.save()
            ctx.translate(620, 1380)
            ctx.scale(1.0, 0.52)
            ctx.arc(0, 0, 250 * q, -1.2, -1.2 + math.tau * clamp(0.35 + tq / 0.5))
            ctx.restore()
            stroke(ctx, hexc("#E0201E"), 13)
        else:
            pc.cam(ctx, 540, 1200, lerp(1.12, 1.0, ease(u / 1.4)), k=0.2)
            valley(ctx, tq)
            dx = 60 * clamp(u / 1.8)
            man(ctx, "sm_sikh", 210 + dx, 1640, 0.86, tq, pose="guard", walk=True, seed=3)
            man(ctx, "sm_kumaoni", 830 + dx, 1650, 0.88, tq, pose="guard", walk=True, seed=4)
            major(ctx, 500 + dx, 1800, 1.16, tq, walk=True)
        ctx.restore()
        leaves(ctx, tq)
        if u < 0:
            pc.label(ctx, 540, 330, ["HAATH", "PAR", "PLASTER"], t + 0.3, red=("PLASTER",), size=104, seed=1)
        else:
            pc.label(ctx, 540, 330, ["PHIR", "BHI", "MORCHE", "PAR"], u, red=("MORCHE",), size=90, seed=2)
            pc.tear_in(ctx, u, col="#B89A4A")


class Badgam(Shot):
    """Calendar leaf 3 NOV 1947; BADGAM: the pin drops west of Srinagar."""
    CUES = {"b": ("BADGAM", 0.6)}
    EV = (("0", 0.1, "thud"), ("b", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["b"]
        ctx.save()
        z = ease(u / 0.8)
        pc.cam(ctx, lerp(540, 460, z), lerp(1100, 1250, z), lerp(1.0, 1.14, z), k=0.4 * z)
        sheet(ctx, "#E8D2A0", seed=361)
        for k, (x, y) in enumerate(((160, 1180), (170, 1700), (560, 1620))):       # little paper ridges on the map
            paper_poly(ctx, [(x - 90, y), (x - 20, y - 110), (x + 20, y - 60), (x + 60, y - 130), (x + 120, y)], "#A8B088", shadow=0.2, down=False)
        jh = [(1120, 1560), (930, 1420), (800, 1240), (650, 1160), (540, 1010), (380, 940), (220, 760), (40, 700)]
        polyline(ctx, jh, 1, "#F6F0DC", 34)
        polyline(ctx, jh, 1, "#4A86B4", 22)
        polyline(ctx, [(700, 1190), (560, 1230), (400, 1330)], u / 0.6, "#8A4A1E", 9, dash=[24, 16])
        circle(ctx, 710, 1185, 26, hexc("#2A2A2A"))
        pc.paper_label(ctx, 800, 1090, ["SRINAGAR"], size=58, bg=hexc("#FFF6DC"), seed=4)
        pin(ctx, 390, 1340, tq, u=u + 0.05)
        if u > 0.1:
            pc.paper_label(ctx, 370, 1450, ["BADGAM"], size=84, bg=hexc("#FFF6DC"), red=("BADGAM",), seed=5)
        man(ctx, "sm_brig", 900, 2050, 0.98, tq, pose="point", mood="firm", flip=True, seed=6)
        ctx.restore()
        k = ease(tq / 0.35)
        pc.cutout(ctx, lambda: calendar(ctx, 540, lerp(100, 520, k) - 60 * z, 1.25, "3", "NOV", year="1947", red=True), edge=5)


class Ghera(Shot):
    """The company behind a stone wall, the Major in the middle; SAIKDON: the ring of attackers closes in."""
    CUES = {"s": ("SAIKDON", 0.55)}
    EV = (("0", 0.0, "whoosh"), ("s", 0.0, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["s"]
        sx, sy = pc.shake(tq, b["s"], amp=16)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 540, 1250, lerp(1.22, 1.0, ease(u / 0.8)) if u > 0 else 1.22, k=0.3)
        valley(ctx, tq, fire=0.45 * clamp(u / 0.8))
        if u > 0:
            q = ease(u / 1.6)
            for k in range(9):                                                 # far ring on the slopes
                x = -20 + 135 * k
                foe(ctx, x + (24 if x < 540 else -24) * q, 1235 + 20 * (k % 2), 0.30, tq, flip=x > 540, seed=k, who="sm_foe")
            for k, (x, y, s) in enumerate(((-160, 1500, 0.58), (-60, 1660, 0.72))):
                foe(ctx, x + 230 * q, y, s, tq, seed=20 + k, who="sm_foe")
                foe(ctx, W - x - 230 * q, y, s, tq, seed=30 + k, flip=True, who="sm_foe")
        gunner(ctx, "sm_kumaoni", 350, 1700, 0.70, tq, fire=flick(tq) if u > 0 else 0, flip=True, seed=3)
        gunner(ctx, "sm_sikh", 770, 1700, 0.70, tq, fire=flick(tq, ph=1) if u > 0 else 0, seed=4)
        major(ctx, 555, 1740, 0.82, tq, act="point")
        pc.cutout(ctx, lambda: sangar(ctx, 560, 1800, 760, 210, seed=5, col="#9A8462", snow=None), edge=5)
        ctx.restore()
        leaves(ctx, tq, 14)
        if u < 0:
            pc.label(ctx, 540, 330, ["MAJOR", "SOMNATH", "SHARMA"], t - 0.1, red=("SOMNATH", "SHARMA"), size=84, seed=6)
        else:
            pc.pulse(ctx, u / 0.6, a=0.4)
            pc.label(ctx, 540, 330, ["CHAARON", "TARAF", "DUSHMAN"], u, red=("DUSHMAN",), size=88, seed=7)


class Adda(Shot):
    """The airfield: a Dakota rolls on the strip, another comes in; HAWAI: the label."""
    CUES = {"h": ("SRINAGAR", 0.35)}
    EV = (("0", 0.0, "whoosh"), ("h", 0.05, "thud"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.09, clamp(tq / d)), k=0.2)
        airfield(ctx, tq)
        ax = lerp(1150, 640, clamp(tq / d))
        pc.cutout(ctx, lambda: dakota(ctx, ax, 850 + 60 * clamp(tq / d), 0.72, tq, ang=-0.05), edge=6)
        pc.cutout(ctx, lambda: dakota(ctx, 600 - 40 * clamp(tq / d), 1560, 1.05, tq), edge=6)
        for k, x in enumerate((190, 860)):
            man(ctx, ("guard", "sm_signal")[k], x, 1830, 0.66, tq, pose=("guard", "point")[k], mood="firm", flip=k == 1, seed=8 + k)
        ctx.restore()
        pc.label(ctx, 540, 330, ["SRINAGAR"], t - b["h"] + 0.1, size=96, red=("SRINAGAR",), seed=8)
        pc.label(ctx, 540, 480, ["HAWAI", "ADDA"], t - b["h"] - 0.25, size=96, bg="#FFF2D0", seed=9)


class Magazine(Shot):
    """Bullets overhead; MAGAZINE: the Major loads one-handed; JAWANON: he hands it to the machine gunner."""
    CUES = {"m": ("MAJOR", 0.3), "j": ("JAWANON", 0.65)}
    EV = (("0", 0.0, "boom"), ("m", 0.1, "whoosh"), ("j", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u, v = tq - b["m"], tq - b["j"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1200, 1.06, k=0.2)
            valley(ctx, tq, fire=0.75)
            for k in range(4):
                foe(ctx, 60 + 105 * k, 1330 + 14 * (k % 2), 0.42, tq, seed=k, who="sm_foe")
            gunner(ctx, "sm_lmg", 720, 1800, 0.95, tq, gun="lmg", fire=flick(tq, 11), flip=True, mood="strain", seed=5)
            pc.cutout(ctx, lambda: sangar(ctx, 640, 1940, 1100, 330, seed=6, col="#9A8462", snow=None), edge=5)
            streaks(ctx, tq, -80, 1050, 1150, 1000, n=10, spread=380, seed=3)
        else:
            z = ease(v / 0.6)
            pc.cam(ctx, lerp(640, 540, z), lerp(1150, 1200, z), lerp(1.3, 1.04, z), k=0.4 * (1 - z), ay=lerp(1000, 960, z))
            valley(ctx, tq, fire=0.75)
            streaks(ctx, tq, -80, 700, 1150, 760, n=7, spread=300, seed=4)
            gunner(ctx, "sm_lmg", 260, 1800, 0.98, tq, gun="lmg", fire=flick(tq, 11), flip=True, mood="strain", seed=5)
            major(ctx, 720, 1800, 1.06, tq, act="mag", mood="firm", pose=z + 0.2 * math.sin(tq * 9) * (1 - z))
            pc.cutout(ctx, lambda: ammo_box(ctx, 860, 1760, 1.2, rounds=9 - int(3 * clamp(u / 2))), edge=5)
            pc.cutout(ctx, lambda: sangar(ctx, 380, 1960, 1000, 300, seed=6, col="#9A8462", snow=None), edge=5)
            for k in range(3):
                magazine(ctx, 640 + 62 * k, 1790 + 8 * k, 0.8, ang=1.4 + 0.2 * k)
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["GOLIYON", "KI", "BAARISH"], t - 0.1, red=("BAARISH",), size=94, seed=10)
        else:
            pc.label(ctx, 540, 330, ["EK", "HAATH", "SE", "MAGAZINE"], u, red=("EK", "HAATH"), size=84, seed=11)


class Sandesh(Shot):
    """Brigade HQ: the signaller presses his headphones, the brigadier leans in."""
    EV = (("0", 0.0, "whoosh"), ("0", 0.5, "tick"), ("0", 0.8, "tick"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 480, 1150, lerp(1.0, 1.10, clamp(tq / d)), k=0.2)
        tent(ctx, tq)
        man(ctx, "sm_brig", 800, 1760, 0.98, tq, pose="behind", mood="sad", flip=True, seed=7)

        def phones():
            ctx.arc(0, -800, 84, math.pi, 0)
            stroke(ctx, hexc("#1A1A1A"), 13)
            for sx in (-84, 84):
                rrect(ctx, sx - 17, -818, 34, 62, 13)
                rgba(ctx, hexc("#1A1A1A"))
                ctx.fill()
        p = fg.WHO["sm_signal"]

        def arms():
            fg.sleeve(ctx, p, (-88, -676), (-170, -640), (-104, -762), "fist", 1)
            fg.sleeve(ctx, p, (88, -676), (130, -560), (150, -470), "relaxed", -1)
        piece(ctx, lambda: person(ctx, 350, 1820, 1.12, tq, "sm_signal", pose="none", mood="fear", arms=arms, front=phones), 350, 1820, tq, s=1.12, seed=8)
        paper_poly(ctx, [(-200, 1560), (1300, 1560), (1300, 1640), (-200, 1640)], "#7A5A34", shadow=0.4)
        pc.cutout(ctx, lambda: wireless(ctx, 610, 1570, 0.95, tq), edge=5)
        for k in range(3):                                                     # signal waves off the set
            rr = 120 + 130 * ((tq * 1.1 + k / 3) % 1)
            ctx.new_path()
            ctx.arc(610, 1300, rr, -2.3, -0.85)
            stroke(ctx, hexc("#FFE9A8"), 9, 1 - (rr - 120) / 130)
        ctx.restore()
        pc.label(ctx, 540, 330, ["AAKHRI", "SANDESH"], t - 0.1, red=("AAKHRI",), size=108, seed=12)


class Inch(Shot):
    """The Major on the radio, silhouettes near; INCH: push in on his face, the wall does not move."""
    CUES = {"i": ("INCH", 0.45)}
    EV = (("0", 0.0, "thud"), ("i", 0.0, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["i"]
        sx, sy = pc.shake(tq, b["i"], amp=18)
        ctx.save()
        ctx.translate(sx, sy)
        if u < 0:
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.06, clamp(tq / b["i"])), k=0.2)
            valley(ctx, tq, fire=1.0)
            adv = 90 * clamp(tq / b["i"])
            for k, (x, y, s) in enumerate(((40, 1380, 0.5), (210, 1440, 0.58), (-20, 1560, 0.72), (190, 1680, 0.86))):
                foe(ctx, x + adv, y, s, tq, seed=k, who="sm_foe")
            streaks(ctx, tq, 300, 1050, 1150, 980, n=6, spread=200, seed=5)
            major(ctx, 770, 1820, 1.12, tq, act="radio", mood="speak")
            pc.cutout(ctx, lambda: sangar(ctx, 820, 1960, 760, 300, seed=7, col="#8A6A4A", snow=None), edge=5)
        else:
            q = ease(u / 1.2)
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.12, q), k=0.1)
            valley(ctx, tq, fire=1.0)
            sun_rays(ctx, tq, 540, 1000, "#FFD08A", "#F0803A", a=0.3)
            major(ctx, 560, 2480, 2.0, tq, act="radio", mood="firm")
        ctx.restore()
        pc.bits(ctx, tq, n=26, seed=8, cols=("#FFD27A", "#FF8A4A"), fall=-150, drift=40, size=(4, 10))
        if u < 0:
            pc.label(ctx, 540, 330, ["SIRF", "50", "GAZ", "DOOR"], t - 0.1, red=("50", "GAZ"), size=100, seed=13)
        else:
            pc.pulse(ctx, u / 0.6, a=0.4)
            pc.label(ctx, 540, 330, ["EK", "INCH", "BHI", "NAHI!"], u, red=("INCH", "NAHI!"), size=104, seed=14)


class Gola(Shot):
    """A mortar bomb arcs in; GOLA: a white flash, then smoke and his cap on the stones."""
    CUES = {"g": ("GOLA", 0.4)}
    EV = (("0", 0.0, "whoosh"), ("g", 0.35, "boom"))

    def paint(self, ctx, t, tq, d, b):
        hit = b["g"] + 0.35
        u = tq - hit
        if u < 0:
            ctx.save()
            pc.cam(ctx, 540, 1200, 1.04, k=0.2)
            valley(ctx, tq, fire=1.0)
            pc.cutout(ctx, lambda: sangar(ctx, 720, 1700, 640, 260, seed=7, col="#8A6A4A", snow=None), edge=5)
            flag(ctx, 720, 1470, 0.7, tq)
            bomb_arc(ctx, -60, 1200, 700, 1420, clamp(tq / hit), apex=620, s=1.9)
            ctx.restore()
            pc.label(ctx, 540, 330, ["EK", "GOLA..."], t - 0.1, red=("GOLA...",), size=108, seed=15)
            return
        ctx.save()
        pc.cam(ctx, 540, 1350, lerp(1.0, 1.12, clamp(u / 2.2)), k=0.2)
        smoke_field(ctx, tq)
        aw.smoke(ctx, tq, 760, 1500, 40, -620, n=14, r=90, col="#5A524C", a=0.55)
        pc.cutout(ctx, lambda: sangar(ctx, 540, 1900, 1000, 330, seed=7, col="#7A6E62", snow=None), edge=5)
        glow(ctx, 520, 1500, 380, hexc("#FFE0A8"), 0.35)
        pc.cutout(ctx, lambda: cap(ctx, 520, 1566, 1.35, -0.10), edge=6)
        magazine(ctx, 760, 1575, 1.0, ang=1.35)
        ctx.restore()
        pc.bits(ctx, tq, n=30, seed=9, cols=("#E8E0D4", "#A89E92"), fall=70, drift=30, size=(4, 9))
        if u < 0.5:
            ctx.set_source_rgba(1, 0.97, 0.88, 1 - u / 0.5)
            ctx.paint()


class Chhe(Shot):
    """CHHEH: a clock runs six hours while the attackers are held; MADAD: Dakotas land fresh troops."""
    CUES = {"m": ("MADAD", 0.6)}
    EV = (("0", 0.0, "tick"), ("0", 0.4, "tick"), ("0", 0.8, "tick"), ("m", 0.0, "whoosh"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["m"]
        ctx.save()
        if u < 0:
            q = clamp((tq - 0.15) / (b["m"] - 0.4))
            pc.cam(ctx, 540, 1200, 1.03, k=0.2)
            valley(ctx, tq, fire=lerp(1.0, 0.25, q))
            for k, (x, y, s) in enumerate(((70, 1420, 0.5), (200, 1520, 0.62), (60, 1660, 0.78))):
                foe(ctx, x - 90 * q, y, s, tq, seed=k, who="sm_foe", pose="cheer" if k == 1 else "guard", walk=False)
            for k, (w, x, y, s) in enumerate((("sm_sikh", 800, 1640, 0.74), ("sm_kumaoni", 960, 1720, 0.84))):
                gunner(ctx, w, x, y, s, tq, fire=flick(tq, ph=k), flip=True, seed=k)
            pc.cutout(ctx, lambda: sangar(ctx, 860, 1850, 640, 260, seed=7, col="#9A8462", snow=None), edge=5)
            clock(ctx, 420, 830, 190, 6 * q)
        else:
            pc.cam(ctx, 540, 1200, lerp(1.08, 1.0, ease(u / 1.0)), k=0.2)
            airfield(ctx, tq)
            x = lerp(980, 640, ease(u / 1.1))
            pc.cutout(ctx, lambda: dakota(ctx, x, 1330, 0.95, tq), edge=6)
            for k, (w, x0, y, s) in enumerate((("jawan2", 860, 1560, 0.60), ("guard", 640, 1660, 0.70), ("jawan", 380, 1790, 0.84))):
                man(ctx, w, x0 - 90 * clamp(u / 1.5), y, s, tq, pose="guard", flip=True, walk=True, seed=11 + k)
            pc.tear_in(ctx, u, col="#8A9A4E")
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["6", "GHANTE", "ROKA"], t - 0.1, red=("6",), size=108, seed=16)
        else:
            pc.label(ctx, 540, 330, ["MADAD", "PAHUNCHI"], u, red=("MADAD",), size=104, seed=17)


class End(Shot):
    """The Param Vir Chakra swings in beside him; UNKE: the comment card."""
    CUES = {"u": ("UNKE", 0.5)}
    EV = (("0", 0.0, "boom"), ("u", 0.0, "whoosh"), ("u", 0.7, "tick"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["u"]
        ctx.save()
        z = ease(u / 0.6)
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.05, clamp(tq / d)), k=0.1)
        valley(ctx, tq)
        sun_rays(ctx, tq, 540, 900, a=0.3)
        flag(ctx, 130, 1500, 1.5, tq)
        k = ease(tq / 0.5)
        my = lerp(200, 1050, k) + 150 * z
        pc.cutout(ctx, lambda: pvc_medal(ctx, 800, my, lerp(1.0, 0.8, z), shine=0.5 + 0.5 * math.sin(tq * 4)), edge=6)
        major(ctx, 430, lerp(1760, 1960, z), lerp(1.12, 1.06, z), tq, mood="smile")
        man(ctx, "sm_kumaoni", 130, 1880, 0.66, tq, pose="salute", seed=4)
        man(ctx, "sm_sikh", 950, 2000, 0.66, tq, pose="salute", flip=True, seed=5)
        ctx.restore()
        petals(ctx, tq)
        if u < 0:
            pc.label(ctx, 540, 330, ["PEHLE", "PARAMVEER"], t - 0.1, red=("PARAMVEER",), size=104, seed=18)
        else:
            ending(__name__, ctx, t, ("UNKE LIYE", "EK SHABD?"), at=b["u"], suggestions=("SALAAM", "VEER", "JAI HIND"))


SCENES = [Hook(), Badgam(), Ghera(), Adda(), Magazine(), Sandesh(), Inch(), Gola(), Chhe(), End()]
SCENE_CLASSES = {s["key"]: type(o) for s, o in zip(SPEC, SCENES)}

UPLOAD = {
    "titles": [
        "Haath Par Plaster, Phir Bhi Morche Par: Major Somnath Sharma #shorts",
        "Desh Ke Pehle Param Vir Chakra Ki Kahani | Badgam 1947 #shorts",
        "Major Somnath Sharma Ka Aakhri Sandesh | 3 November 1947 #shorts",
    ],
    "thumb_text": "PLASTER WALA MAJOR",
    "queries": ["major somnath sharma", "first param vir chakra", "battle of badgam 1947"],
    "description": (
        "Major Somnath Sharma: baayein haath par plaster tha, phir bhi woh Badgam ke morche par gaye.\n"
        "3 November 1947 ko Badgam, Kashmir mein 4 Kumaon ki unki chhoti si tukdi ko saikdon hamlavaron ne gher liya. Peechhe Srinagar "
        "ka hawai adda tha. Major khud magazine bharkar jawanon ko dete rahe. Unke aakhri sandesh mein tha ki woh ek inch bhi peechhe "
        "nahi hatenge. Dushman chhah ghante ruka raha, aur madad pahunch gayi. Woh desh ke pehle Param Vir Chakra vijeta bane.\n\n"
        "Sources: Somnath Sharma aur Battle of Badgam (Wikipedia), honourpoint.in. Hamlavaron ki sankhya par sources alag hain "
        "(500 se 1000), isliye humne 'saikdon' kaha hai.\n\n"
        "Major Somnath Sharma ke liye ek shabd comment mein likhiye."
    ),
    "tags": ["major somnath sharma", "somnath sharma param vir chakra", "first param vir chakra", "battle of badgam", "badgam 1947", "4 kumaon",
             "kashmir 1947", "srinagar airport 1947", "indian army", "सोमनाथ शर्मा", "reality shift"],
    "hashtags": ["#Shorts", "#SomnathSharma", "#ParamVirChakra"],
    "pinned_comment": "Haath par plaster, saamne saikdon dushman, aur jawab: 'ek inch bhi nahi'. Unke liye ek shabd likhiye.",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 540, 1200, 1.0, k=0.0)
    valley(ctx, 0.5, fire=0.9)
    for k, (x, y, s) in enumerate(((60, 1330, 0.5), (230, 1370, 0.5), (960, 1340, 0.5))):
        foe(ctx, x, y, s, 0.3 * k, seed=k, who="sm_foe", flip=x > 540)
    major(ctx, 540, 2420, 1.85, 0.5, mood="firm")
    ctx.restore()
    headline(ctx, (("HAATH PAR PLASTER", 200, 150, "#FFFFFF"), ("PHIR BHI MORCHA!", 380, 170, "#FFD23A")))
    pc.grain(ctx)


def main() -> None:
    run("somnath_sharma_1947")


if __name__ == "__main__":
    main()
