"""Reality Shift Short - "INS Nilgiri: Is Jahaaz Ki Deewarein Tirchhi Kyon?" (~56 s, 8 scenes). PAPER CUT-OUT.

Slot: Sun 27 Dec 2026 (Reality Shift Naval Tech). Rebuilt 23 Dec 2026 to the channel standard: the frigate itself is
drawn (sloped hull and superstructure, integrated mast with the MF-STAR face, 76 mm gun, VLS cells, hangar, the 2022
naval ensign), every scene shows its line with motion, no subtitles (LEGO caption "paper_none"), torn-paper labels only.

  1. hook     - Dusk, open sea: the frigate sails in, enemy radar rings sweep in from the left and glance off its sloped walls
  2. khatra   - A boxy ordinary ship bounces the waves straight back to a coastal radar; cut: enemy scope, a big bright blip
  3. stealth  - Moonlit sea: Nilgiri, the same waves slide off upward; push-in on the mast; a tiny blip on a paper scope
  4. yard     - Mazagon Dock at dawn: Goliath crane, the designer with her drawing; the hull slides off the slipway, splash
  5. hathiyar - Foredeck close-up: VLS lids open, BrahMos leaps out; wide: MRSAM climbs, the 76 mm gun fires
  6. asw      - Ops room: sonar picks up a submarine, rocket + torpedo; cut: a naval helicopter lands on the stern deck
  7. twist    - Naval Dockyard Mumbai: ensign goes up, captain salutes; then seven frigates sail out one by one
  8. end      - Dawn: Nilgiri sails past, captain and sailor salute; torn-paper poll card

Facts (see SOURCES, all PIB / Ministry of Defence): Nilgiri is the lead ship of Project 17A, a follow-on of the Shivalik
class, "incorporating significant stealth features and reduced radar signatures"; designed by the Navy's Warship Design
Bureau, built by MDL Mumbai; keel 28 Dec 2017, launched 28 Sep 2019; 75% indigenisation content; BrahMos SSM, MRSAM,
76 mm gun, 30 mm + 12.7 mm CIWS, rockets and torpedoes for ASW; can operate Chetak, ALH, Sea King and MH-60R;
commissioned 15 Jan 2025 at Naval Dockyard Mumbai; seven P17A frigates (MDL + GRSE).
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
from shorts.apache_vs_prachand import main_rotor, tail_rotor
from shorts.chabahar import Cued

TOPIC = "INS NILGIRI PROJECT 17A STEALTH FRIGATE INDIAN NAVY"
OUTPUTS = {"edge": "ins_nilgiri_p17a_short.mp4", "files": "ins_nilgiri_p17a_short.mp4"}
LEGO = {"header": "paper_stamp", "caption": "paper_none", "transition": "paper_rip", "palette": "kraft", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 114
MUSIC_STYLE = "tension"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 59.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")
WHITE = (1, 1, 1)
INDIA_GREEN = hexc("#138808")
NAVY_BLUE = hexc("#1C2A5A")

SOURCES = [
    "PIB / Ministry of Defence, 20 Dec 2024 (Release ID 2086668): Yard 12651 (Nilgiri), the first Project 17A stealth "
    "frigate, delivered; designed by the Indian Navy's Warship Design Bureau, built by MDL Mumbai; seven P17A frigates at "
    "MDL and GRSE; CODOG propulsion; supersonic surface-to-surface missile, Medium Range Surface-to-Air Missile, 76 mm gun "
    "and close-in weapon systems; 75% indigenisation content; keel laid 28 Dec 2017, launched 28 Sep 2019.",
    "PIB / Ministry of Defence, 1 Jan 2025 (Release ID 2089205): Nilgiri, lead ship of Project 17A, 'incorporating "
    "significant stealth features and reduced radar signatures'; can operate Chetak, ALH, Sea King and MH-60R; to be "
    "commissioned 15 Jan 2025 at Naval Dockyard, Mumbai. PIB / PMO, 15 Jan 2025 (Release ID 2092999): commissioned.",
    "PIB / Ministry of Defence, 29 Nov 2025 (Release ID 2196229, Taragiri delivery): P17A weapon suite - BrahMos SSM, "
    "MFSTAR and MRSAM complex, 76 mm SRGM, 30 mm and 12.7 mm CIWS, rockets and torpedoes for anti-submarine warfare.",
    "PIB, 28 Sep 2019 (Release ID 1586548): Raksha Mantri launched Nilgiri at MDL, the first of seven new stealth frigates.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Dusk sea: the frigate sails in; radar rings glance off its sloped walls",
       [("इस जंगी जहाज़ की दीवारें तिरछी क्यों हैं?", "IS JANGI JAHAAZ KI DEEWAREIN TIRCHHI KYON HAIN?"),
        ("ताकि दुश्मन का रडार इसे आसानी से न पकड़ सके।", "TAAKI DUSHMAN KA RADAR ISE AASAANI SE NA PAKAD SAKE."),
        ("ये है आईएनएस नीलगिरी।", "YE HAI INS NILGIRI.")], "hook", RED),
    _s("khatra", "A boxy ship bounces radar waves straight back; enemy scope shows a big blip",
       [("समंदर में बड़ा जहाज़ छुप नहीं पाता।", "SAMANDAR MEIN BADA JAHAAZ CHHUP NAHI PAATA."),
        ("सीधी दीवारें रडार तरंगें वापस लौटाती हैं,", "SEEDHI DEEWAREIN RADAR TARANGEIN WAAPAS LAUTAATI HAIN,"),
        ("और दुश्मन की स्क्रीन पर बड़ा निशान चमकता है।", "AUR DUSHMAN KI SCREEN PAR BADA NISHAAN CHAMAKTA HAI.")], "build", RED),
    _s("stealth", "Moonlit sea: the waves slide off Nilgiri's angled walls; tiny blip",
       [("नीलगिरी, प्रोजेक्ट सत्रह ए का पहला स्टेल्थ फ्रिगेट है।", "NILGIRI, PROJECT SATRAH A KA PEHLA STEALTH FRIGATE HAI."),
        ("नौसेना के मुताबिक, इसका रडार सिग्नेचर कम रखा गया है—", "NAUSENA KE MUTAABIK, ISKA RADAR SIGNATURE KAM RAKHA GAYA HAI—"),
        ("तरंगें टकराकर दूसरी तरफ फिसल जाती हैं।", "TARANGEIN TAKRAAKAR DOOSRI TARAF PHISAL JAATI HAIN.")], "tell", SKY),
    _s("yard", "Mazagon Dock: designer with the drawing; the hull slides into the water",
       [("डिज़ाइन नौसेना का,", "DESIGN NAUSENA KA,"),
        ("निर्माण मुंबई के मझगांव डॉक में।", "NIRMAAN MUMBAI KE MAZAGON DOCK MEIN."),
        ("अट्ठाईस सितंबर दो हज़ार उन्नीस को ये पानी में उतरा,", "ATTHAAIS SEPTEMBER DO HAZAAR UNNEES KO YE PAANI MEIN UTRA,"),
        ("और पचहत्तर प्रतिशत सामान देसी।", "AUR PACHHATTAR PRATISHAT SAAMAAN DESI.")], "tell", GOLD),
    _s("hathiyar", "Foredeck: VLS opens, BrahMos launches; MRSAM climbs, the 76 mm gun fires",
       [("डेक के नीचे ब्रह्मोस सुपरसोनिक मिसाइलें,", "DECK KE NEECHE BRAHMOS SUPERSONIC MISSILEIN,"),
        ("हवाई खतरे के लिए मीडियम रेंज सरफेस टू एयर मिसाइलें,", "HAWAI KHATRE KE LIYE MEDIUM RANGE SURFACE TO AIR MISSILEIN,"),
        ("और आगे छिहत्तर एमएम की तोप।", "AUR AAGE CHHIHATTAR MM KI TOP.")], "punch", GOLD),
    _s("asw", "Ops room sonar finds a submarine; a naval helicopter lands on the stern deck",
       [("पनडुब्बी के लिए रॉकेट और टॉरपीडो,", "PANDUBBI KE LIYE ROCKET AUR TORPEDO,"),
        ("और पीछे डेक पर हेलीकॉप्टर उतर सकते हैं।", "AUR PEECHHE DECK PAR HELICOPTER UTAR SAKTE HAIN.")],
       "tell", SKY),
    _s("twist", "Naval Dockyard Mumbai: ensign up, captain salutes; then seven frigates sail out",
       [("पंद्रह जनवरी दो हज़ार पच्चीस को ये नौसेना में शामिल हुआ।", "PANDRAH JANUARY DO HAZAAR PACHCHEES KO YE NAUSENA MEIN SHAAMIL HUA."),
        ("पर असली बात— ये अकेला नहीं।", "PAR ASLI BAAT— YE AKELA NAHI."),
        ("इस क्लास के सात जहाज़ हैं।", "IS CLASS KE SAAT JAHAAZ HAIN.")], "low", SAFFRON),
    _s("end", "Dawn: Nilgiri sails past, captain and sailor salute; poll card",
       [("यानी समंदर में जो देर से दिखे, बढ़त उसी की।", "YAANI SAMANDAR MEIN JO DER SE DIKHE, BADHAT USI KI."),
        ("आपके हिसाब से बड़ी ताकत क्या है—", "AAPKE HISAAB SE BADI TAAKAT KYA HAI—"),
        ("छुपना, या दूर तक मार?", "CHHUPNA, YA DOOR TAK MAAR?")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "NILGIRI": GOLD, "STEALTH": SKY, "RADAR": RED, "BRAHMOS": GOLD, "MAZAGON": SKY,
    "NAUSENA": SAFFRON, "SAAT": GOLD, "TORPEDO": RED,
}

# ============================================================ cast
FG = 1660
NAVY_W = (hexc("#FFFFFF"), hexc("#D6DCE6"), hexc("#7E8898"))
BLUE_DRESS = (hexc("#6A86B8"), hexc("#3A5488"), hexc("#16244A"))
ENEMY_JK = (hexc("#8A8A7A"), hexc("#5A5A4C"), hexc("#24241C"))
OVERALL = (hexc("#F0A050"), hexc("#C86A22"), hexc("#5A2A0A"))
fg.WHO.setdefault("nil_capt", {"skin": fg.TAN, "cloth": NAVY_W, "hat": "peaked", "hatc": NAVY_W, "band": "#182442",
                               "tache": "#17131C", "hair": "#17131C", "age": 0.5, "iris": "#3A2414", "medals": 2, "rank": True})
fg.WHO.setdefault("nil_sailor", {"skin": fg.DEEP, "cloth": NAVY_W, "hat": "hair", "hair": "#181414", "age": 0.15,
                                 "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("nil_ops", {"skin": fg.FAIR, "cloth": BLUE_DRESS, "hat": "hair", "hair": "#241E1C", "tache": "#241E1C",
                              "age": 0.3, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("nil_radar", {"skin": fg.FAIR, "cloth": ENEMY_JK, "hat": "hair", "hair": "#3A3430", "age": 0.4,
                                "iris": "#4A3A22", "medals": 0, "beard": "#3A3430", "tache": "#3A3430"})
fg.WHO.setdefault("nil_designer", {"skin": fg.TAN, "cloth": fg.COAT, "hat": "bun", "hair": "#1A1418", "age": 0.2,
                                   "iris": "#3A2212", "woman": True, "glasses": True, "medals": 0})
fg.WHO.setdefault("nil_worker", {"skin": fg.DEEP, "cloth": OVERALL, "hat": "hair", "hair": "#141010", "tache": "#141010",
                                 "age": 0.45, "iris": "#3A2414", "medals": 0})


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


def man(ctx, x, feet, s, tq, who, pose="stand", mood="calm", flip=False, seed=0, enter=None, side=-1, **kw):
    piece(ctx, lambda: person(ctx, x, feet, s, tq, who, pose=pose, mood=mood, flip=flip, **kw), x, tq, s=s, feet=feet,
          seed=seed, enter=enter, side=side)


def sailor_cap(ctx):
    """White sailor's cap with a navy band (rig units, over person's head)."""
    ctx.save()
    ctx.translate(0, -792)
    ctx.scale(1.08, 1.08)
    form(ctx, [(-56, -38), (-62, -60), (-34, -80), (0, -86), (34, -80), (62, -60), (56, -38), (0, -46)], (1, 1, 1),
         hexc("#A8B0BC"), (-40, -84), (50, -40), k=0.15, w=1.4)
    form(ctx, [(-54, -46), (0, -54), (54, -46), (52, -32), (0, -40), (-52, -32)], hexc("#22305A"), hexc("#0A1028"),
         (0, -54), (0, -32), k=0.1, w=1)
    ctx.restore()


def hard_hat(ctx):
    ctx.save()
    ctx.translate(0, -792)
    ctx.scale(1.08, 1.08)
    form(ctx, [(-66, -30), (-52, -36), (-48, -70), (0, -96), (48, -70), (52, -36), (66, -30), (0, -40)], hexc("#FFE04A"),
         hexc("#B88A10"), (-40, -90), (50, -30), k=0.15, w=1.4, blobs=[(-20, -74, 20, 10, (1, 1, 1), 0.7)])
    line(ctx, [(0, -94), (0, -44)], hexc("#C89A18"), 6)
    ctx.restore()


def headset(ctx):
    ctx.save()
    ctx.translate(0, -792)
    ctx.scale(1.08, 1.08)
    ctx.new_sub_path()
    ctx.arc(0, -10, 56, math.pi * 1.05, math.pi * 1.95)
    stroke(ctx, hexc("#1A1A1E"), 8)
    for d in (-1, 1):
        rrect(ctx, d * 52 - 10, -16, 20, 34, 6)
        rgba(ctx, hexc("#2A2A30"))
        ctx.fill()
    line(ctx, [(52, 14), (30, 46), (12, 50)], hexc("#2A2A30"), 4)
    ctx.restore()


def binoculars(ctx):
    """Captain with binoculars at the eyes (front=, rig units)."""
    ctx.save()
    ctx.translate(0, -792)
    ctx.scale(1.08, 1.08)
    for d in (-1, 1):
        rrect(ctx, d * 20 - 14, -10, 28, 40, 8)
        rgba(ctx, hexc("#1C1C22"))
        ctx.fill()
        circle(ctx, d * 20, -12, 12, hexc("#3A4A6A"))
    ctx.restore()


# ============================================================ hardware (paper)
HULL_L, HULL_D = hexc("#98A3B0"), hexc("#3E4752")
SUP_L, SUP_D = hexc("#AEB8C4"), hexc("#4E5864")


def naval_ensign(ctx, x, y, w, t, a=1.0):
    """Indian naval ensign (2022): white field, tricolour canton, navy-blue octagon on the fly. Top-left at (x, y)."""
    h = w * 0.62
    wave = [3 * math.sin(t * 6 + k) for k in range(4)]
    ctx.save()
    ctx.translate(x, y)
    ctx.move_to(0, 0)
    for k in range(1, 4):
        ctx.line_to(w * k / 3, wave[k])
    ctx.line_to(w, h + wave[3])
    for k in range(2, -1, -1):
        ctx.line_to(w * k / 3, h + wave[k])
    ctx.close_path()
    rgba(ctx, (1, 1, 1), a)
    ctx.fill()
    for k, c in enumerate((SAFFRON, WHITE, INDIA_GREEN)):
        ctx.rectangle(2, 2 + k * h * 0.16, w * 0.42, h * 0.16)
        rgba(ctx, c, a)
        ctx.fill()
    circle(ctx, w * 0.21, 2 + h * 0.24, h * 0.05, NAVY_BLUE, a)
    cx, cy, r = w * 0.72, h * 0.55 + wave[2], h * 0.26
    ctx.move_to(cx + r, cy)
    for k in range(1, 8):
        an = k * math.tau / 8
        ctx.line_to(cx + r * math.cos(an), cy + r * math.sin(an))
    ctx.close_path()
    rgba(ctx, NAVY_BLUE, a)
    ctx.fill()
    circle(ctx, cx, cy, r * 0.45, GOLD, a)
    ctx.restore()


def frigate(ctx, x, y, s, tq, vls=0.0, gun=0.0, flags=0.0, hull_only=False, lights=0.0, flip=False, tilt=0.0, ensign=True):
    """Project 17A stealth frigate, side view, bow to +x, waterline at y=0, ~920 long at s=1: sloped hull with a flared
    bow, sloped superstructure, integrated pyramid mast with the MF-STAR face, enclosed funnel, hangar, 76 mm gun in a
    stealth shield, VLS hatches on the foredeck (vls 0..1 lifts the lids), the naval ensign at the stern."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt)
    ctx.scale(-s if flip else s, s)
    form(ctx, [(-450, -80), (-120, -88), (250, -100), (476, -126), (440, -66), (404, 16), (-444, 16)], HULL_L, HULL_D,
         (0, -126), (0, 16), k=0.02, w=1.6, blobs=[(0, -80, 420, 12, (1, 1, 1), 0.25)])
    line(ctx, [(-446, -44), (0, -50), (420, -66)], hexc("#56606C"), 3, 0.8)          # knuckle
    form(ctx, [(-444, 2), (404, 2), (400, 16), (-444, 16)], hexc("#7A2A24"), hexc("#3A100C"), (0, 2), (0, 16), k=0.0, w=1)
    if not hull_only:
        form(ctx, [(-330, -82), (-312, -176), (-112, -182), (-96, -86)], SUP_L, SUP_D, (-330, -182), (-96, -82), k=0.02, w=1.3)
        rrect(ctx, -300, -160, 120, 70, 4)                                              # hangar door
        rgba(ctx, hexc("#7E8894"))
        ctx.fill()
        for k in range(5):
            line(ctx, [(-300, -150 + 13 * k), (-180, -150 + 13 * k)], hexc("#5E6874"), 1.6, 0.8)
        form(ctx, [(-206, -180), (-190, -256), (-128, -258), (-116, -182)], hexc("#8C96A2"), hexc("#3A424C"), (-206, -258),
             (-116, -180), k=0.02, w=1.2)
        form(ctx, [(-192, -252), (-128, -254), (-130, -266), (-188, -264)], hexc("#2A2E34"), hexc("#101214"), (0, -266), (0, -252),
             k=0.0, w=1)
        form(ctx, [(-104, -86), (-84, -204), (172, -208), (218, -102)], SUP_L, SUP_D, (-104, -208), (218, -86), k=0.02, w=1.4,
             blobs=[(20, -190, 120, 10, (1, 1, 1), 0.35)])
        form(ctx, [(36, -206), (54, -264), (150, -264), (178, -206)], SUP_L, SUP_D, (36, -264), (178, -206), k=0.02, w=1.3)
        win = mix(hexc("#18222E"), hexc("#FFE6A0"), lights)
        form(ctx, [(60, -256), (148, -256), (160, -232), (52, -232)], win, mix(win, (0, 0, 0), 0.4), (52, -256), (160, -232),
             k=0.0, w=1)
        for k in range(5):
            line(ctx, [(70 + 18 * k, -256), (66 + 20 * k, -232)], hexc("#4E5864"), 2)
        form(ctx, [(20, -264), (46, -404), (104, -404), (138, -264)], hexc("#B8C2CC"), hexc("#56606C"), (20, -404), (138, -264),
             k=0.02, w=1.3)
        form(ctx, [(36, -372), (114, -372), (120, -322), (30, -322)], hexc("#3E4C62"), hexc("#141C2A"), (30, -372), (120, -322),
             k=0.0, w=1)                                                              # MF-STAR face
        for k in range(1, 4):
            line(ctx, [(34 + 22 * k, -372), (30 + 23 * k, -322)], hexc("#5A6A84"), 1.5, 0.8)
        line(ctx, [(33, -347), (118, -347)], hexc("#5A6A84"), 1.5, 0.8)
        form(ctx, [(56, -404), (76, -470), (94, -404)], hexc("#C0C8D2"), hexc("#5E6874"), (56, -470), (94, -404), k=0.0, w=1)
        line(ctx, [(76, -470), (76, -540)], hexc("#4A5462"), 5)
        line(ctx, [(46, -506), (106, -506)], hexc("#4A5462"), 4)
        circle(ctx, 76, -544, 7, hexc("#4A5462"))
        form(ctx, [(298, -106), (374, -112), (364, -150), (314, -148)], SUP_L, SUP_D, (298, -150), (374, -106), k=0.02, w=1.2)
        rec = 14 * gun
        line(ctx, [(360 - rec, -134), (458 - rec, -150)], hexc("#3A424C"), 11)
        for k in range(4):                                                            # VLS hatches
            hx = 222 + 20 * k
            ctx.save()
            ctx.translate(hx, -101 - k * 0.5)
            ctx.rotate(-1.2 * clamp(vls * 1.4 - k * 0.12))
            ctx.rectangle(0, -6, 16, 6)
            rgba(ctx, hexc("#5A6470"))
            ctx.fill()
            ctx.restore()
        line(ctx, [(-430, -120), (-330, -120)], hexc("#6A7480"), 3)                    # helideck rail
        for k in range(6):
            line(ctx, [(-430 + 20 * k, -120), (-430 + 20 * k, -84)], hexc("#6A7480"), 2)
    if ensign:
        line(ctx, [(-446, -80), (-446, -206)], hexc("#3A3A3A"), 4)
        naval_ensign(ctx, -446 - 78 * (1 if not flip else 1), -206, 78, tq)
    if flags > 0:
        r = random.Random(4)
        cols = ("#E8322A", "#FFD23A", "#1E5AC8", "#FFFFFF", "#2A9A4A")
        for seg in (((476, -126), (76, -540)), ((76, -540), (-446, -206))):
            (ax, ay), (bx, by) = seg
            for k in range(14):
                u = k / 14
                px, py = lerp(ax, bx, u), lerp(ay, by, u) + 18 * math.sin(math.pi * u)
                c = hexc(r.choice(cols))
                ctx.move_to(px, py)
                ctx.line_to(px + 10, py + 22 * flags)
                ctx.line_to(px - 10, py + 22 * flags)
                ctx.close_path()
                rgba(ctx, c)
                ctx.fill()
            line(ctx, [(lerp(ax, bx, u / 20), lerp(ay, by, u / 20) + 18 * math.sin(math.pi * u / 20)) for u in range(21)],
                 hexc("#2A2A2A"), 1.5, 0.8)
    ctx.restore()


