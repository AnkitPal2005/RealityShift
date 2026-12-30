"""Reality Shift Short - "Albert Ekka, Gangasagar 1971: Do Machine Gun, Ek Jawan" (14 Guards). PAPER CUT-OUT, 9 scenes.

  1. hook    - Bandaged, he looks up: one more machine gun
  2. naqsha  - Map: Agartala, the border, Gangasagar; DEC 1971
  3. bunker  - He storms the first bunker; its gun goes quiet
  4. ghaav   - Wounded, he keeps going; bunker after bunker
  5. imarat  - A two-storey building opens fire from the upper floor
  6. chadhai - He crawls, throws a grenade, climbs the wall
  7. chup    - The second gun goes quiet
  8. subah   - Dawn over the won position; he closes his eyes
  9. end     - Param Vir Chakra; write Jai Hind

Facts: see SOURCES.
"""

from core import delivery
from shorts.jan27_kit import *  # noqa: F401,F403
from shorts.bhuj_1971 import naari
from shorts.garibpur_1971 import flag
from shorts.haifa_1918 import maxim
from shorts.jaswantgarh_1962 import MUFF, crawler
from shorts.rezang_la_1962 import pvc_medal
from shorts.walong_1962 import bunker, calendar

TOPIC = "ALBERT EKKA GANGASAGAR 1971 PARAM VIR CHAKRA 14 GUARDS"
OUTPUTS = {"edge": "albert_ekka_1971_short.mp4", "files": "albert_ekka_1971_short.mp4"}
LEGO = {"header": "paper", "caption": "paper_off", "transition": "tear", "palette": "intel", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.40
TAIL_PAD = 0.22
END_HOLD = 1.6
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 104
MUSIC_STYLE = "pulse"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 43.0

SOURCES = [
    "Wikipedia, 'Albert Ekka': Lance Naik, 14 Guards, Gangasagar, 3-4 December 1971; charged a light machine gun bunker, was gravely "
    "wounded, went on clearing bunkers; a medium machine gun opened up from the second floor of a building, he crawled up, lobbed a "
    "grenade, scaled the side wall and silenced it; died of his wounds after the objective was won; Param Vir Chakra.",
    "The Tribune, profile of Lance Naik Albert Ekka PVC, on the battle of Gangasagar near Agartala.",
]

SPEC = [
    spec("hook", "Bandaged, he looks up: one more machine gun",
         [("शरीर पर गहरे घाव थे।", "SHARIR PAR GEHRE GHAAV THE."),
          ("और सामने, एक और मशीन गन।", "AUR SAAMNE, EK AUR MACHINE GUN.")], "hook", RED),
    spec("naqsha", "Map: Agartala, the border, Gangasagar; December 1971",
         [("दिसंबर, उन्नीस सौ इकहत्तर।", "DECEMBER, UNNEES SAU IKHATTAR."),
          ("गंगासागर, आज का बांग्लादेश।", "GANGASAGAR, AAJ KA BANGLADESH.")], "tell", GOLD),
    spec("bunker", "He storms the first bunker; its gun goes quiet",
         [("लांस नायक अल्बर्ट एक्का ने,", "LANCE NAIK ALBERT EKKA NE,"),
          ("दुश्मन के बंकर पर धावा बोला।", "DUSHMAN KE BUNKER PAR DHAAVA BOLA."),
          ("पहली मशीन गन, चुप।", "PEHLI MACHINE GUN, CHUP.")], "punch", SAFFRON),
    spec("ghaav", "Wounded, he keeps going; bunker after bunker",
         [("वे बुरी तरह घायल हुए। पर रुके नहीं।", "WE BURI TARAH GHAAYAL HUE. PAR RUKE NAHI."),
          ("एक के बाद एक, बंकर जीतते गए।", "EK KE BAAD EK, BUNKER JEETTE GAYE.")], "build", GOLD),
    spec("imarat", "A two-storey building opens fire from the upper floor",
         [("तभी एक इमारत की", "TABHI EK IMARAT KI"), ("दूसरी मंज़िल से,", "DOOSRI MANZIL SE,"),
          ("गोलियां बरसने लगीं।", "GOLIYAN BARASNE LAGIN.")], "build", RED),
    spec("chadhai", "He crawls, throws a grenade, climbs the wall",
         [("घायल एक्का, रेंगकर वहां पहुंचे।", "GHAAYAL EKKA, RENGKAR WAHAN PAHUNCHE."),
          ("ग्रेनेड फेंका।", "GRENADE PHENKA."), ("फिर दीवार चढ़ गए।", "PHIR DEEWAR CHADH GAYE.")], "punch", SAFFRON),
    spec("chup", "The second gun goes quiet",
         [("और दूसरी मशीन गन भी, चुप हो गई।", "AUR DOOSRI MACHINE GUN BHI, CHUP HO GAYI.")], "punch", GREEN),
    spec("subah", "Dawn over the won position; he closes his eyes",
         [("मोर्चा जीत लिया गया।", "MORCHA JEET LIYA GAYA."),
          ("उसके बाद ही, उन्होंने आंखें मूंदीं।", "USKE BAAD HI, UNHONE AANKHEN MOONDI.")], "low", GOLD),
    spec("end", "Param Vir Chakra; write Jai Hind",
         [("उन्हें मिला, परमवीर चक्र।", "UNHE MILA, PARAMVEER CHAKRA."),
          ("जय हिंद लिखकर, उन्हें सलाम कीजिए।", "JAI HIND LIKHKAR, UNHE SALAAM KIJIYE.")], "ask", SAFFRON),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {"EKKA": SAFFRON, "MACHINE": RED, "GANGASAGAR": GOLD}

# ============================================================ cast
JUNGLE = (hexc("#86A060"), hexc("#54703A"), hexc("#22321A"))
fg.WHO.setdefault("ae_ekka", {"skin": fg.DEEP, "cloth": JUNGLE, "hat": "helmet", "hatc": JUNGLE, "tache": "#17131C", "hair": "#17131C", "age": 0.15, "iris": "#3A2414"})
fg.WHO.setdefault("ae_guard1", {"skin": fg.TAN, "cloth": JUNGLE, "hat": "turban", "hatc": JUNGLE, "tache": "#17131C", "beard": "#1E181C", "hair": "#17131C", "age": 0.2,
                                "iris": "#3A2414"})
fg.WHO.setdefault("ae_guard2", {"skin": fg.TAN, "cloth": JUNGLE, "hat": "helmet", "hatc": fg.OLIVE, "hair": "#17131C", "age": 0.0, "iris": "#4A3018"})
fg.WHO.setdefault("ae_major", {"skin": fg.TAN, "cloth": JUNGLE, "hat": "beret", "hatc": (hexc("#3E8A5A"), hexc("#1A5436"), hexc("#08281A")), "tache": "#3A3430",
                               "hair": "#4A4440", "age": 0.5, "rank": True, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("ae_foe", {"skin": fg.FAIR, "cloth": fg.KHAKI, "hat": "helmet", "hatc": fg.KHAKI, "tache": "#17131C", "hair": "#17131C", "age": 0.3, "iris": "#3A2414"})
fg.WHO.setdefault("ae_boy", {"skin": fg.DEEP, "cloth": (hexc("#F2C46A"), hexc("#C88A2A"), hexc("#5E3A0E")), "hat": "hair", "hair": "#17131C", "age": 0.0, "iris": "#3A2414",
                             "medals": 0})
MUFF["ae_ekka"] = "#EDE6D6"
LINEN = (hexc("#FFFFFF"), hexc("#E8E0D0"), hexc("#A09680"))


def dressing(ctx):
    """Field dressings: a band under the helmet rim and one across the chest."""
    form(ctx, [(-62, -846), (0, -836), (62, -850), (62, -824), (0, -812), (-62, -822)], LINEN[0], LINEN[2], (0, -850), (0, -812), k=0.12, w=1.4)
    form(ctx, [(-84, -664), (-60, -690), (88, -540), (70, -512)], LINEN[0], LINEN[2], (-84, -690), (88, -512), k=0.03, w=1.4)
    for k in range(4):
        x, y = -52 + 34 * k, -662 + 35 * k
        line(ctx, [(x, y - 14), (x - 8, y + 18)], hexc("#B8AE98"), 3, 0.8)


def ekka(ctx, x, y, s, tq, pose="guard", mood="firm", hurt=True, gun=None, fire=0.0, arms=None, flip=False, walk=False, seed=1, enter=None, side=-1, a=1.0):
    p = fg.WHO["ae_ekka"]
    if gun:
        def arms():
            aim_arms(ctx, p, gun, recoil=fire)
    piece(ctx, lambda: person(ctx, x, y, s, tq, "ae_ekka", pose="none" if arms else pose, mood=mood, arms=arms, flip=flip, walk=walk,
                              front=(lambda: dressing(ctx)) if hurt else None), x, y, tq, s=s, w=560, seed=seed, enter=enter, side=side, a=a)
    if gun:
        muzzle(ctx, x, y, s, flip, fire, gun=gun)


# ============================================================ props
def palms(ctx, base, col, seed=4, n=12, h=(180, 320)):
    r = random.Random(seed)
    for i in range(n):
        x, hh = -60 + i * 105 + r.uniform(-24, 24), r.uniform(*h)
        line(ctx, [(x, base), (x + 10, base - hh)], hexc(col), 10)
        for k in range(6):
            an = -math.pi / 2 + (k - 2.5) * 0.45
            ctx.move_to(x + 10, base - hh)
            ctx.curve_to(x + 10 + 60 * math.cos(an), base - hh + 40 * math.sin(an) - 20, x + 10 + 110 * math.cos(an), base - hh + 90 * math.sin(an) + 20,
                         x + 10 + 130 * math.cos(an), base - hh + 120 * math.sin(an) + 60)
            stroke(ctx, hexc(col), 8)


def grenade(ctx, x, y, s, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-30, -34), (30, -34), (38, 10), (0, 46), (-38, 10)], hexc("#7E8A5A"), hexc("#262C1A"), (-30, -34), (30, 46), k=0.18, w=2)
    for k in (-14, 8):
        line(ctx, [(-34, k), (34, k)], hexc("#2A3020"), 4)
    line(ctx, [(0, -34), (0, 44)], hexc("#2A3020"), 4)
    rrect(ctx, -12, -56, 24, 24, 4)
    rgba(ctx, hexc("#B8B0A0"))
    ctx.fill()
    line(ctx, [(10, -52), (40, -30), (40, 0)], hexc("#C8C0B0"), 7)
    ctx.restore()


def building(ctx, x, y, s, tq, fire=0.0, dark=0.0):
    """Two-storey brick station building: arches below, the lit gun window above. y = ground."""
    c = lambda h: mix(hexc(h), hexc("#0E1220"), dark)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    paper_poly(ctx, [(-380, 0), (-380, -760), (380, -760), (380, 0)], c("#B8604A"), shadow=0.4, down=False)
    r = random.Random(5)
    for k in range(60):
        rrect(ctx, r.uniform(-370, 320), r.uniform(-740, -20), 46, 18, 3)
        rgba(ctx, c("#8E4434"), 0.7)
        ctx.fill()
    paper_poly(ctx, [(-420, -760), (-400, -830), (400, -830), (420, -760)], c("#E2D0B0"), shadow=0.3, down=False)
    paper_poly(ctx, [(-400, -372), (400, -372), (400, -410), (-400, -410)], c("#E2D0B0"), shadow=0.3, down=False)
    for k in range(3):                                                         # ground-floor arches
        ax = -250 + 250 * k
        ctx.new_path()
        ctx.arc(ax, -210, 74, math.pi, 0)
        ctx.line_to(ax + 74, 0)
        ctx.line_to(ax - 74, 0)
        ctx.close_path()
        rgba(ctx, c("#3A1E18"))
        ctx.fill()
    for k in range(3):                                                         # upper windows
        wx = -250 + 250 * k
        hot = k == 1
        rrect(ctx, wx - 72, -690, 144, 210, 8)
        rgba(ctx, c("#E2D0B0"))
        ctx.fill()
        rrect(ctx, wx - 56, -674, 112, 180, 4)
        rgba(ctx, hexc("#1A100C") if not hot else mix(hexc("#2A1A10"), hexc("#FF9A3A"), 0.5 * fire))
        ctx.fill()
        for j in range(3 if hot else 0):                                       # sandbags on the sill
            rrect(ctx, wx - 66 + 44 * j, -520, 50, 34, 14)
            rgba(ctx, c("#C8AE7A"))
            ctx.fill_preserve()
            stroke(ctx, c("#6A5432"), 3)
    ctx.restore()


# ============================================================ paper worlds
def delta(ctx, tq, dawn=0.0, scroll=0.0, rail=False):
    """Bengal border night: moon, palms, flooded paddy; dawn (0..1) brings the sun."""
    cols = tuple(mix(hexc(a), hexc(b), dawn) for a, b in zip(("#0A1626", "#12283E", "#1E3E54", "#305A68"), ("#5A8AB0", "#C89AA0", "#F2B47A", "#FFE0A0")))
    pc.paper_sky(ctx, cols, seed=611, top=130, span=900)
    if dawn < 0.5:
        pc.disc(ctx, 820, 620, 74, "#EAF0DC")
    else:
        glow(ctx, 540, 1010, 700, hexc("#FFE9A8"), 0.7)
        pc.disc(ctx, 540, 990, 150, "#FFF0B0")
    palms(ctx, 1110, mix_hex("#0E2030", "#6A4A50", dawn))
    pc.torn_layer(ctx, 1090, mix(hexc("#16303A"), hexc("#8A7A4A"), dawn), seed=612, amp=12, jag=4, shadow=0.25)
    pc.torn_layer(ctx, 1230, mix(hexc("#24504E"), hexc("#A8A454"), dawn), seed=613, amp=8, jag=3, shadow=0.28)
    for k in range(5):                                                         # water between the bunds
        x = (k * 330 - scroll * 0.6) % 1650 - 350
        paper_poly(ctx, [(x, 1330), (x + 250, 1318), (x + 280, 1370), (x + 20, 1384)], mix(hexc("#4A7E90"), hexc("#F6D89A"), dawn), shadow=0.12, edge=False, down=False)
        for j in range(5):
            line(ctx, [(x + 30 + 50 * j, 1372), (x + 26 + 50 * j + 6 * math.sin(tq * 3 + j), 1336)], mix(hexc("#5E9A5A"), hexc("#7A9A3A"), dawn), 6)
    if rail:
        pc.torn_layer(ctx, 1440, mix(hexc("#3E3A38"), hexc("#8A745A"), dawn), seed=616, amp=5, jag=4, shadow=0.35)
        for k in range(16):
            line(ctx, [(-60 + 80 * k, 1452), (-76 + 80 * k, 1500)], hexc("#2A1A12"), 15)
        for y in (1458, 1492):
            line(ctx, [(-300, y), (1400, y)], hexc("#A8B0B8"), 8)
    pc.torn_layer(ctx, 1520, mix(hexc("#2E4A38"), hexc("#8A8A44"), dawn), seed=614, amp=12, jag=5, shadow=0.32)
    for k in range(10):
        x = (k * 170 - scroll) % 1700 - 300
        for j in (-16, 0, 16):
            line(ctx, [(x, 1690), (x + j + 6 * math.sin(tq * 3 + k), 1620)], mix(hexc("#4E7E4A"), hexc("#A8A44A"), dawn), 8)
    pc.torn_layer(ctx, 1700, mix(hexc("#1E3028"), hexc("#6A6A34"), dawn), seed=615, amp=10, jag=5, shadow=0.36)


def mix_hex(a, b, u):
    return "#" + "".join(f"{int(round(255 * v)):02X}" for v in mix(hexc(a), hexc(b), u))


def border_map(ctx, tq):
    sheet(ctx, "#DCE0B8", seed=621)
    paper_poly(ctx, [(640, -900), (600, 500), (560, 700), (640, 850), (580, 1010), (650, 1180), (560, 1380), (620, 1600), (560, 3000), (2000, 3000), (2000, -900)], "#F0C98A",
               shadow=0.25, down=False)
    polyline(ctx, [(600, 480), (560, 700), (640, 850), (580, 1010), (650, 1180), (560, 1380), (620, 1600), (590, 1950)], 1, "#8A2A1E", 7, dash=[26, 18])
    rail = [(430, 520), (440, 760), (470, 960), (450, 1200), (400, 1450), (420, 1900)]
    polyline(ctx, rail, 1, "#3A3A3A", 14)
    polyline(ctx, rail, 1, "#F6F0DC", 7, dash=[18, 18])
    r = random.Random(622)
    for k in range(9):
        ctx.save()
        ctx.translate(r.uniform(40, 340), r.uniform(560, 1750))
        ctx.scale(1, 0.4)
        ctx.new_path()
        ctx.arc(0, 0, r.uniform(40, 80), 0, math.tau)
        ctx.restore()
        rgba(ctx, hexc("#7AB4C8"), 0.9)
        ctx.fill()


def wall(ctx, tq):
    """Close under the building: brick face on the right, night palms on the left."""
    pc.paper_sky(ctx, ("#0A1626", "#12283E", "#1E3E54", "#305A68"), seed=631, top=130, span=900)
    pc.disc(ctx, 170, 640, 70, "#EAF0DC")
    palms(ctx, 1320, "#0E2030", seed=9, n=5)
    pc.torn_layer(ctx, 1300, "#1E3E3E", seed=632, amp=10, jag=4, shadow=0.3)
    paper_poly(ctx, [(470, 2300), (470, 560), (1500, 560), (1500, 2300)], "#A8563E", shadow=0.45, down=False)
    for j in range(17):
        for k in range(7):
            rrect(ctx, 486 + 96 * k + (48 if j % 2 else 0), 600 + 78 * j, 84, 62, 5)
            rgba(ctx, mix(hexc("#B8644A"), hexc("#7E3A2C"), rnd(j, k)))
            ctx.fill()
    paper_poly(ctx, [(440, 560), (440, 500), (1500, 500), (1500, 560)], "#D8C4A0", shadow=0.3, down=False)
    pc.torn_layer(ctx, 1760, "#1E3028", seed=633, amp=10, jag=5, shadow=0.36)


def home(ctx, tq):
    """Green hills and sal trees of his home country, a red-earth path, a tiled hut."""
    pc.paper_sky(ctx, ("#4E9CD0", "#8CC6E4", "#CBE8EE", "#FFF2CE"), seed=641, top=120, span=900)
    pc.disc(ctx, 850, 620, 78, "#FFF2B8")
    paper_poly(ctx, [(-400, 1100), (-60, 960), (180, 880), (420, 970), (640, 1040), (860, 930), (1100, 900), (1500, 1080)], "#6E9A6A", shadow=0.25)
    pc.torn_layer(ctx, 1110, "#7EB04E", seed=642, amp=14, jag=4, shadow=0.25)
    r = random.Random(643)
    for x in (30, 200, 1000):
        line(ctx, [(x, 1260), (x, 990)], hexc("#5A3A20"), 22)
        for j in range(8):
            pc.disc(ctx, x + r.uniform(-90, 90), 930 + r.uniform(-110, 90), r.uniform(52, 84), ("#4E8A3E", "#6AA04A", "#3E7434")[j % 3], lift=5)
    paper_poly(ctx, [(640, 1290), (640, 1160), (900, 1160), (900, 1290)], "#E0B07A", shadow=0.3, down=False)
    paper_poly(ctx, [(600, 1170), (770, 1060), (940, 1170)], "#B8502E", shadow=0.3, down=False)
    rrect(ctx, 740, 1200, 60, 90, 4)
    rgba(ctx, hexc("#4A2A18"))
    ctx.fill()
    pc.torn_layer(ctx, 1280, "#9ABE5A", seed=644, amp=10, jag=4, shadow=0.28)
    paper_poly(ctx, [(560, 1290), (640, 1290), (980, 2300), (180, 2300)], "#C8683E", shadow=0.2, down=False)
    pc.torn_layer(ctx, 1790, "#6E9A3E", seed=645, amp=10, jag=5, shadow=0.3)


# ============================================================ scenes
class Hook(Shot):
    """Frame 0: Ekka close, bandaged, breathing hard; SAAMNE: the muzzle in the dark window, firing at us."""
    CUES = {"s": ("SAAMNE", 0.48)}
    EV = (("0", 0.0, "thud"), ("s", 0.0, "boom"), ("s", 0.5, "boom"), ("s", 1.0, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["s"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.10, clamp(tq / b["s"])), k=0.2)
            delta(ctx, tq)
            glow(ctx, 300, 1200, 700, hexc("#FF8A3A"), 0.25 + 0.12 * math.sin(tq * 16))
            ekka(ctx, 540, 2460, 1.95, tq, mood="strain")
        else:
            sx, sy = pc.shake(tq, b["s"], amp=18, decay=1.5)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.14, clamp(u / 1.8)), k=0.2)
            wall(ctx, tq)
            f = flick(tq + 0.05, 11)
            paper_poly(ctx, [(520, 760), (1060, 760), (1060, 1380), (520, 1380)], "#D8C4A0", shadow=0.3, down=False)
            paper_poly(ctx, [(560, 800), (1020, 800), (1020, 1340), (560, 1340)], "#1A100C", shadow=0.0, edge=False, down=False)
            glow(ctx, 760, 1150, 420, hexc("#FF9A3A"), 0.6 * f)
            ctx.save()
            ctx.rectangle(560, 800, 460, 540)
            ctx.clip()
            foe(ctx, 880, 1790, 0.95, tq, seed=1, who="ae_foe", pose="stand", walk=False, flip=True, col="#0A0808", rim="#FF9A4A")
            ctx.restore()
            pc.cutout(ctx, lambda: maxim(ctx, 790, 1350, 1.25, tq), edge=5)
            if f > 0.12:
                maxim(ctx, 790, 1350, 1.25, tq, fire=0.55 + 0.45 * f)
            for k in range(5):
                def bag(k=k):
                    rrect(ctx, 510 + 118 * k, 1330, 130, 78, 34)
                    rgba(ctx, hexc("#C8AE7A"))
                    ctx.fill()
                pc.cutout(ctx, bag, edge=3)
            streaks(ctx, tq, 330, 1130, -350, 1330, n=7, spread=200, seed=2)
            pc.tear_in(ctx, u, col="#12283E")
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["GHAAYAL,", "PAR", "RUKE", "NAHI"], t + 0.3, red=("GHAAYAL,",), size=84, seed=1)
        else:
            pc.label(ctx, 540, 330, ["EK", "AUR", "MACHINE", "GUN"], u, red=("MACHINE", "GUN"), size=88, seed=2)