def boxy_ship(ctx, x, y, s, tq):
    """A generic older warship with tall straight walls and a lattice mast (no flag, no number)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-420, -70), (400, -80), (440, -110), (400, 16), (-410, 16)], hexc("#8A8E86"), hexc("#3A3C36"), (0, -110), (0, 16),
         k=0.02, w=1.4)
    for bx, bw, bh in ((-280, 200, 110), (-40, 220, 170), (40, 120, 240)):
        ctx.rectangle(bx, -80 - bh, bw, bh)
        rgba(ctx, hexc("#9A9E96"))
        ctx.fill_preserve()
        stroke(ctx, hexc("#4A4C46"), 2)
    for k in range(4):
        ctx.rectangle(56 + 26 * k, -300, 16, 14)
        rgba(ctx, hexc("#2A2E30"))
        ctx.fill()
    for k in range(7):                                                                 # lattice mast
        y0 = -320 - 34 * k
        line(ctx, [(70 + 4 * k, y0), (130 - 4 * k, y0 - 34), (70 + 4 * k + 4, y0 - 34), (130 - 4 * k - 4, y0)], hexc("#4A4C46"), 3)
    line(ctx, [(100, -560), (100, -320)], hexc("#4A4C46"), 4)
    ctx.restore()


def coast_radar(ctx, x, y, s, tq):
    """Enemy coastal radar tower: lattice legs, a turning dish (generic, no nation)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(6):
        y0 = -60 * k
        line(ctx, [(-70 + 8 * k, y0), (70 - 8 * k - 8, y0 - 60)], hexc("#3A3430"), 5)
        line(ctx, [(70 - 8 * k, y0), (-70 + 8 * k + 8, y0 - 60)], hexc("#3A3430"), 5)
    line(ctx, [(-70, 0), (-22, -360)], hexc("#2A2420"), 8)
    line(ctx, [(70, 0), (22, -360)], hexc("#2A2420"), 8)
    ctx.save()
    ctx.translate(0, -400)
    ctx.scale(0.3 + 0.7 * abs(math.cos(tq * 1.5)), 1)
    form(ctx, [(-110, -60), (0, -80), (110, -60), (120, 0), (110, 60), (0, 80), (-110, 60), (-120, 0)], hexc("#C8C0B0"),
         hexc("#5A5448"), (-110, -80), (110, 80), k=0.15, w=1.4)
    ctx.restore()
    ctx.restore()


def scope(ctx, x, y, r, t, blip=1.0, bx=0.35, by=-0.2, glowy=1.0, rings=4):
    """Round radar scope: range rings, sweep, a ship blip whose size is `blip`."""
    for dx, dy, c, a in ((12, 14, (0.02, 0.02, 0.02), 0.5), (0, 0, hexc("#2A2C28"), 1.0)):
        ctx.arc(x + dx, y + dy, r + 22, 0, math.tau)
        rgba(ctx, c, a)
        ctx.fill()
    ctx.arc(x, y, r, 0, math.tau)
    rgba(ctx, hexc("#06200F"))
    ctx.fill()
    for k in range(1, rings + 1):
        ctx.new_sub_path()
        ctx.arc(x, y, r * k / rings, 0, math.tau)
        stroke(ctx, hexc("#3AE07A"), 2, 0.45)
    for an in range(0, 360, 30):
        a_ = math.radians(an)
        line(ctx, [(x, y), (x + r * math.cos(a_), y + r * math.sin(a_))], hexc("#3AE07A"), 1, 0.25)
    an = t * 2.2
    ctx.move_to(x, y)
    ctx.arc(x, y, r, an - 0.6, an)
    ctx.close_path()
    rgba(ctx, hexc("#3AE07A"), 0.3)
    ctx.fill()
    px, py = x + r * bx, y + r * by
    if blip > 0:
        glow(ctx, px, py, 90 * blip, hexc("#B8FFD0"), 0.5 * glowy)
        circle(ctx, px, py, 34 * blip, hexc("#D8FFE4"), 0.9)
    r_ = random.Random(5)
    for _ in range(5):
        a_, d_ = r_.uniform(0, math.tau), r_.uniform(0.3, 0.9)
        circle(ctx, x + r * d_ * math.cos(a_), y + r * d_ * math.sin(a_), 4, hexc("#7AFFA8"), 0.5)


def radar_rings(ctx, sx, sy, tq, reach=1400, n=4, col="#FFD27A", a0=-0.35, a1=0.35, speed=0.5, a=0.8):
    """Radar pulses travelling out from (sx, sy) as torn arcs."""
    for k in range(n):
        q = (tq * speed + k / n) % 1
        ctx.new_sub_path()
        ctx.arc(sx, sy, 80 + reach * q, a0, a1)
        stroke(ctx, hexc(col), 12 * (1 - q) + 3, a * (1 - q))


def bounce_arrows(ctx, pts, tq, col, back=True, a=1.0, w=10):
    """Wave rays hitting a wall: in along the first leg, out along the second (back to the source or up and away)."""
    for k, (p0, p1, p2) in enumerate(pts):
        q = (tq * 0.9 + k * 0.23) % 1
        if q < 0.5:
            u = q / 0.5
            line(ctx, [p0, (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u))], hexc(col), w, a)
        else:
            u = (q - 0.5) / 0.5
            line(ctx, [p0, p1], hexc(col), w * 0.5, a * 0.4)
            line(ctx, [p1, (lerp(p1[0], p2[0], u), lerp(p1[1], p2[1], u))], hexc(col), w, a * (1 - 0.6 * u))
            circle(ctx, lerp(p1[0], p2[0], u), lerp(p1[1], p2[1], u), w * 0.9, hexc(col), a * (1 - 0.6 * u))