class Naqsha(Shot):
    """Calendar DEC 1971; GANGASAGAR: the pin just across the line from Agartala."""
    CUES = {"g": ("GANGASAGAR", 0.45)}
    EV = (("0", 0.1, "thud"), ("g", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["g"]
        z = ease(u / 0.8)
        ctx.save()
        pc.cam(ctx, lerp(540, 500, z), lerp(1100, 1150, z), lerp(1.0, 1.12, z), k=0.4 * z)
        border_map(ctx, tq)
        circle(ctx, 780, 1010, 22, hexc("#1E5A34"))
        pc.paper_label(ctx, 860, 930, ["AGARTALA"], size=54, bg=hexc("#FFF6DC"), seed=3)
        pc.paper_label(ctx, 860, 620, ["BHARAT"], size=60, bg=hexc("#FFF6DC"), red=("BHARAT",), seed=4)
        if u > -0.05:
            polyline(ctx, [(780, 1010), (650, 1070), (460, 1110)], u / 0.5, "#D8281E", 10, dash=[24, 14])
            pin(ctx, 455, 1110, tq, u=u - 0.3)
            pc.paper_label(ctx, 330, 1240, ["GANGASAGAR"], size=72, bg=hexc("#FFF6DC"), red=("GANGASAGAR",), seed=5)
        man(ctx, "ae_major", 880, 2050, 0.98, tq, pose="point", mood="firm", flip=True, seed=6)
        ctx.restore()
        pc.cutout(ctx, lambda: calendar(ctx, 270, lerp(100, 640, ease(tq / 0.35)), 1.15, "DEC", "1971", year="YUDDH", red=True), edge=5)


class Bunker(Shot):
    """He runs at the bunker through the paddy; DHAAVA: at the loophole, a flash; CHUP: smoke, the gun hangs."""
    CUES = {"d": ("DUSHMAN", 0.3), "c": ("PEHLI", 0.7)}
    EV = (("0", 0.0, "whoosh"), ("d", 0.0, "boom"), ("d", 1.2, "boom"), ("c", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u, v = tq - b["d"], tq - b["c"]
        sx, sy = pc.shake(tq, b["d"] + 1.2, amp=22)
        ctx.save()
        ctx.translate(sx, sy)
        run = clamp(tq / (b["d"] + 1.2))
        pc.cam(ctx, lerp(500, 600, run), 1250, lerp(1.0, 1.10, run), k=0.3)
        delta(ctx, tq, scroll=260 * run)
        hit = u - 1.2
        bunker(ctx, 870, 1560, 520, 380, tq, fire=flick(tq, 11) if hit < 0 else 0, col="#5A4A38" if hit < 0 else "#2E2620")
        if hit < 0:
            streaks(ctx, tq, 760, 1390, -200, 1330, n=9, spread=220, seed=3)
        x = lerp(150, 500, ease(run))
        for k, (w, dx, y, s) in enumerate((("ae_guard1", -230, 1640, 0.70), ("ae_guard2", -120, 1580, 0.62))):
            gunner(ctx, w, x + dx, y, s, tq, fire=flick(tq, 6, k) if hit < 0 else 0, walk=hit < 0, seed=k)
        ekka(ctx, x, 1810, 1.0, tq, hurt=False, gun="rifle", fire=flick(tq, 7) if u > 0 and hit < 0 else 0, walk=hit < 0, mood="strain" if hit < 0 else "firm")
        if hit > 0:
            if hit < 1.2:
                aw.blast(ctx, 860, 1440, clamp(hit / 1.2), s=0.9)
            aw.smoke(ctx, tq, 870, 1240, 60, -460, n=10, r=70, col="#3A3634", a=0.6)
        ctx.restore()
        if v < 0:
            pc.label(ctx, 540, 330, ["ALBERT", "EKKA"], t - 0.1, red=("EKKA",), size=116, seed=3)
        else:
            pc.label(ctx, 540, 330, ["PEHLI", "GUN", "CHUP"], v, red=("CHUP",), size=108, seed=4)


class Ghaav(Shot):
    """A comrade ties his dressing, he pushes on; EK KE BAAD: bunkers fall one after another, paper flags pop up."""
    CUES = {"e": ("EK KE BAAD", 0.55)}
    EV = (("0", 0.0, "thud"), ("e", 0.1, "boom"), ("e", 0.7, "boom"), ("e", 1.3, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["e"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.08, clamp(tq / b["e"])), k=0.2)
            delta(ctx, tq, rail=True)
            man(ctx, "ae_guard1", 250, 1800, 0.96, tq, pose="point", mood="fear", seed=2)
            go = clamp((tq - b["e"] * 0.55) / 0.5)
            ekka(ctx, 660 + 90 * go, 1830, 1.12, tq, mood="strain" if go == 0 else "firm", walk=go > 0)
        else:
            pc.cam(ctx, 540, 1250, 1.02, k=0.2)
            sc = 900 * clamp(u / 2.1)
            delta(ctx, tq, scroll=sc)
            for k in range(3):
                x = 620 + 520 * k - sc
                h = u - 0.1 - 0.6 * k
                bunker(ctx, x, 1560, 380, 280, tq, fire=flick(tq, 11, k) if h < 0 else 0, col="#5A4A38" if h < 0 else "#2E2620")
                if 0 < h < 1.0:
                    aw.blast(ctx, x, 1440, h, s=0.6)
                if h > 0.25:
                    q = ease((h - 0.25) / 0.25)
                    flag(ctx, x, 1560 - 270 * q, 0.75, tq)
            man(ctx, "ae_guard2", 110, 1710, 0.74, tq, pose="guard", walk=True, seed=3)
            ekka(ctx, 330, 1820, 1.0, tq, gun="rifle", fire=flick(tq, 7), walk=True, mood="strain")
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["GHAAYAL", "HUE", "PAR..."], t - 0.1, red=("GHAAYAL",), size=96, seed=5)
        else:
            pc.label(ctx, 540, 330, ["BUNKER", "PAR", "BUNKER"], u, red=("BUNKER",), size=100, seed=6)


class Imarat(Shot):
    """The building over the railway; DOOSRI MANZIL: a ring on the window, fire pours down, men flat behind the rails."""
    CUES = {"m": ("MANZIL", 0.35), "g": ("GOLIYAN", 0.65)}
    EV = (("0", 0.0, "whoosh"), ("m", 0.0, "thud"), ("g", 0.0, "boom"), ("g", 0.5, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u, v = tq - b["m"], tq - b["g"]
        z = ease(u / 0.6)
        ctx.save()
        pc.cam(ctx, 560, lerp(1150, 980, z), lerp(1.0, 1.16, z) - 0.08 * ease(v / 0.5), k=0.3)
        delta(ctx, tq, rail=True)
        f = flick(tq, 11) if v > 0 else 0
        building(ctx, 610, 1470, 1.02, tq, fire=f, dark=0.28)
        wx, wy = 610, 1470 - 560 * 1.02
        pc.cutout(ctx, lambda: maxim(ctx, wx - 14, wy + 40, 0.42, tq), edge=3)
        if v > 0:
            maxim(ctx, wx - 14, wy + 40, 0.42, tq, fire=0.6 + 0.4 * f)
            streaks(ctx, tq, wx - 180, wy - 30, -60, 1650, n=12, spread=330, seed=4)
        if 0 < u:
            ctx.new_path()
            ctx.arc(wx, wy - 40, 150, -1.2, -1.2 + math.tau * clamp(u / 0.35))
            stroke(ctx, hexc("#FF3A2A"), 12)
        for k, (w, x) in enumerate((("ae_guard2", 150), ("ae_guard1", 420))):
            man(ctx, w, x, 2010, 0.70, tq, pose="guard", mood="fear", seed=k)
        pc.torn_layer(ctx, 1730, "#1E3028", seed=617, amp=10, jag=5, shadow=0.36)
        ctx.restore()
        pc.label(ctx, 540, 330, ["DOOSRI", "MANZIL", "SE!"], t - b["m"] + 0.05, red=("DOOSRI", "MANZIL"), size=96, seed=7)


class Chadhai(Shot):
    """RENGKAR: he crawls below the fire; GRENADE: the arc into the window; DEEWAR: he climbs the brick wall."""
    CUES = {"g": ("GRENADE", 0.42), "w": ("DEEWAR", 0.7)}
    EV = (("0", 0.0, "whoosh"), ("g", 0.0, "whoosh"), ("g", 0.75, "boom"), ("w", 0.0, "whoosh"))

    def paint(self, ctx, t, tq, d, b):
        u, v = tq - b["g"], tq - b["w"]
        ctx.save()
        if v < 0:
            sx, sy = pc.shake(tq, b["g"] + 0.75, amp=24)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.06, clamp(tq / b["w"])), k=0.2)
            delta(ctx, tq)
            building(ctx, 760, 1530, 0.86, tq, fire=flick(tq, 11) if u < 0.75 else 0.2, dark=0.28)
            wx, wy = 760, 1530 - 560 * 0.86
            if u < 0.75:
                pc.cutout(ctx, lambda: maxim(ctx, wx - 14, wy + 34, 0.36, tq), edge=3)
                maxim(ctx, wx - 14, wy + 34, 0.36, tq, fire=0.6 + 0.4 * flick(tq, 11))
                streaks(ctx, tq, wx - 160, wy - 30, -260, 1330, n=8, spread=160, seed=5)
            if u < 0:
                crawler(ctx, "ae_ekka", 330 + 130 * clamp(tq / b["g"]), 1850, 0.92, tq, seed=1, mood="strain")
            else:
                p = fg.WHO["ae_ekka"]
                q = ease(u / 0.25)

                def arms():
                    fg.sleeve(ctx, p, (-88, -676), (-118, -560), (-106, -446), "fist", 1)
                    fg.sleeve(ctx, p, (88, -676), (lerp(150, 170, q), lerp(-760, -700, q)), (lerp(80, 262, q), lerp(-880, -790, q)), "fist", 1)
                ekka(ctx, 270, 1850, 1.0, tq, mood="strain", arms=arms)
                g = clamp((u - 0.15) / 0.6)
                if g < 1:
                    gx, gy = lerp(520, wx, g), lerp(1060, wy, g) - 330 * 4 * g * (1 - g)
                    pc.cutout(ctx, lambda: grenade(ctx, gx, gy, 1.1, u * 9), edge=4)
                elif u < 2.0:
                    aw.blast(ctx, wx, wy + 40, clamp((u - 0.75) / 1.1), s=0.75)
        else:
            q = clamp(v / 1.1)
            pc.cam(ctx, 540, lerp(1300, 1120, q), 1.04, k=0.4)
            wall(ctx, tq)
            paper_poly(ctx, [(640, 640), (1060, 640), (1060, 1010), (640, 1010)], "#D8C4A0", shadow=0.3, down=False)
            paper_poly(ctx, [(676, 676), (1026, 676), (1026, 980), (676, 980)], "#2A140C", shadow=0.0, edge=False, down=False)
            glow(ctx, 850, 840, 260, hexc("#FF7A2A"), 0.5 + 0.2 * math.sin(tq * 15))
            aw.smoke(ctx, tq, 860, 760, 80, -420, n=10, r=70, col="#3A3634", a=0.6)
            p = fg.WHO["ae_ekka"]
            w = math.sin(tq * 9)

            def arms():
                line(ctx, [(-96, -730), (70, -470)], hexc("#5A3A1E"), 14)
                fg.sleeve(ctx, p, (-88, -676), (-150, -790 + 30 * w), (-96, -930 + 60 * w), "fist", 1)
                fg.sleeve(ctx, p, (88, -676), (150, -790 - 30 * w), (100, -930 - 60 * w), "fist", -1)
            ekka(ctx, 610, lerp(2150, 1790, q), 1.0, tq, mood="strain", arms=arms, walk=True)
            pc.bits(ctx, tq, n=16, seed=8, cols=("#B8644A", "#7E3A2C"), fall=340, size=(6, 14), y0=900, y1=1900)
            pc.tear_in(ctx, v, col="#12283E")
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["RENGTE", "HUE..."], t - 0.1, red=("RENGTE",), size=104, seed=8)
        elif v < 0:
            pc.label(ctx, 540, 330, ["GRENADE!"], u, red=("GRENADE!",), size=124, seed=9)
        else:
            pc.label(ctx, 540, 330, ["DEEWAR", "CHADH", "GAYE"], v, red=("DEEWAR",), size=100, seed=10)


class Chup(Shot):
    """The upper window from close: Ekka stands in it, the gun hangs over the sill, smoke thins out."""
    CUES = {"c": ("CHUP", 0.5)}
    EV = (("0", 0.0, "boom"), ("0", 0.9, "thud"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1150, lerp(1.12, 1.0, ease(tq / d)), k=0.2)
        delta(ctx, tq)
        building(ctx, 540, 2560, 2.3, tq, fire=0.0, dark=0.22)
        glow(ctx, 540, 1230, 360, hexc("#FFB45A"), 0.7)
        ctx.save()                                                             # he stands inside the window frame
        ctx.rectangle(411, 1010, 258, 414)
        ctx.clip()
        ekka(ctx, 540, 1880, 0.92, tq, mood="firm", hurt=True, pose="guard")
        ctx.restore()
        for j in range(3):
            def bag(j=j):
                rrect(ctx, 384 + 104 * j, 1370, 118, 80, 34)
                rgba(ctx, hexc("#C8AE7A"))
                ctx.fill()
            pc.cutout(ctx, bag, edge=3)
        ctx.save()                                                             # the silent gun, tipped over the sill
        ctx.translate(500, 1400)
        ctx.rotate(-0.75 * ease((tq - 0.2) / 0.5))
        pc.cutout(ctx, lambda: maxim(ctx, 0, 90, 0.8, 0.0), edge=5)
        ctx.restore()
        ctx.restore()
        pc.label(ctx, 540, 330, ["DOOSRI", "BHI", "CHUP"], t - 0.1, red=("CHUP",), size=112, seed=11)


class Subah(Shot):
    """Sunrise, the flag over the building; USKE BAAD: he fades into the light, the Guards salute."""
    CUES = {"u": ("USKE", 0.42)}
    EV = (("0", 0.0, "whoosh"), ("u", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["u"]
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.07, clamp(tq / d)), k=0.1)
        delta(ctx, tq, dawn=1.0)
        sun_rays(ctx, tq, 540, 990, a=0.3)
        flag(ctx, 160, 1500, 1.35, tq)
        if u < 0:
            for k, (w, x, s) in enumerate((("ae_guard1", 260, 0.80), ("ae_guard2", 850, 0.80))):
                man(ctx, w, x, 1760, s, tq, pose="cheer", mood="smile", seed=k)
            ekka(ctx, 550, 1830, 1.04, tq, mood="smile")
        else:
            q = clamp((u - 0.2) / 1.7)
            glow(ctx, 540, 1250, 620, hexc("#FFF6D0"), 0.4 + 0.5 * q)
            ekka(ctx, 620, 1800 - 130 * q, 1.0, tq, mood="sad", a=max(0.0, 1 - q * 1.05)) if q < 0.95 else None

            def helmet():
                ctx.save()
                ctx.translate(620, 1740)
                ctx.scale(1.6, 1.7)
                form(ctx, [(-92, 0), (-80, -66), (0, -104), (80, -66), (92, 0)], JUNGLE[0], JUNGLE[2], (0, -104), (0, 0), k=0.18, w=2)
                form(ctx, [(-104, -10), (104, -10), (96, 12), (-96, 12)], JUNGLE[1], JUNGLE[2], (0, -10), (0, 12), k=0.06, w=1.4)
                for k in range(9):
                    circle(ctx, -88 + 22 * k, 20 + 8 * math.sin(k * 0.8), 14, hexc("#FF9A1E" if k % 2 else "#FFC83A"))
                ctx.restore()
            pc.cutout(ctx, helmet, edge=6)
            man(ctx, "ae_guard1", 130, 1890, 0.84, tq, pose="salute", mood="sad", seed=1)
            man(ctx, "ae_guard2", 335, 1870, 0.78, tq, pose="salute", mood="sad", seed=2)
            man(ctx, "ae_major", 930, 1890, 0.86, tq, pose="salute", mood="sad", flip=True, seed=3)
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["MORCHA", "JEET", "LIYA"], t - 0.1, red=("JEET",), size=104, seed=12)
        else:
            pc.bits(ctx, tq, n=20, seed=13, cols=("#FFE9A8", "#FFFFFF"), fall=-90, drift=20, size=(4, 10))


class End(Shot):
    """His green hills: the medal beside him; JAI HIND: the card, a mother and a boy salute."""
    CUES = {"j": ("JAI HIND", 0.45)}
    EV = (("0", 0.0, "boom"), ("j", 0.0, "whoosh"), ("j", 0.7, "tick"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["j"]
        z = ease(u / 0.6)
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.05, clamp(tq / d)), k=0.1)
        home(ctx, tq)
        my = lerp(200, 1010, ease(tq / 0.5)) + 190 * z
        pc.cutout(ctx, lambda: pvc_medal(ctx, 800, my, lerp(1.0, 0.8, z), shine=0.5 + 0.5 * math.sin(tq * 4)), edge=6)
        ekka(ctx, 470, lerp(1780, 1950, z), lerp(1.12, 1.04, z), tq, hurt=False, pose="attention" if u < 0 else "salute", mood="smile")
        naari_who = "bhuj_a"
        piece(ctx, lambda: naari(ctx, 160, 1900, 0.70, tq, who=naari_who, sari="red", pose="stand", mood="smile"), 160, 1900, tq, s=0.70, seed=6)
        man(ctx, "ae_boy", 860, 1960, 0.60, tq, pose="salute", mood="smile", flip=True, seed=7)
        ctx.restore()
        petals(ctx, tq)
        if u < 0:
            pc.label(ctx, 540, 330, ["PARAMVEER", "CHAKRA"], t - 0.1, red=("PARAMVEER",), size=106, seed=14)
        else:
            ending(__name__, ctx, t, ("COMMENT MEIN", "JAI HIND?"), at=b["j"], suggestions=("JAI HIND", "SALAAM", "EKKA AMAR"))


SCENES = [Hook(), Naqsha(), Bunker(), Ghaav(), Imarat(), Chadhai(), Chup(), Subah(), End()]
SCENE_CLASSES = {s["key"]: type(o) for s, o in zip(SPEC, SCENES)}

UPLOAD = {
    "titles": [
        "Albert Ekka: Ghaayal Jawan Ne 2 Machine Gun Kaise Chup Ki? #shorts",
        "Albert Ekka Param Vir Chakra | Gangasagar 1971 Ki Kahani #shorts",
        "1971: Doosri Manzil Ki Machine Gun Aur Albert Ekka #shorts",
    ],
    "thumb_text": "2 GUN, 1 JAWAN",
    "queries": ["albert ekka", "albert ekka param vir chakra", "gangasagar 1971"],
    "description": (
        "Albert Ekka: shareer par gehre ghaav the, phir bhi unhone doosri machine gun chup kar di.\n"
        "December 1971, Gangasagar (aaj ka Bangladesh). 14 Guards ke Lance Naik Albert Ekka ne pehle ek bunker ki machine gun chup "
        "ki, ghaayal hone ke baad bhi bunker jeette gaye. Phir ek imarat ki doosri manzil se goliyan barasne lagin. Woh rengkar "
        "pahunche, grenade phenka, deewar chadhe aur doosri gun bhi chup kar di. Morcha jeetne ke baad woh shaheed hue. Unhe Param "
        "Vir Chakra mila.\n\n"
        "Sources: Albert Ekka (Wikipedia), The Tribune.\n\n"
        "Jai Hind likhkar unhe salaam kijiye."
    ),
    "tags": ["albert ekka", "albert ekka param vir chakra", "gangasagar 1971", "14 guards", "1971 war", "param vir chakra", "jharkhand hero",
             "indian army", "lance naik albert ekka", "अल्बर्ट एक्का", "reality shift"],
    "hashtags": ["#Shorts", "#AlbertEkka", "#ParamVirChakra"],
    "pinned_comment": "Ghaayal the, phir bhi deewar chadh gaye. Albert Ekka ka naam aapne pehle suna tha: haan ya nahi? Jai Hind likhiye.",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 540, 1200, 1.0, k=0.0)
    delta(ctx, 0.5)
    building(ctx, 800, 1500, 0.80, 0.5, fire=0.9, dark=0.2)
    maxim(ctx, 786, 1086, 0.34, 0.5, fire=1.0)
    streaks(ctx, 0.5, 640, 1010, -200, 1200, n=8, spread=160, seed=5)
    ekka(ctx, 400, 2230, 1.62, 0.5, mood="strain")
    ctx.restore()
    headline(ctx, (("2 MACHINE GUN", 200, 165, "#FFFFFF"), ("1 JAWAN!", 390, 210, "#FFD23A")))
    pc.grain(ctx)


def main() -> None:
    run("albert_ekka_1971")


if __name__ == "__main__":
    main()