def brahmos(ctx, x, y, s, ang, burn=1.0, t=0.0):
    """BrahMos (side view, nose to +x before rotation): white body, ogive nose, small mid wings, tail fins."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burn > 0:
        for k, (c, al) in enumerate(((hexc("#FF6A2B"), 0.7), (hexc("#FFD27A"), 0.9), ((1, 1, 0.95), 1.0))):
            f = burn * (1 + 0.2 * math.sin(t * 40 + k)) * (1 - 0.28 * k)
            ctx.move_to(-230, -22)
            ctx.line_to(-230 - 280 * f, 0)
            ctx.line_to(-230, 22)
            ctx.close_path()
            rgba(ctx, c, al)
            ctx.fill()
    form(ctx, [(-230, -26), (170, -26), (240, -10), (262, 0), (240, 10), (170, 26), (-230, 26)], hexc("#F4F4F0"), hexc("#9AA0A8"),
         (0, -26), (0, 26), k=0.05, w=1.4, blobs=[(0, -14, 180, 5, (1, 1, 1), 0.8)])
    ctx.rectangle(-40, -26, 14, 52)
    rgba(ctx, hexc("#2A2E36"))
    ctx.fill()
    for d in (-1, 1):
        form(ctx, [(-230, d * 26), (-180, d * 26), (-200, d * 70), (-230, d * 70)], hexc("#D8DCE0"), hexc("#7A808A"), (-230, 0),
             (-180, 0), k=0.02, w=1)
        form(ctx, [(20, d * 26), (60, d * 26), (46, d * 52), (28, d * 52)], hexc("#D8DCE0"), hexc("#7A808A"), (20, 0), (60, 0),
             k=0.02, w=1)
    ctx.restore()


def sam(ctx, x, y, s, ang, t=0.0):
    """Slim surface-to-air missile with its flame (generic MRSAM shape)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    f = 1 + 0.2 * math.sin(t * 44)
    ctx.move_to(-150, -12)
    ctx.line_to(-150 - 200 * f, 0)
    ctx.line_to(-150, 12)
    ctx.close_path()
    rgba(ctx, hexc("#FFD27A"), 0.95)
    ctx.fill()
    form(ctx, [(-150, -14), (120, -14), (170, 0), (120, 14), (-150, 14)], hexc("#E8ECEE"), hexc("#8A9096"), (0, -14), (0, 14), k=0.05, w=1)
    for d in (-1, 1):
        form(ctx, [(-150, d * 14), (-110, d * 14), (-128, d * 42), (-150, d * 42)], hexc("#C8CCD2"), hexc("#6A707A"), (-150, 0),
             (-110, 0), k=0.02, w=1)
    ctx.restore()


def submarine(ctx, x, y, s, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-220, 0), (-180, -36), (180, -36), (230, 0), (180, 36), (-180, 36)], hexc("#3AE07A"), hexc("#0A5A2A"), (0, -36), (0, 36),
         k=0.2, w=1)
    form(ctx, [(-40, -36), (-30, -90), (50, -90), (60, -36)], hexc("#3AE07A"), hexc("#0A5A2A"), (0, -90), (0, -36), k=0.05, w=1)
    ctx.restore()


def navy_heli(ctx, x, y, s, t, flip=False, tilt=0.0):
    """Generic grey naval helicopter, side view, nose to +x: cabin, cockpit glass, tail boom with the tail rotor, wheels."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(tilt)
    gl, gd = hexc("#9AA4AE"), hexc("#3A424C")
    form(ctx, [(-40, -40), (-380, -40), (-392, -16), (-40, 20)], gl, gd, (0, -40), (0, 20), k=0.04, w=1.6)
    form(ctx, [(-360, -40), (-392, -130), (-418, -132), (-404, -30)], gl, gd, (-418, -132), (-360, -30), k=0.04, w=1.4)
    tail_rotor(ctx, -404, -110, 46, t)
    form(ctx, [(-80, -70), (40, -96), (150, -84), (220, -40), (238, 4), (200, 40), (60, 52), (-80, 40), (-100, 0)], gl, gd,
         (40, -96), (40, 52), k=0.12, w=2, blobs=[(20, -70, 90, 12, (1, 1, 1), 0.3)])
    form(ctx, [(132, -70), (196, -42), (218, -4), (140, -6)], hexc("#D8F0FA"), hexc("#1E3E58"), (140, -70), (210, -4), k=0.06, w=2)
    rrect(ctx, -30, -60, 90, 80, 6)
    rgba(ctx, hexc("#6E7882"))
    ctx.fill()
    for wx in (-40, 150):
        line(ctx, [(wx, 44), (wx, 78)], hexc("#2A2E34"), 6)
        circle(ctx, wx, 82, 14, hexc("#141618"))
    line(ctx, [(20, -94), (20, -126)], hexc("#3A424C"), 10)
    main_rotor(ctx, 20, -128, 380, t, 4, 1.0)
    ctx.restore()


# ============================================================ paper worlds
def wave_band(ctx, y, col, tq, amp=14, k=0.016, speed=1.6, seed=0, shadow=0.25):
    """Torn-paper sea strip whose top edge rolls with time (the waves move)."""
    r = random.Random(seed)
    ph = r.uniform(0, math.tau)
    pts = []
    for i in range(0, 125):
        x = -700 + 20 * i
        pts.append((x, y - amp * math.sin(x * k + ph + tq * speed) - amp * 0.35 * math.sin(x * k * 2.3 + ph * 2 - tq * speed * 1.3)
                    + r.uniform(-3, 3)))
    if shadow:
        pc._poly_down(ctx, pts, 0, -10)
        ctx.set_source_rgba(0.06, 0.03, 0.02, shadow)
        ctx.fill()
    pc._poly_down(ctx, pts, 0, -4)
    ctx.set_source_rgba(*pc.PAPER, 0.85)
    ctx.fill()
    pc._poly_down(ctx, pts)
    ctx.set_source_rgb(*hexc(col))
    ctx.fill()


def sky(ctx, cols, seed=1, span=1000):
    pc.paper_sky(ctx, tuple(hexc(c) for c in cols), seed=seed, top=120, span=span)


def dusk_sea(ctx, tq, horizon=1180):
    sky(ctx, ("#2A2440", "#6A3E5A", "#C8645A", "#F0A062"), seed=11)
    glow(ctx, 820, horizon - 60, 300, hexc("#FFC27A"), 0.5)
    pc.disc(ctx, 820, horizon - 40, 80, "#FFD08A")
    wave_band(ctx, horizon, "#3A4E7E", tq, amp=6, speed=0.8, seed=12, shadow=0.15)


def dusk_sea_front(ctx, tq, horizon=1180):
    for k, (dy, c) in enumerate(((150, "#2E4272"), (330, "#243864"), (560, "#1A2C54"))):
        wave_band(ctx, horizon + dy, c, tq, amp=12 + 4 * k, speed=1.4 + 0.4 * k, seed=13 + k)


def night_sea(ctx, tq, horizon=1200, moon=True):
    sky(ctx, ("#060C1E", "#0E1C3A", "#1A2E54", "#2A4270"), seed=21)
    r = random.Random(22)
    for _ in range(40):
        circle(ctx, r.uniform(0, W), r.uniform(150, horizon - 200), r.uniform(1.5, 3.5), (1, 1, 0.9), r.uniform(0.3, 0.8))
    if moon:
        glow(ctx, 230, 640, 220, hexc("#E8F0FF"), 0.35)
        pc.disc(ctx, 230, 640, 70, "#F2F0E0")
    wave_band(ctx, horizon, "#1C3058", tq, amp=6, speed=0.7, seed=23, shadow=0.15)


def night_sea_front(ctx, tq, horizon=1200):
    for k, (dy, c) in enumerate(((160, "#162848"), (360, "#11203C"), (600, "#0A162C"))):
        wave_band(ctx, horizon + dy, c, tq, amp=12 + 4 * k, speed=1.2 + 0.4 * k, seed=24 + k)
    for k in range(6):                                                                  # moon glitter
        x = 230 + 40 * math.sin(tq * 2 + k)
        line(ctx, [(x - 60 + 10 * k, horizon + 40 + 50 * k), (x + 60 - 10 * k, horizon + 40 + 50 * k)], (1, 1, 0.9), 4, 0.4)


def dawn_sea(ctx, tq, horizon=1250):
    sky(ctx, ("#F6C886", "#F0A062", "#E8B878", "#9AB8D8"), seed=41)
    glow(ctx, 540, horizon - 40, 340, hexc("#FFE08A"), 0.6)
    pc.disc(ctx, 540, horizon - 20, 100, "#FFE08A")
    pc.rays(ctx, 540, horizon - 20, 18, 900, "#FFD27A", "#F8C07A", rot=tq * 0.06, a=0.18)
    wave_band(ctx, horizon, "#4A78A8", tq, amp=6, speed=0.8, seed=42, shadow=0.15)


def dawn_sea_front(ctx, tq, horizon=1250):
    for k, (dy, c) in enumerate(((150, "#3A68A0"), (320, "#2E5890"), (520, "#244A7E"))):
        wave_band(ctx, horizon + dy, c, tq, amp=12 + 4 * k, speed=1.4 + 0.3 * k, seed=43 + k)


def bow_spray(ctx, x, y, tq, s=1.0, a=0.8):
    r = random.Random(int(tq * 12))
    for k in range(10):
        dx, dy = r.uniform(-40, 60) * s, r.uniform(-70, 0) * s
        circle(ctx, x + dx, y + dy, r.uniform(8, 20) * s, (1, 1, 1), a * r.uniform(0.5, 1))
    for k in range(5):                                                                    # wake streaks
        line(ctx, [(x - 900 * s + 120 * k * s, y + 14 + 6 * k), (x - 700 * s + 120 * k * s, y + 14 + 6 * k)], (1, 1, 1), 5, 0.45)


def radar_room(ctx, tq):
    ctx.set_source_rgb(*hexc("#141A16"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(6):                                                                    # wall panels
        rrect(ctx, -60 + 200 * k, 560, 180, 760, 8)
        rgba(ctx, hexc("#1E2620"))
        ctx.fill()
    for k in range(10):
        circle(ctx, 40 + 110 * k, 600, 6, hexc("#E0503A") if (k + int(tq * 3)) % 4 == 0 else hexc("#3A4A3A"))
    pc.torn_layer(ctx, 1460, hexc("#2A3028"), seed=31, amp=8, jag=4, shadow=0.4)


def shipyard(ctx, tq):
    sky(ctx, ("#BFD8EE", "#E8D2B0", "#F0B888", "#C8946A"), seed=51)
    glow(ctx, 820, 900, 260, hexc("#FFE0A0"), 0.4)
    for bx, bh, c in ((60, 380, "#8A8A90"), (260, 300, "#9A9AA0"), (980, 340, "#8A8A90")):   # sheds behind
        ctx.rectangle(bx - 120, 1300 - bh, 240, bh)
        rgba(ctx, hexc(c))
        ctx.fill()
    for lx in (120, 940):                                                                # Goliath crane legs
        form(ctx, [(lx - 30, 1500), (lx - 14, 640), (lx + 14, 640), (lx + 30, 1500)], hexc("#E8C23A"), hexc("#8A6A10"),
             (lx - 30, 640), (lx + 30, 1500), k=0.0, w=1.2)
    form(ctx, [(60, 600), (1020, 600), (1020, 680), (60, 680)], hexc("#E8C23A"), hexc("#8A6A10"), (0, 600), (0, 680), k=0.0, w=1.4)
    for k in range(12):
        line(ctx, [(80 + 80 * k, 604), (120 + 80 * k, 676)], hexc("#A07A18"), 3, 0.8)
    tx = 540 + 220 * math.sin(tq * 0.6)                                                  # trolley + hook
    rrect(ctx, tx - 50, 680, 100, 40, 6)
    rgba(ctx, hexc("#C83A2A"))
    ctx.fill()
    line(ctx, [(tx, 720), (tx, 860)], hexc("#2A2A2A"), 3)
    form(ctx, [(tx - 14, 860), (tx + 14, 860), (tx + 6, 890), (tx - 6, 890)], hexc("#4A4A4A"), hexc("#1A1A1A"), (0, 860), (0, 890), k=0.0, w=1)


def ops_room(ctx, tq):
    ctx.set_source_rgb(*hexc("#101828"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(5):
        rrect(ctx, -40 + 240 * k, 560, 220, 640, 10)
        rgba(ctx, hexc("#18243A"))
        ctx.fill()
    for k in range(3):                                                                   # small side displays
        x0 = 60 + 340 * k
        rrect(ctx, x0, 1180, 260, 140, 8)
        rgba(ctx, hexc("#0A1A2A"))
        ctx.fill()
        pts = [(x0 + 10 + 240 * i / 20, 1250 + 30 * math.sin(i * 0.8 + tq * 3 + k)) for i in range(21)]
        line(ctx, pts, hexc("#5AC8FF"), 3, 0.8)


def console(ctx, x, y, w, tq):
    form(ctx, [(x - w / 2, y), (x + w / 2, y), (x + w / 2 + 30, y + 400), (x - w / 2 - 30, y + 400)], hexc("#3A4658"), hexc("#141C28"),
         (0, y), (0, y + 400), k=0.0, w=1.4)
    for k in range(6):
        circle(ctx, x - w / 2 + 40 + k * (w - 80) / 5, y + 40, 9, hexc("#FFB040") if (k + int(tq * 4)) % 3 == 0 else hexc("#4AE07A"))


def helideck(ctx, tq, horizon=1050):
    sky(ctx, ("#3A4A7A", "#7A6A8A", "#D8906A", "#F2B87A"), seed=61)
    wave_band(ctx, horizon, "#3A5A8A", tq, amp=8, speed=1.0, seed=62, shadow=0.15)
    wave_band(ctx, horizon + 120, "#2E4E7E", tq, amp=10, speed=1.3, seed=63)
    form(ctx, [(-300, 1500), (1380, 1500), (1500, 1920), (-420, 1920)], hexc("#6A7480"), hexc("#2E343C"), (0, 1500), (0, 1920),
         k=0.0, w=1.6)                                                                   # flight deck in perspective
    ctx.save()
    ctx.translate(540, 1700)
    ctx.scale(1, 0.28)
    ctx.new_sub_path()
    ctx.arc(0, 0, 330, 0, math.tau)
    stroke(ctx, (1, 1, 1), 22, 0.9)
    ctx.restore()
    line(ctx, [(540, 1500), (540, 1920)], hexc("#FFD23A"), 10, 0.9)
    line(ctx, [(-300, 1500), (1380, 1500)], (1, 1, 1), 8, 0.9)
    for k in range(14):
        line(ctx, [(-300 + 120 * k, 1500), (-300 + 120 * k, 1420)], hexc("#C8CED6"), 4)
    line(ctx, [(-300, 1420), (1380, 1420)], hexc("#C8CED6"), 5)


def dockyard(ctx, tq):
    sky(ctx, ("#8FC8F0", "#B8DCF4", "#F4E8C8", "#F0C890"), seed=71)
    for k, (bx, bh) in enumerate(((80, 260), (240, 360), (420, 220), (700, 320), (900, 280))):   # Mumbai skyline
        ctx.rectangle(bx - 70, 1180 - bh, 140, bh)
        rgba(ctx, hexc("#9AA8B8"))
        ctx.fill()
        for j in range(int(bh / 60)):
            ctx.rectangle(bx - 50, 1180 - bh + 20 + 60 * j, 100, 10)
            rgba(ctx, hexc("#C8D2DE"))
            ctx.fill()
    wave_band(ctx, 1180, "#5A8AB8", tq, amp=5, speed=0.6, seed=72, shadow=0.15)


def dockyard_front(ctx, tq):
    wave_band(ctx, 1300, "#4A7AA8", tq, amp=8, speed=0.9, seed=73)
    pc.torn_layer(ctx, 1440, hexc("#B8AE9A"), seed=74, amp=6, jag=4, shadow=0.35)          # pier
    pc.torn_layer(ctx, 1500, hexc("#9A9080"), seed=75, amp=5, jag=3, shadow=0.3)
    for k in range(9):
        circle(ctx, 60 + 120 * k, 1470, 14, hexc("#3A3630"))


def calendar_slip(ctx, x, y, top, mid, rot=-0.04):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.rectangle(-230, -120, 460, 240)
    ctx.set_source_rgb(*hexc("#FFF8EA"))
    ctx.fill()
    ctx.rectangle(-230, -120, 460, 76)
    ctx.set_source_rgb(*hexc("#1C2A5A"))
    ctx.fill()
    text(ctx, top, 0, -82, 46, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, mid, 0, 30, 84, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: the frigate already on screen at dusk; enemy radar rings sweep in from the left and glance off its
    sloped walls up into the sky; on NILGIRI the camera has pushed in on the mast."""
    accent = RED

    def beats(self, d):
        return {"r": self.cue("RADAR", d * 0.40), "n": self.cue("NILGIRI", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["r"], "beep"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["r"]) / 1.6)
        sx, sy = pc.shake(tq, b["n"], amp=16)
        ship_x = lerp(580, 500, clamp(tq / max(d, 0.1)))
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(540, ship_x + 80, push), lerp(1060, 1000, push), lerp(1.05, 1.4, push), k=lerp(0.0, 1.0, push))
        dusk_sea(ctx, tq)
        pc.cutout(ctx, lambda: frigate(ctx, ship_x, 1240, 1.02, tq, lights=0.6), edge=6)
        bow_spray(ctx, ship_x + 450, 1230, tq)
        dusk_sea_front(ctx, tq, horizon=1210)
        pc.bits(ctx, tq, n=18, seed=3, cols=("#FFFFFF", "#D8E8F8"), fall=-40, drift=60, size=(5, 11), y0=1250, y1=1500, a=0.7)
        if tq > b["r"] - 0.3:
            radar_rings(ctx, -380, 980, tq, reach=900, a0=-0.25, a1=0.25, speed=0.6, col="#FF6A5A", a=0.85)
            bounce_arrows(ctx, [((-60, 980), (ship_x - 110, 1080), (ship_x - 300, 560)),
                                ((-60, 1020), (ship_x + 70, 1020), (ship_x - 60, 430)),
                                ((-60, 880), (ship_x + 50, 880), (ship_x - 120, 320))], tq, "#FF4A3A", w=14)
        ctx.restore()
        pc.pulse(ctx, (tq - b["n"]) / 0.6, a=0.4)
        pc.label(ctx, 540, 330, ["DEEWAREIN", "TIRCHHI", "KYON?"], t - 0.05, red=("TIRCHHI",), size=88, seed=1)
        pc.label(ctx, 540, 470, ["INS", "NILGIRI"], t - b["n"], red=("NILGIRI",), size=92, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Khatra(Cued):
    """A boxy ordinary warship: the coastal radar's waves hit its straight walls and come straight back; cut to the
    enemy radar room where a big blip shines, the operator points and smiles."""
    accent = RED

    def beats(self, d):
        return {"s": self.cue("SEEDHI", d * 0.25), "c": self.cue("SCREEN", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"], "zap"), (b["c"], "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["c"]:
            u = clamp(tq / max(b["c"], 0.1))
            ctx.save()
            pc.cam(ctx, 540, 1060, lerp(1.0, 1.12, u), k=0.0)
            night_sea(ctx, tq, moon=False)
            pc.torn_layer(ctx, 1240, hexc("#2A2A26"), seed=81, amp=30, wave=0.01, jag=6, shadow=0.3)  # coast spit
            piece(ctx, lambda: coast_radar(ctx, 200, 1260, 0.85, tq), 200, tq, s=0.85, w=160, h=520, feet=1260, seed=3)
            pc.cutout(ctx, lambda: boxy_ship(ctx, 680, 1290, 0.66, tq), edge=6)
            night_sea_front(ctx, tq, horizon=1290)
            radar_rings(ctx, 200, 920, tq, reach=600, a0=-0.3, a1=0.3, speed=0.6, col="#FFD27A")
            if tq > b["s"] - 0.2:
                bounce_arrows(ctx, [((260, 900), (600, 1080), (260, 920)), ((260, 940), (660, 1160), (260, 960)),
                                    ((260, 860), (720, 980), (260, 880))], tq, "#FF4A3A", w=12)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BADA", "JAHAAZ"], t - 0.05, red=("BADA",), size=96, seed=3)
            pc.label(ctx, 540, 470, ["SEEDHI", "DEEWAREIN"], t - b["s"], red=("SEEDHI",), size=78, bg="#FFF2D0", seed=4)
        else:
            u = tq - b["c"]
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.12, clamp(u / 2)), k=0.0)
            radar_room(ctx, tq)
            pc.cutout(ctx, lambda: scope(ctx, 540, 860, 300, tq, blip=lerp(0.6, 1.3, _ease(u / 0.8)), bx=0.4, by=-0.25), edge=8)
            man(ctx, 300, 2060, 1.0, tq, "nil_radar", pose="cheer" if u > 1.6 else ("point" if u > 0.4 else "stand"),
                mood="smile" if u > 0.4 else "calm", flip=False, seed=4, front=lambda: headset(ctx))
            ctx.restore()
            pc.pulse(ctx, u / 0.6, col=(0.2, 0.9, 0.4), a=0.35)
            pc.label(ctx, 540, 330, ["SCREEN", "PAR", "CHAMAK"], u, red=("CHAMAK",), size=88, seed=5)
            pc.tear_in(ctx, u, col="#0A0E0A", seed=31)
        pc.grain(ctx)


class Stealth(Cued):
    """Moonlit sea: Nilgiri; the same radar waves hit its sloped walls and slide up and away; push in on the mast;
    a little paper scope shows only a faint dot."""
    accent = SKY

    def beats(self, d):
        return {"m": self.cue("MUTAABIK", d * 0.40), "t": self.cue("TARANGEIN", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["m"], "beep"), (b["t"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["m"]) / 1.2)
        ctx.save()
        pc.cam(ctx, lerp(540, 560, push), lerp(1000, 900, push), lerp(1.0, 1.6, push), k=push)
        night_sea(ctx, tq)
        pc.cutout(ctx, lambda: frigate(ctx, 520, 1230, 0.95, tq, lights=1.0), edge=6)
        bow_spray(ctx, 520 + 420, 1220, tq, a=0.6)
        night_sea_front(ctx, tq, horizon=1230)
        radar_rings(ctx, -300, 1000, tq, reach=900, a0=-0.3, a1=0.3, speed=0.6, col="#8FD8FF", a=0.6)
        bounce_arrows(ctx, [((-40, 940), (440, 1010), (300, 560)), ((-40, 860), (560, 900), (420, 420)),
                            ((-40, 1060), (420, 1120), (230, 700))], tq, "#8FD8FF", back=False, w=9)
        ctx.restore()
        if tq > b["t"]:
            u = tq - b["t"]
            pc.cutout(ctx, lambda: scope(ctx, 820, 1500, 170, tq, blip=0.18, bx=0.4, by=-0.25, glowy=0.2, rings=3), edge=6)
            man(ctx, 330, 2060, 0.7, tq, "nil_radar", pose="behind" if u < 0.5 else ("stand" if u < 1.2 else "point"), mood="fear", flip=False, seed=14,
                enter=b["t"], side=-1, front=lambda: headset(ctx))
            pc.label(ctx, 820, 1730, ["CHHOTA", "NISHAAN"], u, size=46, bg="#F2E2BE", seed=8, rot=0.02)
            pc.pulse(ctx, u / 0.6, col=(0.3, 0.7, 1.0), a=0.3)
        pc.label(ctx, 540, 330, ["PROJECT", "17A"], t - 0.05, red=("17A",), size=104, seed=6)
        pc.label(ctx, 540, 470, ["KAM", "RADAR", "SIGNATURE"], t - b["m"], red=("KAM",), size=70, bg="#FFF2D0", seed=7)
        pc.tear_in(ctx, t, col="#060C1E", seed=32)
        pc.grain(ctx)


class Yard(Cued):
    """Mazagon Dock at dawn: the Warship Design Bureau designer holds up the drawing, the hull sits on the slipway;
    on UTRA it slides stern-first into the water with a splash, the yard worker cheers."""
    accent = GOLD

    def beats(self, d):
        return {"m": self.cue("MAZAGON", d * 0.22), "u": self.cue("ATTHAAIS", d * 0.50), "p": self.cue("PACHHATTAR", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["m"], "tick"), (b["u"], "thud"), (b["p"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        slide = _ease((tq - b["u"] - 0.3) / 1.2)
        splash = clamp((tq - b["u"] - 0.9) / 1.0)
        sx, sy = pc.shake(tq, b["u"] + 1.0, amp=12)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(520, 580, slide), 1200, lerp(1.0, 1.1, clamp(tq / max(d, 0.1))), k=0.0)
        shipyard(ctx, tq)
        wave_band(ctx, 1250, "#4A7AA8", tq, amp=8, speed=0.9, seed=52)
        form(ctx, [(-300, 1060), (470, 1250), (470, 1920), (-300, 1920)], hexc("#A89A80"), hexc("#5A5040"), (0, 1060), (0, 1920),
             k=0.0, w=1.4)                                                                # slipway, running down into the water
        for k in range(9):
            line(ctx, [(-260 + 82 * k, 1074 + 20 * k), (-260 + 82 * k, 1110 + 20 * k)], hexc("#6A5A40"), 6)
        hx = lerp(380, 640, slide)
        hy = lerp(1212, 1275, slide)
        tilt = lerp(0.24, 0.0, slide)
        pc.cutout(ctx, lambda: frigate(ctx, hx, hy, 0.78, tq, hull_only=True, flip=True, tilt=tilt, ensign=False), edge=6)
        wave_band(ctx, 1300, "#3A6A98", tq, amp=10, speed=1.2, seed=53)
        if splash > 0:
            for k in range(16):
                an = -math.pi * (0.1 + 0.8 * rnd(k, 3))
                rr = 300 * splash * (0.5 + rnd(k, 4))
                circle(ctx, 360 + rr * math.cos(an), 1270 + rr * math.sin(an) + 300 * splash ** 2, 24 * (1 - splash) + 6, (1, 1, 1),
                       0.9 * (1 - splash))
        pc.torn_layer(ctx, 1640, hexc("#8A7A60"), seed=54, amp=8, jag=4, shadow=0.35)
        man(ctx, 190, 2120, 0.85, tq, "nil_designer", pose="show" if tq < b["u"] else ("point" if splash < 0.3 else "cheer"),
            mood="smile", flip=False, seed=5)
        man(ctx, 890, 2120, 0.85, tq, "nil_worker", pose="cheer" if splash > 0.1 else ("point" if slide > 0.05 else "stand"),
            mood="smile" if splash > 0.1 else "calm", flip=True, seed=6, front=lambda: hard_hat(ctx))
        ctx.restore()
        if b["m"] < tq < b["u"] + 0.8:
            pc.cutout(ctx, lambda: calendar_slip(ctx, 760, 820, "LAUNCH", "28 SEP 2019"), edge=6)
        pc.label(ctx, 540, 330, ["MAZAGON", "DOCK"], t - b["m"], red=("MAZAGON",), size=100, seed=9)
        pc.label(ctx, 540, 470, ["75%", "DESI"], t - b["p"], red=("75%",), size=92, bg="#FFF2D0", seed=10)
        pc.bits(ctx, tq, n=14, seed=9, cols=("#FFD27A", "#FFFFFF"), fall=60, y0=600, y1=1300, a=0.6 * (splash > 0))
        pc.tear_in(ctx, t, col="#2A2018", seed=33)
        pc.grain(ctx)


class Hathiyar(Cued):
    """Foredeck close-up at dusk: the VLS lids lift and BrahMos leaps out in smoke, camera tilts up with it; then wide:
    an MRSAM climbs, the 76 mm gun fires with a flash."""
    accent = GOLD

    def beats(self, d):
        return {"b": self.cue("BRAHMOS", d * 0.10), "m": self.cue("MEDIUM", d * 0.45), "g": self.cue("TOP", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(b["b"], "boom"), (b["m"], "whoosh"), (b["g"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["m"]:
            u = tq - b["b"]
            lift = _ease(u / 0.4)
            rise = max(0.0, u - 0.4)
            sx, sy = pc.shake(tq, b["b"] + 0.4, amp=20)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, lerp(1100, 860, _ease(rise / 1.2)), lerp(1.0, 1.08, clamp(u / 2)), k=0.0)
            sky(ctx, ("#1A1E3A", "#4A3A5A", "#B85A4A", "#F0905A"), seed=91)
            wave_band(ctx, 1200, "#2E3E6A", tq, amp=6, speed=0.8, seed=92, shadow=0.15)
            form(ctx, [(-200, 1340), (1280, 1300), (1400, 1920), (-300, 1920)], hexc("#7A848E"), hexc("#3A424A"), (0, 1300), (0, 1920),
                 k=0.0, w=1.6)                                                            # deck
            form(ctx, [(-200, 1340), (-200, 560), (140, 600), (180, 1330)], SUP_L, SUP_D, (-200, 560), (180, 1340), k=0.0, w=1.4)
            form(ctx, [(-160, 660), (120, 690), (130, 760), (-160, 740)], hexc("#18222E"), hexc("#0A0E14"), (0, 660), (0, 760),
                 k=0.0, w=1)                                                              # bridge windows
            for r_ in range(2):                                                          # VLS cells in perspective
                for c_ in range(4):
                    cx, cy = 420 + 150 * c_ + 40 * r_, 1420 + 130 * r_
                    form(ctx, [(cx - 60, cy - 40), (cx + 60, cy - 40), (cx + 70, cy + 40), (cx - 70, cy + 40)], hexc("#2A3038"),
                         hexc("#0E1014"), (0, cy - 40), (0, cy + 40), k=0.0, w=1)
                    ctx.save()
                    ctx.translate(cx - 60, cy - 40)
                    ctx.rotate(-1.3 * lift * (1 if (r_ + c_) % 2 == 0 else 0.0))
                    ctx.rectangle(0, -12, 120, 14)
                    rgba(ctx, hexc("#8A949E"))
                    ctx.fill()
                    ctx.restore()
            if rise > 0:
                my = lerp(1380, -200, clamp(rise / 1.6) ** 1.4)
                aw.smoke(ctx, tq, 600, my + 300, 0, 900, n=14, r=50, col="#E8E4DC", a=0.75, fire=False)
                soft(ctx, 600, 1420, 220, 90, hexc("#F0E8DC"), 0.8)
                pc.cutout(ctx, lambda: brahmos(ctx, 600, my, 1.0, -math.pi / 2, burn=1.0, t=tq), edge=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BRAHMOS"], t - b["b"], red=("BRAHMOS",), size=112, seed=11)
            pc.label(ctx, 540, 470, ["SUPERSONIC"], t - b["b"] - 0.6, size=74, bg="#FFF2D0", seed=12)
        else:
            u = tq - b["m"]
            fire = tq - b["g"]
            sx, sy = pc.shake(tq, b["g"], amp=18)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 600, 1060, lerp(1.15, 1.0, _ease(u / 1.0)), k=0.0)
            dusk_sea(ctx, tq, horizon=1200)
            pc.cutout(ctx, lambda: frigate(ctx, 480, 1260, 0.9, tq, vls=1.0, gun=max(0.0, 1 - fire * 4) if fire > 0 else 0.0,
                                           lights=0.5), edge=6)
            mx, my = lerp(700, 980, clamp(u / 1.5)), lerp(1060, 300, clamp(u / 1.5) ** 1.2)
            aw.smoke(ctx, tq, mx - 40, my + 120, -260, 700, n=12, r=26, col="#EDE8DC", a=0.6, fire=False)
            pc.cutout(ctx, lambda: sam(ctx, mx, my, 0.8, -1.2, t=tq), edge=4)
            if fire > 0:
                q = clamp(fire / 0.35)
                glow(ctx, 900, 1120, 160 * (1 - q) + 40, hexc("#FFD27A"), 0.9 * (1 - q))
                soft(ctx, 900 + 120 * q, 1110 - 30 * q, 90 + 80 * q, 60 + 40 * q, hexc("#D8D2C8"), 0.6 * (1 - q * 0.5))
            dusk_sea_front(ctx, tq, horizon=1200)
            ctx.restore()
            pc.pulse(ctx, fire / 0.5, col=(1.0, 0.6, 0.2), a=0.35)
            pc.label(ctx, 540, 330, ["MRSAM"], u, red=("MRSAM",), size=108, seed=13)
            pc.label(ctx, 540, 470, ["76", "MM", "TOP"], t - b["g"], red=("76",), size=80, bg="#FFF2D0", seed=14)
            pc.tear_in(ctx, u, col="#1A1E3A", seed=34)
        pc.grain(ctx)


class Asw(Cued):
    """Ops room: the sonar display picks up a submarine, the operator points, the captain leans in, a torpedo line runs
    out; cut to the stern flight deck at dusk: a naval helicopter comes down, the sailor marshals it in."""
    accent = SKY

    def beats(self, d):
        return {"t": self.cue("TORPEDO", d * 0.22), "h": self.cue("PEECHHE", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "beep"), (b["t"], "zap"), (b["h"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["h"]:
            u = clamp(tq / max(b["h"], 0.1))
            ctx.save()
            pc.cam(ctx, 540, 900, lerp(1.0, 1.15, u), k=0.0)
            ops_room(ctx, tq)

            def sonar():
                rrect(ctx, 160, 560, 760, 560, 18)
                rgba(ctx, hexc("#04140A"))
                ctx.fill()
                for k in range(1, 5):
                    ctx.new_sub_path()
                    ctx.arc(540, 1100, 120 * k, math.pi * 1.1, math.pi * 1.9)
                    stroke(ctx, hexc("#3AE07A"), 2, 0.4)
                submarine(ctx, lerp(380, 520, u), 820, 0.6, a=0.9)
                if tq > b["t"]:
                    q = clamp((tq - b["t"]) / 0.9)
                    line(ctx, [(540, 1080), (lerp(540, lerp(380, 520, u) + 60, q), lerp(1080, 840, q))], hexc("#FFB040"), 6)
            pc.cutout(ctx, sonar, edge=8)
            console(ctx, 640, 1500, 760, tq)
            man(ctx, 300, 2100, 1.0, tq, "nil_ops", pose="point" if tq > b["t"] * 0.5 else "stand", mood="firm", flip=False, seed=7,
                front=lambda: headset(ctx))
            man(ctx, 880, 2040, 0.92, tq, "nil_capt", pose="behind" if tq < b["t"] else ("attention" if tq < b["t"] + 0.8 else "stand"),
                mood="firm", flip=True, seed=8)
            console(ctx, 300, 1560, 560, tq)
            ctx.restore()
            pc.label(ctx, 540, 330, ["ROCKET", "+", "TORPEDO"], t - 0.05, red=("TORPEDO",), size=84, seed=15)
        else:
            u = tq - b["h"]
            land = _ease(u / 2.4)
            ctx.save()
            pc.cam(ctx, 540, 1300, lerp(1.0, 1.12, clamp(u / 3)), k=0.0)
            helideck(ctx, tq)
            hy = lerp(700, 1580, land)
            soft(ctx, 500, 1660, 260 * (0.4 + 0.6 * land), 50, (0, 0, 0), 0.35 * land)
            pc.cutout(ctx, lambda: navy_heli(ctx, 520, hy, 0.82, tq, tilt=0.06 * (1 - land)), edge=6)
            if land > 0.6:
                pc.bits(ctx, tq, n=16, seed=21, cols=("#E8ECEE", "#B8C2CC"), fall=-60, drift=140, y0=1500, y1=1800, a=0.6)
            man(ctx, 880, 2080, 0.8, tq, "nil_sailor", pose="cheer" if land < 0.7 else ("point" if land < 0.97 else "salute"),
                mood="firm", flip=True, seed=9, front=lambda: sailor_cap(ctx))
            ctx.restore()
            pc.label(ctx, 540, 330, ["MH-60R", "HELI", "DECK"], u, red=("MH-60R",), size=84, seed=16)
            pc.tear_in(ctx, u, col="#1A2030", seed=35)
        pc.grain(ctx)


class Twist(Cued):
    """Naval Dockyard Mumbai, 15 Jan 2025: Nilgiri moored and dressed with flags, the ensign goes up the staff, the
    captain and the guard salute; on AKELA it cuts to the sea: seven frigates slide in one after another."""
    accent = SAFFRON

    def beats(self, d):
        return {"a": self.cue("AKELA", d * 0.55), "s": self.cue("SAAT", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["a"], "thud"), (b["s"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["a"]:
            u = clamp(tq / max(b["a"], 0.1))
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.1, u), k=0.0)
            dockyard(ctx, tq)
            pc.cutout(ctx, lambda: frigate(ctx, 500, 1290, 0.85, tq, flags=1.0, lights=0.3), edge=6)
            dockyard_front(ctx, tq)
            line(ctx, [(830, 2000), (830, 940)], hexc("#2A2A2A"), 8)
            fy = lerp(1500, 950, _ease(u / 0.8))
            naval_ensign(ctx, 834, fy, 150, tq)
            man(ctx, 200, 2080, 0.92, tq, "nil_capt", pose="salute" if u > 0.25 else "attention", mood="firm", flip=False, seed=10)
            man(ctx, 470, 2100, 0.86, tq, "nil_ops", pose="salute" if u > 0.3 else "attention", mood="firm", flip=False, seed=15)
            man(ctx, 700, 2100, 0.86, tq, "nil_sailor", pose="salute" if u > 0.35 else "attention", mood="firm", flip=True, seed=11,
                front=lambda: sailor_cap(ctx))
            ctx.restore()
            pc.bits(ctx, tq, n=22, seed=17, cols=("#FF9933", "#FFFFFF", "#138808"), fall=120, y0=500, y1=1400, a=0.8)
            pc.label(ctx, 540, 330, ["15", "JAN", "2025"], t - 0.05, red=("2025",), size=100, seed=17)
            pc.label(ctx, 540, 470, ["NAUSENA", "MEIN", "SHAAMIL"], t - 0.6, red=("SHAAMIL",), size=70, bg="#FFF2D0", seed=18)
        else:
            u = tq - b["a"]
            ctx.save()
            pc.cam(ctx, 540, 1150, lerp(1.2, 1.0, _ease(u / 1.2)), k=0.0)
            dawn_sea(ctx, tq, horizon=1000)
            slots = [(170, 1150, 0.22), (410, 1150, 0.22), (650, 1150, 0.22), (890, 1150, 0.22),
                     (220, 1520, 0.3), (540, 1520, 0.3), (860, 1520, 0.3)]
            for i, (x0, yy, s_) in enumerate(slots):
                xx = x0 + 50 * u + 10 * math.sin(tq * 1.3 + i)
                enter = 0.15 * i
                pc.piece(ctx, lambda xx=xx, yy=yy, s_=s_: frigate(ctx, xx, yy, s_, tq, ensign=False), xx, yy, u, enter=enter,
                         side=-1 if i % 2 else 1, seed=40 + i, bbox=(xx - 480 * s_, yy - 560 * s_, 960 * s_, 600 * s_))
            for k, (dy, c) in enumerate(((1700, "#2E5890"), (1820, "#244A7E"))):
                wave_band(ctx, dy, c, tq, amp=12, speed=1.4 + 0.3 * k, seed=60 + k)
            ctx.restore()
            pc.label(ctx, 540, 330, ["AKELA", "NAHI"], u, red=("NAHI",), size=100, seed=19)
            pc.label(ctx, 540, 470, ["7", "JAHAAZ"], t - b["s"], red=("7",), size=92, bg="#FFF2D0", seed=20)
            pc.tear_in(ctx, u, col="#2A2018", seed=36)
        pc.grain(ctx)


class End(Cued):
    """Dawn: Nilgiri sails left to right behind the captain and the sailor who salute; the torn-paper poll card."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("AAPKE", d * 0.40), "c": self.cue("CHHUPNA", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["q"], "tick"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1400, lerp(1.08, 1.0, _ease(tq / 1.5)), k=0.0)
        dawn_sea(ctx, tq, horizon=1330)
        sx_ = lerp(380, 720, clamp(tq / max(d, 0.1)))
        pc.cutout(ctx, lambda: frigate(ctx, sx_, 1380, 0.62, tq), edge=5)
        bow_spray(ctx, sx_ + 290, 1374, tq, s=0.62)
        dawn_sea_front(ctx, tq, horizon=1330)
        man(ctx, 190, 2160, 0.95, tq, "nil_capt", pose="point" if tq > b["c"] else ("salute" if tq > 0.6 else "stand"), mood="firm",
            flip=False, seed=12)
        man(ctx, 900, 2160, 0.92, tq, "nil_sailor", pose="cheer" if tq > b["c"] + 0.5 else ("salute" if tq > 0.9 else "stand"),
            mood="smile", flip=True, seed=13, front=lambda: sailor_cap(ctx))
        ctx.restore()
        pc.bits(ctx, tq, n=14, seed=23, cols=("#FFE08A", "#FFFFFF"), fall=40, drift=50, y0=900, y1=1400, a=0.6)
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["DER", "SE", "DIKHE"], t - 0.05, red=("DIKHE",), size=96, seed=21)
            pc.label(ctx, 540, 470, ["BADHAT", "USI", "KI"], t - 0.5, red=("BADHAT",), size=76, bg="#FFF2D0", seed=22)
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("BADI TAAKAT", "KYA HAI?"),
                    suggestions=("CHHUPNA", "DOOR TAK MAAR"), y=640)
        pc.grain(ctx)
        if t > d - 0.25:
            v = clamp((t - (d - 0.25)) / 0.25)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook(), Khatra(), Stealth(), Yard(), Hathiyar(), Asw(), Twist(), End()]
SCENE_CLASSES = {"hook": Hook, "khatra": Khatra, "stealth": Stealth, "yard": Yard, "hathiyar": Hathiyar, "asw": Asw,
                 "twist": Twist, "end": End}

UPLOAD = {
    "titles": [
        "INS Nilgiri Stealth Frigate: Deewarein Tirchhi Kyon? #shorts",
        "Project 17A Nilgiri: Radar Se Kaise Bachta Hai? #shorts",
        "INS Nilgiri Ke Hathiyar: BrahMos, MRSAM, 76mm #shorts",
    ],
    "thumb_text": "CHHUPA SHIKAARI",
    "queries": ["ins nilgiri", "nilgiri stealth frigate", "project 17a frigate"],
    "description": (
        "INS Nilgiri stealth frigate: Project 17A ka pehla jahaaz, jiski tirchhi deewarein radar signature kam rakhti hain.\n\n"
        "Indian Navy ke Warship Design Bureau ka design, Mazagon Dock Mumbai mein nirmaan, 28 Sep 2019 ko launch, 15 Jan 2025 "
        "ko commission. Hathiyar: BrahMos, MRSAM, 76 mm gun, ASW rocket aur torpedo; MH-60R jaise helicopter utar sakte hain. "
        "75% indigenisation. Is class ke saat frigate bane hain (MDL + GRSE).\n\n"
        "Sources: PIB / Ministry of Defence - 20 Dec 2024 (Nilgiri delivery), 1 Jan 2025 (commissioning note), 15 Jan 2025 "
        "(commissioning), 29 Nov 2025 (P17A weapon suite), 28 Sep 2019 (launch).\n\n"
        "Aapke hisaab se badi taakat kya hai: chhupna, ya door tak maar? Comment mein likhiye."
    ),
    "tags": ["ins nilgiri", "project 17a", "nilgiri class frigate", "stealth frigate", "indian navy", "brahmos",
             "mazagon dock", "reality shift"],
    "hashtags": ["#Shorts", "#INSNilgiri", "#IndianNavy"],
    "pinned_comment": "Samandar mein badi taakat kya hai: chhupna, ya door tak maar? Aapka jawab?",
}


def thumbnail(ctx):
    tq = 0.4
    ctx.save()
    pc.cam(ctx, 600, 1060, 1.35, k=1.0, ay=1060)
    dusk_sea(ctx, tq)
    pc.cutout(ctx, lambda: frigate(ctx, 560, 1210, 1.0, tq, lights=0.6), edge=6)
    bow_spray(ctx, 1000, 1200, tq)
    dusk_sea_front(ctx, tq)
    for k in range(3):
        ctx.new_sub_path()
        ctx.arc(-200, 950, 400 + 200 * k, -0.25, 0.25)
        stroke(ctx, hexc("#FF6A5A"), 14 - 3 * k, 0.8)
    bounce_arrows(ctx, [((-60, 900), (470, 1060), (300, 520)), ((-60, 820), (600, 820), (470, 300))], 0.3, "#FF6A5A", w=12)
    ctx.restore()
    pc.cutout(ctx, lambda: scope(ctx, 280, 1480, 200, 1.0, blip=0.2, bx=0.4, by=-0.25, glowy=0.2, rings=3), edge=7)
    man(ctx, 820, 2420, 1.1, 0.4, "nil_capt", pose="salute", mood="firm", flip=True, seed=30)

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
    big("CHHUPA", 230, 170, (1, 1, 1), 16)
    big("SHIKAARI", 410, 170, hexc("#FF5A50"), 20)
    text(ctx, "NILGIRI", 540, 1820, 90, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.ins_nilgiri_p17a")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
