"""Reality Shift Short - "Pralay: Jis Missile Ka Raasta Padha Na Ja Sake" (~57 s, 8 scenes). PAPER CUT-OUT.

Slot: Thu 24 Dec 2026 (Reality Shift Defence Tech). Rebuilt 23 Dec 2026 to the rudram_2_missile standard: real set
pieces (8x8 TEL with an erecting canister, the island launch pad, an enemy air-defence post, a range map, the
range-control room, a warhead bay, a target range), seven distinct people, motion inside every scene, no subtitles.

  1. hook    - Island pad at dusk: the TEL raises its canister, Pralay leaves it on RAASTA; a crewman points
  2. khatra  - Enemy air-defence post at night: a high dotted ballistic arc, the predicted impact X, an operator at
               the scope, then the interceptor goes up toward the X
  3. island  - 22 Dec 2021 calendar slip on the island coast; wide: the TEL fires, next day a second launch
  4. motor   - Close on Pralay in flight through paper clouds (solid motor); then a torn-paper card: high ballistic
               arc vs the low, flat quasi-ballistic path reaching the target
  5. turn    - Range map: 150 / 500 km rings (media figures), the path bends mid-flight, the interceptor reaches the
               old predicted point and finds nothing
  6. test    - Range-control room, July 2025 user trials: max- and min-range traces, a tracking ship in the window,
               every lamp green, the scientists cheer
  7. twist   - Warhead bay: three different nose sections slide in; then the missile dives on a target range: blast
  8. end     - Tricolour dawn, the general salutes by the raised TEL; torn-paper poll card

Facts (see SOURCES): PIB / MoD 22 Dec 2021 - first flight test of the indigenous surface-to-surface missile Pralay
from Dr APJ Abdul Kalam Island off Odisha; solid-propellant rocket motor; followed the desired quasi-ballistic
trajectory and reached the designated target with high accuracy; a second consecutive test on 23 Dec 2021.
PIB / MoD 28-29 Jul 2025 - two consecutive flight tests as User Evaluation Trials validating the maximum and minimum
range; tracked by ITR Chandipur range instruments and ship-based equipment; able to carry different types of warheads
for various targets. The 150-500 km range and the mid-flight path change are media reports, said as "bataayi jaati hai".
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
from shorts.rudram_2_missile import clouds, launcher, radar, scope, ship

TOPIC = "PRALAY DRDO QUASI BALLISTIC MISSILE MID AIR MANEUVER"
OUTPUTS = {"edge": "pralay_missile_short.mp4", "files": "pralay_missile_short.mp4"}
LEGO = {"header": "paper_stamp", "caption": "paper_none", "transition": "paper_rip", "palette": "glacier", "ending": "paperpoll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 118
MUSIC_STYLE = "tension"
MUSIC_VOLUME = 0.12          # the user adds their own music on the phone: keep the bed modest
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

SOURCES = [
    "PIB / Ministry of Defence press release, 22 Dec 2021: DRDO successfully conducted the maiden flight test of the "
    "indigenously developed surface-to-surface missile 'Pralay' from Dr APJ Abdul Kalam Island off the coast of Odisha; "
    "powered by a solid propellant rocket motor; the missile followed the desired quasi-ballistic trajectory and reached "
    "the designated target with a high degree of accuracy, validating control, guidance and mission algorithms.",
    "PIB / Ministry of Defence press release, 23 Dec 2021: second consecutive successful flight test of Pralay from the "
    "same island.",
    "PIB / Ministry of Defence press release, 29 Jul 2025: two consecutive flight tests of Pralay from Dr APJ Abdul Kalam "
    "Island on 28 and 29 July 2025 as part of User Evaluation Trials, validating the maximum and minimum range "
    "capability; the missiles followed the intended trajectory and hit the target points with pinpoint accuracy, as "
    "tracked by ITR Chandipur range instruments and ship-based instrumentation near the impact point; Pralay is an "
    "indigenous solid-propellant quasi-ballistic missile able to carry different types of warheads for various targets.",
    "Media reports (e.g. Hindustan Times, Outlook, Dec 2021) give a range of about 150-500 km and say the missile can "
    "change its path in flight to evade interceptors; not in the official releases, so the narration says "
    "'bataayi jaati hai'.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Island pad at dusk: the TEL raises its canister and Pralay leaves it",
       [("दुश्मन का इंटरसेप्टर तैयार खड़ा है।", "DUSHMAN KA INTERCEPTOR TAIYAAR KHADA HAI."),
        ("उसे लगता है, मिसाइल का रास्ता उसे पता है।", "USE LAGTA HAI, MISSILE KA RAASTA USE PATA HAI."),
        ("पर अगर रास्ता ही बदल जाए तो?", "PAR AGAR RAASTA HI BADAL JAAYE TO?")], "hook", RED),
    _s("khatra", "Enemy air-defence post: a high predictable arc, the impact X, interceptor launches",
       [("आम बैलिस्टिक मिसाइल ऊंचा और तय रास्ता लेती है।", "AAM BALLISTIC MISSILE OONCHA AUR TAY RAASTA LETI HAI."),
        ("रडार हिसाब लगा लेता है कि वह कहां गिरेगी,", "RADAR HISAAB LAGA LETA HAI KI WAH KAHAN GIREGI,"),
        ("और इंटरसेप्टर वहीं भेज देता है।", "AUR INTERCEPTOR WAHIN BHEJ DETA HAI.")], "build", RED),
    _s("island", "22 Dec 2021 calendar slip on the island coast; the TEL fires, then a second launch",
       [("बाईस दिसंबर, दो हजार इक्कीस।", "BAAIS DECEMBER, DO HAZAAR IKKEES."),
        ("ओडिशा के कलाम द्वीप से,", "ODISHA KE KALAM DWEEP SE,"),
        ("डीआरडीओ ने देसी प्रलय की पहली उड़ान परखी।", "DRDO NE DESI PRALAY KI PEHLI UDAAN PARKHI."),
        ("अगले ही दिन, दूसरी।", "AGLE HI DIN, DOOSRI.")], "tell", SKY),
    _s("motor", "Pralay in flight through clouds; card: high ballistic arc vs low flat quasi-ballistic path",
       [("ठोस ईंधन वाली मोटर,", "THOS INDHAN WAALI MOTOR,"),
        ("और रास्ता क्वासी बैलिस्टिक, यानी कम ऊंचा।", "AUR RAASTA QUASI BALLISTIC, YAANI KAM OONCHA."),
        ("मिसाइल तय रास्ते पर चली और सटीक निशाने पर पहुंची।", "MISSILE TAY RAASTE PAR CHALI AUR SATEEK NISHAANE PAR PAHUNCHI.")],
       "punch", GOLD),
    _s("turn", "Range map: 150/500 km rings, the path bends, the interceptor reaches an empty point",
       [("इसकी मार डेढ़ सौ से पांच सौ किलोमीटर,", "ISKI MAAR DEDH SAU SE PAANCH SAU KILOMETER,"),
        ("और उड़ान के बीच रास्ता बदलने की क्षमता बताई जाती है।", "AUR UDAAN KE BEECH RAASTA BADALNE KI KSHAMTA BATAAYI JAATI HAI."),
        ("तब इंटरसेप्टर का पुराना हिसाब बेकार।", "TAB INTERCEPTOR KA PURAANA HISAAB BEKAAR.")], "punch", GOLD),
    _s("test", "Range-control room, July 2025: max- and min-range traces, tracking ship, all green",
       [("जुलाई दो हजार पच्चीस, यूज़र ट्रायल में लगातार दो उड़ानें।", "JULY DO HAZAAR PACHCHEES, USER TRIAL MEIN LAGAATAAR DO UDAANEIN."),
        ("एक सबसे ज्यादा दूरी पर, एक सबसे कम पर।", "EK SABSE ZYADA DOORI PAR, EK SABSE KAM PAR."),
        ("दोनों बार निशाना सटीक।", "DONON BAAR NISHAANA SATEEK.")], "tell", GREEN),
    _s("twist", "Warhead bay: three nose sections; then the missile dives on the target range",
       [("और प्रलय अलग-अलग तरह के वारहेड ले जा सकती है।", "AUR PRALAY ALAG-ALAG TARAH KE WARHEAD LE JA SAKTI HAI."),
        ("यानी असली ताकत सिर्फ मार नहीं,", "YAANI ASLI TAAKAT SIRF MAAR NAHI,"),
        ("दुश्मन का अंदाजा गलत करना है।", "DUSHMAN KA ANDAAZA GALAT KARNA HAI.")], "low", SAFFRON),
    _s("end", "Tricolour dawn, the general salutes by the raised TEL; poll card",
       [("जिसका रास्ता पढ़ा न जा सके, उसे रोकना सबसे मुश्किल।", "JISKA RAASTA PADHA NA JA SAKE, USE ROKNA SABSE MUSHKIL."),
        ("आप किस पर ज्यादा भरोसा करेंगे—", "AAP KIS PAR ZYADA BHAROSA KARENGE—"),
        ("प्रलय या ब्रह्मोस?", "PRALAY YA BRAHMOS?")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "INTERCEPTOR": RED, "RAASTA": GOLD, "PRALAY": GOLD, "RADAR": RED, "DRDO": SKY, "QUASI": GOLD,
    "SATEEK": GREEN, "WARHEAD": SAFFRON, "ANDAAZA": RED, "BRAHMOS": SKY,
}

# ============================================================ cast + framing
FG = 1660
fg.WHO.setdefault("pralay_crew", {"skin": fg.DEEP, "cloth": fg.CAMO, "hat": "helmet",
                                  "hatc": (hexc("#A8A070"), hexc("#6E6A44"), hexc("#34331E")), "tache": "#17131C",
                                  "hair": "#17131C", "age": 0.15, "iris": "#3A2414", "camo": True, "medals": 0})
fg.WHO.setdefault("pralay_op", {"skin": fg.FAIR, "cloth": (hexc("#7E8478"), hexc("#50564A"), hexc("#20241C")), "hat": "hair",
                                "hair": "#241E1C", "tache": "#241E1C", "age": 0.35, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("pralay_sci", {"skin": fg.TAN, "cloth": fg.COAT, "hat": "hair", "hair": "#B8B2A8", "tache": "#B8B2A8",
                                 "age": 0.7, "iris": "#3A2212", "glasses": True, "medals": 0})
fg.WHO.setdefault("pralay_eng", {"skin": fg.DEEP, "cloth": fg.COAT, "hat": "bun", "hair": "#1A1418", "age": 0.1,
                                 "iris": "#3A2212", "woman": True, "glasses": False, "medals": 0})
fg.WHO.setdefault("pralay_off", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "peaked", "hatc": fg.OLIVE, "band": "#B3202A",
                                 "tache": "#17131C", "hair": "#17131C", "age": 0.4, "rank": True, "iris": "#3A2414", "medals": 2})
fg.WHO.setdefault("pralay_gen", {"skin": fg.FAIR, "cloth": fg.CAMO, "hat": "beret",
                                 "hatc": (hexc("#8A2A2A"), hexc("#5A1418"), hexc("#2A080A")), "tache": "#8A857E",
                                 "hair": "#8A857E", "age": 0.65, "rank": True, "iris": "#3A2414", "medals": 3, "camo": True})
fg.WHO.setdefault("pralay_tech", {"skin": fg.TAN, "cloth": (hexc("#5A7AA8"), hexc("#3A5480"), hexc("#18243A")), "hat": "hair",
                                  "hair": "#17131C", "tache": "#17131C", "beard": "#1E181C", "age": 0.3, "iris": "#3A2414",
                                  "medals": 0})


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


def who(ctx, x, feet, s, tq, role, pose, mood="firm", flip=False, seed=0, enter=None, side=-1):
    piece(ctx, lambda: person(ctx, x, feet, s, tq, role, pose=pose, mood=mood, flip=flip, walk=False), x, tq, s=s, feet=feet, seed=seed,
          enter=enter, side=side)


# ============================================================ hardware (paper)
def pralay(ctx, x, y, s, ang=0.0, burn=0.0, t=0.0, name=True):
    """Pralay: a long white body with olive and black bands, ogive nose, four small tail fins; nose to +x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burn > 0:
        for k, (c, a) in enumerate(((hexc("#FF5A1E"), 0.75), (hexc("#FFC060"), 0.9), ((1, 1, 0.94), 1.0))):
            f = burn * (1 + 0.22 * math.sin(t * 37 + k * 2)) * (1 - 0.27 * k)
            ctx.move_to(-300, -22 + 5 * k)
            ctx.curve_to(-340 - 120 * f, -30 * f, -380 - 220 * f, -10, -310 - 330 * f, 0)
            ctx.curve_to(-380 - 220 * f, 10, -340 - 120 * f, 30 * f, -300, 22 - 5 * k)
            ctx.close_path()
            rgba(ctx, c, a)
            ctx.fill()
    for d in (-1, 1):                                                 # tail fins (top/bottom pair)
        form(ctx, [(-300, d * 26), (-232, d * 26), (-262, d * 74), (-300, d * 74)], hexc("#5E6A44"), hexc("#262C1A"),
             (-300, 0), (-232, 0), w=1.1)
    form(ctx, [(-300, -26), (210, -26), (262, -18), (306, -6), (322, 0), (306, 6), (262, 18), (210, 26), (-300, 26)],
         hexc("#F4F4EE"), hexc("#8E949A"), (0, -26), (0, 26), k=0.05, w=1.4, blobs=[(-40, -14, 220, 5, (1, 1, 1), 0.8)])
    form(ctx, [(210, -26), (262, -18), (306, -6), (322, 0), (306, 6), (262, 18), (210, 26)], hexc("#6E7A4E"), hexc("#2E361E"),
         (210, -26), (322, 26), w=1.0)
    for bx, bw, c in ((150, 18, "#1E1E1E"), (-120, 34, "#6E7A4E"), (-250, 16, "#1E1E1E")):
        ctx.rectangle(bx, -26, bw, 52)
        rgba(ctx, hexc(c))
        ctx.fill()
    form(ctx, [(-300, -8), (-236, -8), (-262, 10), (-300, 10)], hexc("#7A865A"), hexc("#323A22"), (-300, 0), (-236, 0), w=0.8)
    if name:
        text(ctx, "PRALAY", 20, 3, 26, hexc("#3A3A44"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def interceptor(ctx, x, y, s, ang=0.0, burn=1.0, t=0.0):
    """Generic enemy interceptor: slim grey body, red nose, big tail fins."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burn > 0:
        ctx.move_to(-140, -10)
        ctx.line_to(-140 - 160 * burn * (1 + 0.2 * math.sin(t * 40)), 0)
        ctx.line_to(-140, 10)
        ctx.close_path()
        rgba(ctx, hexc("#FFB04A"), 0.9)
        ctx.fill()
    for d in (-1, 1):
        form(ctx, [(-140, d * 12), (-100, d * 12), (-124, d * 46), (-140, d * 46)], hexc("#8A8E96"), hexc("#3A3E46"),
             (-140, 0), (-100, 0), w=1.0)
    form(ctx, [(-140, -12), (100, -12), (150, 0), (100, 12), (-140, 12)], hexc("#B8BCC4"), hexc("#555A64"), (0, -12), (0, 12), w=1.2)
    form(ctx, [(100, -12), (150, 0), (100, 12)], hexc("#D8281E"), hexc("#7A1410"), (100, -12), (150, 12), w=0.8)
    ctx.restore()


CAN_L = 760          # canister length (truck units)
PIVOT = (-400, -170)  # canister hinge on the truck bed, relative to the rear wheels' ground point


def can_angle(erect):
    return -1.3 * _ease(erect)


def tel_mouth(x, y, s, erect):
    """World position of the canister mouth (where the missile leaves)."""
    a = can_angle(erect)
    return x + s * (PIVOT[0] + CAN_L * math.cos(a)), y + s * (PIVOT[1] + CAN_L * math.sin(a))


def tel(ctx, x, y, s, t, erect=0.0, loaded=True, flash=0.0):
    """8x8 transporter-erector-launcher: cab to the right, four axles, a ribbed canister hinged at the rear that
    raises to ~75 degrees; `loaded` shows the missile nose cap at the mouth."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    soft(ctx, 0, 6, 520, 30, (0, 0, 0), 0.35)
    form(ctx, [(-470, -64), (300, -64), (300, -150), (-470, -150)], hexc("#5E6A44"), hexc("#262C1A"), (0, -150), (0, -64), w=1.4)
    form(ctx, [(300, -64), (470, -64), (470, -170), (440, -270), (310, -270), (300, -150)], hexc("#6E7A50"), hexc("#2C3420"),
         (300, -270), (470, -64), w=1.4)
    form(ctx, [(330, -250), (430, -250), (452, -180), (330, -180)], hexc("#9CC4D8"), hexc("#4A6A7A"), (330, -250), (452, -180), w=0.8)
    line(ctx, [(-470, -100), (300, -100)], hexc("#262C1A"), 3, 0.6)
    for k in range(6):                                                # stowage boxes
        rrect(ctx, -440 + 120 * k, -140, 96, 40, 6)
        rgba(ctx, hexc("#4E5A38"))
        ctx.fill()
    a = can_angle(erect)
    ram = (-60, -150)                                                 # hydraulic ram from bed to canister
    rx, ry = PIVOT[0] + 330 * math.cos(a), PIVOT[1] + 330 * math.sin(a)
    line(ctx, [ram, (rx, ry)], hexc("#2A2E26"), 22)
    line(ctx, [ram, (lerp(ram[0], rx, 0.55), lerp(ram[1], ry, 0.55))], hexc("#B8BCC0"), 10)
    ctx.save()
    ctx.translate(*PIVOT)
    ctx.rotate(a)
    form(ctx, [(0, -50), (CAN_L, -50), (CAN_L, 50), (0, 50)], hexc("#76845A"), hexc("#323C22"), (0, -50), (0, 50), k=0.02, w=1.4)
    for k in range(1, 7):
        line(ctx, [(CAN_L * k / 7, -50), (CAN_L * k / 7, 50)], hexc("#3E4A2C"), 5, 0.8)
    line(ctx, [(10, -30), (CAN_L - 10, -30)], hexc("#A8B48A"), 3, 0.6)
    text(ctx, "PRALAY", CAN_L * 0.45, 12, 40, hexc("#E8E4D0"), font=CAPTION_FONT, bold=False)
    if loaded:
        ctx.arc(CAN_L, 0, 46, -math.pi / 2, math.pi / 2)
        rgba(ctx, hexc("#E8E8E0"))
        ctx.fill()
        ctx.arc(CAN_L, 0, 22, -math.pi / 2, math.pi / 2)
        rgba(ctx, hexc("#6E7A4E"))
        ctx.fill()
    else:
        ctx.rectangle(CAN_L - 8, -46, 16, 92)
        rgba(ctx, hexc("#141410"))
        ctx.fill()
    ctx.restore()
    circle(ctx, *PIVOT, 22, hexc("#2A2E26"))
    for wx in (-380, -250, 170, 300):
        circle(ctx, wx, -40, 58, hexc("#16180F"))
        circle(ctx, wx, -40, 26, hexc("#5A6050"))
        circle(ctx, wx, -40, 8, hexc("#2A2E26"))
    if erect > 0.9:                                                   # stabiliser jacks down
        for jx in (-460, 120):
            line(ctx, [(jx, -64), (jx, 14)], hexc("#2A2E26"), 14)
            ctx.rectangle(jx - 30, 8, 60, 12)
            rgba(ctx, hexc("#2A2E26"))
            ctx.fill()
    ctx.restore()
    if flash > 0:
        mx, my = tel_mouth(x, y, s, erect)
        glow(ctx, mx, my, 260 * s * flash, hexc("#FFD27A"), 0.7 * flash)


def calendar(ctx, x, y, top, mid, low):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.035)
    ctx.rectangle(-270, -160, 540, 320)
    ctx.set_source_rgb(*hexc("#FFF8EA"))
    ctx.fill()
    ctx.rectangle(-270, -160, 540, 86)
    ctx.set_source_rgb(*hexc("#2E6A3A"))
    ctx.fill()
    for k in range(5):
        circle(ctx, -200 + 100 * k, -160, 12, hexc("#3A3A3A"))
    text(ctx, top, 0, -116, 54, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, mid, 0, -6, 84, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    text(ctx, low, 0, 86, 46, hexc("#5A4A3A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def palm(ctx, x, y, h, t, seed=0):
    sway = 0.04 * math.sin(t * 1.3 + seed)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sway)
    ctx.move_to(-10, 0)
    ctx.curve_to(-6, -h * 0.5, 20, -h * 0.8, 24, -h)
    ctx.line_to(36, -h)
    ctx.curve_to(30, -h * 0.8, 10, -h * 0.5, 12, 0)
    ctx.close_path()
    rgba(ctx, hexc("#4A3424"))
    ctx.fill()
    for k in range(6):
        a = -math.pi + k * math.pi / 5 + 0.1 * math.sin(t + k)
        ctx.move_to(30, -h)
        ctx.curve_to(30 + 70 * math.cos(a - 0.3), -h + 70 * math.sin(a - 0.3) - 30, 30 + 150 * math.cos(a), -h + 120 * math.sin(a) + 30,
                     30 + 160 * math.cos(a), -h + 110 * math.sin(a) + 60)
        ctx.curve_to(30 + 120 * math.cos(a), -h + 90 * math.sin(a) + 20, 30 + 60 * math.cos(a + 0.2), -h + 40 * math.sin(a + 0.2),
                     30, -h)
        rgba(ctx, hexc("#2E5A34" if k % 2 else "#3E7A44"))
        ctx.fill()
    ctx.restore()


def gantry(ctx, x, y, h):
    """Range tracking tower on the island (lattice in paper strips)."""
    for dx in (-50, 50):
        line(ctx, [(x + dx, y), (x + dx * 0.5, y - h)], hexc("#B8452E"), 12)
    for k in range(8):
        yy = y - h * k / 8
        w = lerp(50, 25, k / 8)
        line(ctx, [(x - w, yy), (x + w, yy - h / 8)], hexc("#D8D0C0"), 5)
        line(ctx, [(x + w, yy), (x - w, yy - h / 8)], hexc("#D8D0C0"), 5)
    form(ctx, [(x - 60, y - h - 60), (x + 60, y - h - 60), (x + 60, y - h), (x - 60, y - h)], hexc("#E8E0D0"), hexc("#7A7060"),
         (x, y - h - 60), (x, y - h), w=1.0)


# ============================================================ paper worlds
def island(ctx, tq, dusk=1.0):
    """Dr APJ Abdul Kalam Island: sea all round, a sand spit with palms, the concrete pad and a tracking tower."""
    cols = ("#3A2A5A", "#8A4A6A", "#E8885A", "#F8C878") if dusk else ("#F6D6A8", "#F0B888", "#9AB8D0", "#7AA0C8")
    pc.paper_sky(ctx, tuple(hexc(c) for c in cols), seed=81, top=120, span=980)
    pc.disc(ctx, 820 if dusk else 220, 1000, 80, "#FFE6A0" if dusk else "#FFF2C8")
    for k, (y, c) in enumerate(((1080, "#2A4A7A"), (1170, "#2E5486"), (1290, "#264676"))):
        pc.torn_layer(ctx, y + 5 * math.sin(tq * 2.2 + k), hexc(c), seed=82 + k + int(tq * 4) % 3, amp=7, wave=0.02, jag=3, shadow=0.2)
    pc.torn_layer(ctx, 1500, hexc("#D8BC84"), seed=86, amp=14, wave=0.01, jag=4, shadow=0.35)
    for px, ph, sd in ((70, 360, 1), (980, 420, 2), (900, 300, 3)):
        palm(ctx, px, 1540, ph, tq, sd)
    gantry(ctx, 150, 1560, 420)
    pc.torn_layer(ctx, 1700, hexc("#8A8478"), seed=87, amp=6, jag=3, shadow=0.4)
    pc.torn_layer(ctx, 1830, hexc("#6A645A"), seed=88, amp=4, jag=2, shadow=0.3)


def post(ctx, tq, alert=0.0):
    """Enemy air-defence post at night: dark ridges, stars, sandbags."""
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), alert) for a, b in
                            zip(("#0A0E22", "#141A34", "#1E2446", "#2A2E50"), ("#2A0E12", "#4A161A", "#6A2222", "#3A1418"))),
                 seed=91, top=120, span=1000)
    r = random.Random(9)
    for _ in range(40):
        circle(ctx, r.uniform(0, W), r.uniform(150, 900), r.uniform(2, 5), (1, 1, 0.9), 0.4 + 0.4 * math.sin(tq * 3 + _))
    pc.torn_layer(ctx, 1180, hexc("#1E2230"), seed=92, amp=40, wave=0.005, jag=6, shadow=0.35)
    pc.torn_layer(ctx, 1420, hexc("#2A2C34"), seed=93, amp=24, jag=5, shadow=0.35)
    pc.torn_layer(ctx, 1700, hexc("#3A3628"), seed=94, amp=14, jag=4, shadow=0.4)
    for k in range(9):
        rrect(ctx, 30 + 120 * k, 1730 + 8 * (k % 2), 110, 46, 20)
        rgba(ctx, hexc("#7A6A48"))
        ctx.fill()


def high_sky(ctx, tq, speed=900, seed=31):
    pc.paper_sky(ctx, tuple(hexc(c) for c in ("#0E2048", "#1E3C78", "#3E6AA8", "#7AA8D8")), seed=101, top=120, span=1000)
    clouds(ctx, tq, speed=speed, y0=500, y1=1700, n=9, seed=seed, a=0.85)


def board(ctx):
    """A cork board with a pinned paper range map."""
    ctx.set_source_rgb(*hexc("#7A5A3A"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(4)
    for _ in range(260):
        circle(ctx, r.uniform(-200, W + 200), r.uniform(-200, H + 200), r.uniform(2, 6), hexc("#5A3E26"), 0.5)


def range_map(ctx, x, y, w, h):
    """The paper map: sea, a coastline, the island launch point at the lower left."""
    ctx.rectangle(x, y, w, h)
    rgba(ctx, hexc("#9CC4E0"))
    ctx.fill()
    ctx.move_to(x + w, y)
    ctx.curve_to(x + w * 0.7, y + h * 0.2, x + w * 0.5, y + h * 0.35, x + w * 0.35, y + h * 0.55)
    ctx.curve_to(x + w * 0.2, y + h * 0.72, x + w * 0.12, y + h * 0.85, x, y + h * 0.95)
    ctx.line_to(x, y)
    ctx.close_path()
    rgba(ctx, hexc("#D8C898"))
    ctx.fill()
    for k in range(6):
        line(ctx, [(x, y + h * k / 6), (x + w, y + h * k / 6)], hexc("#7A98B0"), 1.5, 0.5)
        line(ctx, [(x + w * k / 6, y), (x + w * k / 6, y + h)], hexc("#7A98B0"), 1.5, 0.5)
    line(ctx, [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], hexc("#3A2A1A"), 6)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: the loaded TEL on the island pad at dusk, canister rising; on RAASTA Pralay leaves the mouth."""
    accent = RED

    def beats(self, d):
        return {"r": self.cue("RAASTA", d * 0.30), "b": self.cue("BADAL", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "thud"), (b["r"], "whoosh"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        er = 0.3 + 0.7 * clamp(tq / max(b["b"] - 0.2, 0.3))
        fly = tq - b["b"]
        sx, sy = pc.shake(tq, b["b"], amp=22, decay=4)
        ctx.save()
        ctx.translate(sx, sy)
        if fly < 0.9:                                                 # on the pad: canister rises, then ignition
            pc.cam(ctx, 560, 1400, lerp(1.0, 1.08, clamp(tq / max(b["b"], 0.3))), k=0.4)
            island(ctx, tq, dusk=1.0)
            a = can_angle(er)
            mx, my = tel_mouth(620, 1740, 0.8, er)
            if fly <= 0:                                              # the missile already pushed half out of the mouth
                out = 0.8 * 150
                pc.cutout(ctx, lambda: pralay(ctx, mx + out * math.cos(a), my + out * math.sin(a), 0.8, ang=a, burn=0.0, t=tq),
                          edge=5)
            piece(ctx, lambda: tel(ctx, 620, 1740, 0.8, tq, erect=er, loaded=False, flash=clamp(1 - fly / 0.5) if fly > 0 else 0),
                  620, tq, s=0.8, w=520, h=1000, feet=1740, seed=1)
            if fly > 0:
                dist = 150 + 700 * fly ** 1.4
                px, py = mx + dist * math.cos(a), my + dist * math.sin(a)
                aw.smoke(ctx, tq, mx, my, (px - mx) * 0.9, (py - my) * 0.9 + 80, n=16, r=48, col="#ECE6DA", a=0.8, fire=False)
                soft(ctx, mx, my + 40, 320, 120, hexc("#F0E8DA"), 0.8 * clamp(fly / 0.3))
                pc.cutout(ctx, lambda: pralay(ctx, px, py, 0.8, ang=a, burn=1.0, t=tq), edge=6)
            if fly > 0:
                pc.bits(ctx, tq, n=22, seed=12, cols=("#D8BC84", "#8A8478", "#FFB04A"), fall=-160, drift=80, size=(6, 14), y0=1300,
                        y1=1800, a=max(0.0, 1 - fly / 1.5))
            who(ctx, 230, 2080, 0.95, tq, "pralay_crew", "cheer" if fly > 0.5 else ("point" if fly > 0 else "stand"), mood="awe" if fly > 0 else "firm",
                flip=False, seed=2)
        else:                                                         # follow it up: dusk sky, clouds fall past
            u = fly - 0.9
            pc.cam(ctx, 540, 1100, lerp(1.15, 1.0, _ease(u / 1.2)), k=0.0)
            pc.paper_sky(ctx, tuple(hexc(c) for c in ("#2A1E4A", "#5A3A6A", "#B8606A", "#F09A6A")), seed=84, top=120, span=1000)
            r = random.Random(5)
            for k in range(7):
                cy = ((r.uniform(0, 1900) + u * 1400) % 2300) - 200
                cx = r.uniform(-100, 1100)
                for j in range(3):
                    pc.disc(ctx, cx + j * 90, cy - (j % 2) * 40, 80, "#F4E4DA", a=0.85, lift=6)
            aw.smoke(ctx, tq, 400, 1500, -200, 700, n=14, r=60, col="#ECE6DA", a=0.8, fire=False)
            pc.cutout(ctx, lambda: pralay(ctx, 560 + 8 * math.sin(tq * 20), 1150, 1.3, ang=-1.15, burn=1.0, t=tq), edge=7)
        ctx.restore()
        if fly >= 0.9:
            pc.tear_in(ctx, fly - 0.9, col="#2A1E4A")
        pc.pulse(ctx, fly / 0.6, col=(0.95, 0.55, 0.1), a=0.4)
        pc.label(ctx, 540, 330, ["PRALAY"], t - 0.05, red=("PRALAY",), size=120, seed=1)
        pc.label(ctx, 540, 480, ["RAASTA", "BADLEGA?"], t - b["r"], red=("BADLEGA?",), size=84, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


def dashed_arc(ctx, pts, col, w, a=1.0, dash=28):
    ctx.save()
    ctx.set_dash([dash, dash * 0.7])
    line(ctx, pts, col, w, a)
    ctx.restore()


def ballistic_pts(x0, y0, x1, y1, h, n=40, u=1.0):
    m = max(2, int(n * clamp(u)) + 1)
    return [(lerp(x0, x1, i / n), lerp(y0, y1, i / n) - h * math.sin(math.pi * i / n)) for i in range(m)]


class Khatra(Cued):
    """Enemy post at night: a high dotted ballistic arc and its impact X; cut to the operator at the scope; then
    the interceptor launches toward the X."""
    accent = RED

    def beats(self, d):
        return {"h": self.cue("HISAAB", d * 0.30), "i": self.cue("INTERCEPTOR", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["h"], "beep"), (b["i"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if b["h"] - 0.05 < tq < b["i"] - 0.2 and tq > b["h"] + 0.0 and tq < b["h"] + 1.6:
            u = tq - b["h"]                                          # operator at the scope
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.1, clamp(u / 1.6)), k=0.0)
            ctx.set_source_rgb(*hexc("#161A1E"))
            ctx.rectangle(-900, -900, W + 1800, H + 1800)
            ctx.fill()
            pc.torn_layer(ctx, 1480, hexc("#262A2E"), seed=95, amp=8, jag=4, shadow=0.4)
            pc.cutout(ctx, lambda: scope(ctx, 540, 840, 300, tq, blips=3), edge=8)
            dashed_arc(ctx, ballistic_pts(330, 960, 760, 960, 280, u=u / 0.8), hexc("#FFE08A"), 6, dash=14)
            if u > 0.8:
                line(ctx, [(735, 935), (785, 985)], hexc("#FF5A50"), 9)
                line(ctx, [(785, 935), (735, 985)], hexc("#FF5A50"), 9)
            who(ctx, 540, 2210, 1.1, tq, "pralay_op", "point" if u > 0.8 else "stand", mood="firm", flip=False, seed=3)
            ctx.restore()
            pc.label(ctx, 540, 330, ["RADAR", "KA", "HISAAB"], u, red=("HISAAB",), size=90, seed=3)
            pc.tear_in(ctx, u)
        else:
            later = tq >= b["i"] - 0.2
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.12, clamp(tq / max(d, 0.1))), k=0.2)
            post(ctx, tq, alert=0.5 if later else 0.0)
            draw_u = clamp(tq / max(b["h"], 0.3))
            dashed_arc(ctx, ballistic_pts(-80, 1300, 760, 1200, 1050, u=draw_u), hexc("#FFE08A"), 8)
            if draw_u > 0.98:
                line(ctx, [(730, 1170), (790, 1230)], hexc("#FF5A50"), 12)
                line(ctx, [(790, 1170), (730, 1230)], hexc("#FF5A50"), 12)
            q = clamp((draw_u - 0.0))
            bx, by = ballistic_pts(-80, 1300, 760, 1200, 1050, u=q)[-1]
            pc.cutout(ctx, lambda: pralay(ctx, bx, by, 0.32, ang=-0.9 + 1.8 * q, burn=0.6, t=tq, name=False), edge=4)
            piece(ctx, lambda: radar(ctx, 280, 1660, 0.62, tq), 280, tq, s=0.62, w=360, h=760, feet=1660, seed=4)
            piece(ctx, lambda: launcher(ctx, 820, 1720, 0.62), 820, tq, s=0.62, w=360, h=560, feet=1720, seed=5)
            who(ctx, 560, 1780, 0.6, tq, "pralay_op", "point" if later else "stand", mood="fear" if later else "firm", flip=True,
                seed=19)
            if later:
                v = tq - (b["i"] - 0.2)
                ix, iy = lerp(760, 760, v), lerp(1640, 1240, _ease(v / 1.2))
                aw.smoke(ctx, tq, ix, iy + 60, 0, 380, n=10, r=26, col="#D8D2C8", a=0.7, fire=False)
                pc.cutout(ctx, lambda: interceptor(ctx, ix, iy, 0.6, ang=-math.pi / 2, t=tq), edge=4)
            ctx.restore()
            pc.label(ctx, 540, 330, ["TAY", "RAASTA"], t - 0.1, red=("TAY",), size=104, seed=4)
            if later:
                pc.label(ctx, 540, 470, ["INTERCEPTOR", "TAIYAAR"], t - b["i"], red=("INTERCEPTOR",), size=66, bg="#FFF2D0", seed=5)
                pc.pulse(ctx, (tq - b["i"]) / 0.6, a=0.4)
        pc.grain(ctx)


class Island(Cued):
    """22 Dec 2021 calendar slip on the island coast; wide: scientists watch the TEL fire; DOOSRI: a second missile."""
    accent = SKY

    def beats(self, d):
        return {"o": self.cue("DRDO", d * 0.40), "p": self.cue("PEHLI", d * 0.55), "s": self.cue("DOOSRI", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "tick"), (b["p"], "boom"), (b["s"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["o"]:
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.1, clamp(tq / max(b["o"], 0.1))), k=0.0)
            island(ctx, tq, dusk=0.0)
            pc.cutout(ctx, lambda: calendar(ctx, 540, 860, "22 DEC 2021", "PRALAY", "FIRST FLIGHT"), edge=6)
            ctx.restore()
        else:
            u = tq - b["o"]
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.12, 1.0, _ease(u / 2.5)), k=0.0)
            island(ctx, tq, dusk=0.0)
            launches = [b["p"], b["s"]]
            fired = [tq - L for L in launches]
            piece(ctx, lambda: tel(ctx, 660, 1690, 0.6, tq, erect=1.0, loaded=not (0 < fired[0] < (b["s"] - b["p"] - 0.3)),
                                   flash=clamp(1 - max(fired) / 0.5) if max(fired) > 0 else 0),
                  660, tq, s=0.6, w=520, h=1000, feet=1690, seed=6)
            mx, my = tel_mouth(660, 1690, 0.6, 1.0)
            a = can_angle(1.0)
            for k, f in enumerate(fired):
                if f > 0 and (k == 1 or f < (b["s"] - b["p"])):
                    dist = 80 + 700 * f ** 1.3
                    px, py = mx + dist * math.cos(a) + 120 * f ** 2, my + dist * math.sin(a)
                    aw.smoke(ctx, tq, mx, my, (px - mx), (py - my) + 60, n=14, r=34, col="#F2ECE0", a=0.75, fire=False)
                    pc.cutout(ctx, lambda px=px, py=py, f=f: pralay(ctx, px, py, 0.55, ang=a + 0.12 * f, burn=1.0, t=tq, name=False),
                              edge=5)
            if max(fired) > 0:
                pc.bits(ctx, tq, n=18, seed=13, cols=("#D8BC84", "#F2ECE0"), fall=-120, drift=60, size=(6, 12), y0=1350, y1=1750,
                        a=max(0.0, 1 - (tq - b["p"]) / 3))
            who(ctx, 230, 2160, 1.0, tq, "pralay_sci", "point" if fired[0] > 0 else "stand", mood="awe" if fired[0] > 0 else "calm",
                flip=False, seed=7)
            who(ctx, 900, 2200, 0.95, tq, "pralay_off", "cheer" if fired[1] > 0.3 else ("salute" if fired[0] > 0 else "stand"),
                mood="smile" if fired[1] > 0 else "firm", flip=True, seed=8)
            ctx.restore()
            pc.label(ctx, 540, 330, ["APJ", "KALAM", "DWEEP"], u, red=("KALAM",), size=90, seed=6)
            pc.label(ctx, 540, 470, ["DO", "DIN", "DO", "UDAAN"], t - b["s"], red=("DO",), size=70, bg="#FFF2D0", seed=7)
            pc.tear_in(ctx, u, col="#1E2A44")
        pc.label(ctx, 540, 330, ["ODISHA"], t - 0.05, red=("ODISHA",), size=100, seed=8) if tq < b["o"] else None
        pc.grain(ctx)


def trajectory_card(ctx, u, tq):
    """Torn card: the high grey ballistic arc vs the low gold quasi-ballistic path; both from pad to target."""
    ctx.rectangle(80, 760, 920, 640)
    rgba(ctx, hexc("#F6EED8"))
    ctx.fill()
    line(ctx, [(140, 1300), (940, 1300)], hexc("#5A4A3A"), 6)
    pc.paper_label(ctx, 200, 1350, ["PAD"], size=40, bg=hexc("#E8D8B0"), seed=31, rot=0.0)
    pc.paper_label(ctx, 860, 1350, ["TARGET"], size=40, bg=hexc("#E8D8B0"), seed=32, rot=0.0)
    dashed_arc(ctx, ballistic_pts(200, 1300, 860, 1300, 460, u=1.0), hexc("#8A8A8A"), 6, dash=18)
    pts = ballistic_pts(200, 1300, 860, 1300, 190, u=u)
    line(ctx, pts, hexc("#E89A1A"), 12)
    x, y = pts[-1]
    circle(ctx, x, y, 14, hexc("#B8281E"))
    if u >= 1:
        for k in range(8):
            a = k * math.tau / 8 + tq
            line(ctx, [(860 + 20 * math.cos(a), 1300 + 20 * math.sin(a)), (860 + 50 * math.cos(a), 1300 + 50 * math.sin(a))],
                 hexc("#D8281E"), 6)


class Motor(Cued):
    """Close on Pralay through clouds (solid motor burning); then the torn trajectory card draws the low path."""
    accent = GOLD

    def beats(self, d):
        return {"q": self.cue("QUASI", d * 0.30), "s": self.cue("SATEEK", d * 0.80), "m": self.cue("MISSILE", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["q"], "tick"), (b["s"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["q"] + 0.4:
            sx, sy = pc.shake(tq, 0.05, amp=10, decay=3)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 560, 1000, lerp(1.0, 1.15, clamp(tq / max(b["q"] + 0.4, 0.1))), k=0.0)
            high_sky(ctx, tq, speed=1500)
            for k in range(12):
                y = 820 + 40 * k
                x0 = ((k * 191 - tq * 2600) % 1600) - 300
                line(ctx, [(x0, y), (x0 + 240, y)], (1, 1, 1), 4, 0.6)
            pc.bits(ctx, tq, n=20, seed=14, cols=("#FFFFFF", "#CFE6FF"), fall=60, drift=-900, size=(5, 10), y0=500, y1=1600, a=0.7)
            pc.cutout(ctx, lambda: pralay(ctx, 600 + 6 * math.sin(tq * 22), 1020, 1.25, ang=-0.12, burn=1.0, t=tq), edge=7)
            ctx.restore()
            pc.label(ctx, 540, 330, ["THOS", "INDHAN"], t - 0.1, red=("INDHAN",), size=104, seed=9)
            pc.label(ctx, 540, 1720, ["SOLID", "MOTOR"], t - 0.4, size=60, bg="#FFF2D0", seed=10, rot=0.02)
        else:
            u = tq - (b["q"] + 0.4)
            ctx.save()
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.06, clamp(u / 3)), k=0.0)
            high_sky(ctx, tq, speed=200, seed=41)
            pc.cutout(ctx, lambda: trajectory_card(ctx, clamp(u / max(b["s"] - b["q"] - 0.4, 0.4)), tq), edge=9)
            ctx.restore()
            pc.label(ctx, 540, 330, ["QUASI", "BALLISTIC"], u, red=("QUASI",), size=96, seed=11)
            pc.label(ctx, 540, 470, ["KAM", "OONCHA"], u - 0.3, red=("KAM",), size=74, bg="#FFF2D0", seed=12)
            pc.label(ctx, 540, 1620, ["SATEEK", "NISHAANA"], t - b["s"], red=("SATEEK",), size=76, seed=13, rot=0.02)
            pc.tear_in(ctx, u, col="#0E2048")
        pc.grain(ctx)


class Turn(Cued):
    """Range map on a cork board: 150 / 500 km rings, the path bends mid-flight, the interceptor reaches an empty X."""
    accent = GOLD

    def beats(self, d):
        return {"b": self.cue("BADALNE", d * 0.38), "p": self.cue("PURAANA", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "tick"), (b["b"], "whoosh"), (b["p"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ring = _ease(tq / 1.0)
        fly = clamp((tq - b["b"] + 0.6) / 1.6)
        miss = tq - b["p"]
        sx, sy = pc.shake(tq, b["p"], amp=10, decay=5)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(540, 640, fly), lerp(1080, 1000, fly), lerp(1.0, 1.12, fly), k=0.6)
        board(ctx)
        ox, oy = 160, 1380                                            # launch point on the map

        def mapdraw():
            range_map(ctx, 70, 640, 940, 880)
            circle(ctx, ox, oy, 16, hexc("#B8281E"))
            for r_, lab in ((300 * ring, "150"), (820 * ring, "500")):
                ctx.save()
                ctx.rectangle(70, 640, 940, 880)
                ctx.clip()
                ctx.new_sub_path()
                ctx.arc(ox, oy, r_, -math.pi / 2, 0.15)
                ctx.set_dash([22, 14])
                stroke(ctx, hexc("#2A3A5A"), 5, 0.8)
                ctx.restore()
        pc.cutout(ctx, mapdraw, edge=8)
        pc.paper_label(ctx, ox + 260, oy - 190, ["150 KM"], size=40, bg=hexc("#FFF2D0"), seed=41, rot=-0.05) if ring > 0.9 else None
        pc.paper_label(ctx, 760, 900, ["500 KM"], size=40, bg=hexc("#FFF2D0"), seed=42, rot=0.04) if ring > 0.9 else None
        old = ballistic_pts(ox, oy, 820, 900, 0, n=30)               # predicted straight path to the old X
        dashed_arc(ctx, old, hexc("#6A6A6A"), 5, dash=16)
        line(ctx, [(800, 880), (840, 920)], hexc("#5A5A5A"), 8)
        line(ctx, [(840, 880), (800, 920)], hexc("#5A5A5A"), 8)
        kx, ky = lerp(ox, 820, 0.55), lerp(oy, 900, 0.55)              # the bend point
        if fly > 0:
            p1 = min(fly / 0.55, 1)
            pts = [(lerp(ox, kx, i / 20 * p1), lerp(oy, ky, i / 20 * p1)) for i in range(21)]
            if fly > 0.55:
                p2 = (fly - 0.55) / 0.45
                pts += [(lerp(kx, 900, i / 20 * p2), lerp(ky, 1240, i / 20 * p2) - 80 * math.sin(math.pi * i / 20 * p2)) for i in range(1, 21)]
            line(ctx, pts, hexc("#E89A1A"), 10)
            hx, hy = pts[-1]
            ang = math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0] + 1e-6)
            pc.cutout(ctx, lambda: pralay(ctx, hx, hy, 0.3, ang=ang, burn=0.7, t=tq, name=False), edge=4)
        if tq > b["p"] - 0.9:                                         # interceptor from the right edge to the old X
            v = clamp((tq - (b["p"] - 0.9)) / 0.9)
            ix, iy = lerp(1000, 820, v), lerp(660, 900, v)
            dashed_arc(ctx, [(1000, 660), (ix, iy)], hexc("#D8281E"), 5, dash=12)
            pc.cutout(ctx, lambda: interceptor(ctx, ix, iy, 0.4, ang=math.atan2(240, -180), t=tq), edge=4)
        if miss > 0:
            soft(ctx, 820, 900, 120 * _ease(miss / 0.4), 120 * _ease(miss / 0.4), hexc("#DDD6C8"), 0.8 * (1 - clamp(miss / 1.5)))
            pc.paper_label(ctx, 820, 1030, ["KHAALI!"], size=46, bg=hexc("#FFD93B"), seed=43, rot=0.05)
        who(ctx, 900, 2300, 1.0, tq, "pralay_off", "behind" if miss > 0 else ("point" if tq > b["b"] else "stand"),
            mood="awe" if miss > 0 else "firm", flip=True, seed=9)
        ctx.restore()
        pc.label(ctx, 540, 330, ["150-500", "KM"], t - 0.1, red=("150-500",), size=100, seed=14)
        pc.label(ctx, 540, 470, ["MEDIA", "REPORTS"], t - 0.5, size=50, bg="#F2E2BE", seed=15)
        pc.label(ctx, 540, 1720, ["RAASTA", "BADLA"], t - b["b"], red=("BADLA",), size=76, bg="#FFF2D0", seed=16, rot=0.02)
        pc.pulse(ctx, miss / 0.6, col=(0.9, 0.7, 0.1), a=0.35)
        pc.grain(ctx)


class Test(Cued):
    """Range control room, July 2025 user trials: two traces (max and min range), the tracking ship in the window,
    the lamps turn green on SATEEK and the scientists cheer."""
    accent = GREEN

    def beats(self, d):
        return {"z": self.cue("ZYADA", d * 0.35), "k": self.cue("KAM", d * 0.55), "s": self.cue("SATEEK", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "beep"), (b["z"], "beep"), (b["k"], "beep"), (b["s"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u1 = _ease((tq - 0.2) / max(b["k"] - 0.2, 0.3))
        u2 = _ease((tq - b["k"]) / max(b["s"] - b["k"], 0.3))
        ok = _ease((tq - b["s"]) / 0.4)
        ctx.save()
        pc.cam(ctx, lerp(540, 560, ok), 1150, lerp(1.08, 1.0, clamp(tq / max(d, 0.1))), k=0.0)
        ctx.set_source_rgb(*hexc("#1E2A36"))
        ctx.rectangle(-900, -900, W + 1800, H + 1800)
        ctx.fill()
        for k in range(6):                                            # wall panels
            ctx.rectangle(-40 + 190 * k, 560, 170, 900)
            rgba(ctx, hexc("#24323F"))
            ctx.fill()

        def window():
            ctx.rectangle(600, 600, 420, 300)
            ctx.set_source_rgb(*hexc("#F2B880"))
            ctx.fill()
            ctx.rectangle(600, 790, 420, 110)
            ctx.set_source_rgb(*hexc("#2A5080"))
            ctx.fill()
            ship(ctx, 810 + 20 * math.sin(tq * 0.6), 820, 0.55)
            line(ctx, [(600, 600), (1020, 600), (1020, 900), (600, 900), (600, 600)], hexc("#141A20"), 14)
        pc.cutout(ctx, window, edge=6)

        def screen():
            ctx.rectangle(40, 600, 520, 420)
            ctx.set_source_rgb(*hexc("#06160E"))
            ctx.fill()
            for k in range(5):
                line(ctx, [(40, 680 + 70 * k), (560, 680 + 70 * k)], hexc("#163020"), 2)
            base = 960
            a1 = ballistic_pts(80, base, 520, base, 250, u=u1)
            line(ctx, a1, hexc("#3AE07A"), 6)
            if u2 > 0:
                a2 = ballistic_pts(80, base, 230, base, 110, u=u2)
                line(ctx, a2, hexc("#FFD166"), 6)
            text(ctx, "MAX", 470, 650, 34, hexc("#3AE07A"), font=CAPTION_FONT, bold=False)
            text(ctx, "MIN", 200, 650, 34, hexc("#FFD166"), font=CAPTION_FONT, bold=False)
        pc.cutout(ctx, screen, edge=8)
        for i, lab in enumerate(("RADAR", "TELEMETRY", "SHIP")):
            y = 1080 + 66 * i
            pc.paper_label(ctx, 240, y, [lab], size=38, bg=hexc("#F2E2BE"), seed=50 + i, rot=0.0)
            col = mix(hexc("#8A8A8A"), hexc("#2EB85A"), ok)
            circle(ctx, 440, y, 22, col)
            if ok > 0.5:
                line(ctx, [(428, y), (438, y + 10), (454, y - 12)], (1, 1, 1), 5)
        pc.torn_layer(ctx, 1290, hexc("#34404C"), seed=52, amp=6, jag=3, shadow=0.4)
        who(ctx, 260, 2150, 1.0, tq, "pralay_sci", "cheer" if ok > 0.5 else "point", mood="smile" if ok > 0.5 else "calm",
            flip=False, seed=10)
        who(ctx, 560, 2190, 0.95, tq, "pralay_eng", "cheer" if ok > 0.5 else ("point" if tq > b["k"] else "stand"), mood="smile" if ok > 0.5 else "calm",
            flip=True, seed=11)
        who(ctx, 860, 2150, 1.0, tq, "pralay_gen", "salute" if ok > 0.5 else "behind", mood="firm", flip=True, seed=12)
        ctx.restore()
        pc.label(ctx, 540, 330, ["JULY", "2025", "TRIALS"], t - 0.1, red=("2025",), size=90, seed=17)
        pc.label(ctx, 540, 470, ["MAX", "+", "MIN", "RANGE"], t - b["z"], red=("MAX", "MIN"), size=66, bg="#FFF2D0", seed=18)
        pc.label(ctx, 760, 1010, ["SATEEK"], t - b["s"], red=("SATEEK",), size=62, seed=19, rot=0.04)
        pc.tear_in(ctx, tq, col="#0E141A")
        pc.grain(ctx)


def nose(ctx, x, y, s, kind):
    """A warhead nose section on a trolley: kind 0 ogive, 1 blunt, 2 long penetrator."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    shapes = (
        [(-120, -40), (40, -40), (110, -16), (130, 0), (110, 16), (40, 40), (-120, 40)],
        [(-120, -40), (60, -40), (96, -24), (104, 0), (96, 24), (60, 40), (-120, 40)],
        [(-120, -34), (90, -34), (170, -8), (190, 0), (170, 8), (90, 34), (-120, 34)],
    )
    cols = (("#6E7A4E", "#2E361E"), ("#A8A08A", "#5A5444"), ("#5A6270", "#262A30"))
    form(ctx, shapes[kind], hexc(cols[kind][0]), hexc(cols[kind][1]), (-120, -40), (130, 40), w=1.2)
    ctx.rectangle(-120, -40, 20, 80)
    rgba(ctx, hexc("#1E1E1E"))
    ctx.fill()
    rrect(ctx, -140, 50, 260, 24, 8)
    rgba(ctx, hexc("#E8A030"))
    ctx.fill()
    for wx in (-110, 90):
        circle(ctx, wx, 84, 16, hexc("#1A1A1A"))
    ctx.restore()


class Twist(Cued):
    """Warhead bay: three different nose sections roll in, a technician points; then the dive on a target range."""
    accent = SAFFRON

    def beats(self, d):
        return {"y": self.cue("YAANI", d * 0.48), "a": self.cue("ANDAAZA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["y"], "whoosh"), (b["a"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["y"]:
            ctx.save()
            pc.cam(ctx, 540, 1150, lerp(1.0, 1.1, clamp(tq / max(b["y"], 0.1))), k=0.0)
            ctx.set_source_rgb(*hexc("#3A3E44"))
            ctx.rectangle(-900, -900, W + 1800, H + 1800)
            ctx.fill()
            for k in range(7):                                         # hangar ribs + lamp
                line(ctx, [(-60 + 180 * k, 500), (-60 + 180 * k, 1500)], hexc("#2A2E34"), 18)
            glow(ctx, 540, 620, 300, hexc("#FFE8B0"), 0.35)
            pc.torn_layer(ctx, 1380, hexc("#5A5E64"), seed=61, amp=6, jag=3, shadow=0.4)
            for i in range(3):
                e = _ease((tq - 0.2 - 0.45 * i) / 0.5)
                if e > 0:
                    pc.cutout(ctx, lambda i=i, e=e: nose(ctx, lerp(1400, 220 + 320 * i, e), 1300 - 150 * (i % 2), 1.0, i), edge=6)
            who(ctx, 150, 2260, 0.95, tq, "pralay_eng", "point" if tq > 1.6 else "stand", mood="calm", flip=False, seed=17)
            who(ctx, 900, 2250, 1.0, tq, "pralay_tech", "point" if tq > 1.0 else "stand", mood="calm", flip=True, seed=13)
            ctx.restore()
            pc.label(ctx, 540, 330, ["ALAG", "WARHEAD"], t - 0.1, red=("WARHEAD",), size=100, seed=20)
            pc.label(ctx, 540, 470, ["ALAG", "NISHAANE"], t - 0.8, red=("NISHAANE",), size=72, bg="#FFF2D0", seed=21)
        else:
            u = tq - b["y"]
            hit = tq - b["a"]
            sx, sy = pc.shake(tq, b["a"], amp=28, decay=4)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.15, clamp(u / 2)), k=0.3)
            pc.paper_sky(ctx, tuple(hexc(c) for c in ("#E8C89A", "#D8A070", "#B87A50", "#7A5038")), seed=62, top=120, span=900)
            pc.torn_layer(ctx, 1150, hexc("#A8885A"), seed=63, amp=20, jag=5, shadow=0.3)
            pc.torn_layer(ctx, 1450, hexc("#C8A470"), seed=64, amp=12, jag=4, shadow=0.35)
            ctx.save()                                                 # target marker on the range floor
            ctx.translate(560, 1560)
            ctx.scale(1, 0.32)
            for r_, c in ((260, "#F6F0E0"), (190, "#D8281E"), (120, "#F6F0E0"), (50, "#D8281E")):
                circle(ctx, 0, 0, r_, hexc(c))
            ctx.restore()
            pc.torn_layer(ctx, 1760, hexc("#8A6A44"), seed=65, amp=10, jag=4, shadow=0.4)
            if hit < 0:
                q = clamp(u / max(b["a"] - b["y"], 0.2))
                mx, my = lerp(-100, 560, q), lerp(500, 1520, q ** 1.6)
                ang = math.atan2(1020 * 1.6 * max(q, 0.05) ** 0.6, 660)
                aw.smoke(ctx, tq, mx - 40, my - 30, -420, -220, n=10, r=26, col="#F0E8DA", a=0.6, fire=False)
                pc.cutout(ctx, lambda: pralay(ctx, mx, my, 0.55, ang=ang, burn=1.0, t=tq), edge=5)
            aw.blast(ctx, 560, 1540, clamp(hit / 2.4), s=1.3)
            who(ctx, 210, 2300, 0.9, tq, "pralay_off", "point" if hit > 0 else "behind", mood="awe" if hit > 0 else "firm",
                flip=False, seed=18)
            if hit > 0:
                pc.bits(ctx, tq, n=30, seed=66, cols=("#C8A470", "#6A4A2A", "#FF8A2A"), fall=180, drift=60, size=(8, 20), y0=800,
                        y1=1600, a=max(0.0, 1 - hit / 2.5))
            ctx.restore()
            pc.pulse(ctx, hit / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["ANDAAZA", "GALAT"], u, red=("GALAT",), size=104, seed=22)
            pc.tear_in(ctx, u, col="#2A1A10")
        pc.grain(ctx)


class End(Cued):
    """Tricolour dawn: the raised TEL, the general salutes, the crewman beside; torn-paper poll card; loops."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("AAP", d * 0.35), "c": self.cue("BRAHMOS", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["q"], "tick"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1400, lerp(1.15, 1.0, _ease(tq / 2.0)), k=0.0)
        pc.paper_sky(ctx, tuple(hexc(c) for c in ("#FF9933", "#FFC88A", "#FFFFFF", "#8AC88A")), seed=71, top=120, span=1100)
        pc.rays(ctx, 540, 1150, 20, 1500, "#FFD27A", "#FFF2D0", rot=tq * 0.1, a=0.3)
        pc.torn_layer(ctx, 1500, hexc("#4E6A3E"), seed=72, amp=10, jag=4, shadow=0.35)
        piece(ctx, lambda: tel(ctx, 640, 1720, 0.62, tq, erect=clamp(0.4 + tq / 2.5)), 640, tq, s=0.62, w=520, h=1000, feet=1720,
              seed=14)
        who(ctx, 210, 2120, 0.95, tq, "pralay_gen", "salute" if tq > 0.6 else "attention", mood="firm", flip=False, seed=15)
        who(ctx, 950, 2160, 0.9, tq, "pralay_crew", "attention" if tq < b["q"] else "salute", mood="firm", flip=True, seed=16)
        pc.bits(ctx, tq, n=18, seed=73, cols=("#FF9933", "#FFFFFF", "#138808"), fall=90, drift=40, size=(8, 16), y0=0, y1=1400, a=0.8)
        ctx.restore()
        pc.tear_in(ctx, tq, col="#3A2A10")
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["ROKNA", "MUSHKIL"], t - 0.1, red=("MUSHKIL",), size=104, seed=23)
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("BHAROSA", "KIS PAR?"),
                    options=("PRALAY", "BRAHMOS"), y=640)
        pc.grain(ctx)
        if t > d - 0.25:
            v = clamp((t - (d - 0.25)) / 0.25)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook(), Khatra(), Island(), Motor(), Turn(), Test(), Twist(), End()]
SCENE_CLASSES = {"hook": Hook, "khatra": Khatra, "island": Island, "motor": Motor, "turn": Turn, "test": Test,
                 "twist": Twist, "end": End}

UPLOAD = {
    "titles": [
        "Pralay Missile: Hawa Mein Raasta Badalne Wali Taqat #shorts",
        "DRDO Pralay Missile Kya Hai? Quasi Ballistic Ka Raaz #shorts",
        "Pralay Missile: Jiska Raasta Padha Na Ja Sake #shorts",
    ],
    "thumb_text": "ROKOGE KAISE?",
    "queries": ["pralay missile", "drdo pralay missile", "pralay quasi ballistic missile"],
    "description": (
        "Pralay missile kya hai? DRDO ki desi quasi ballistic missile Pralay ka pehla flight test 22 December 2021 ko "
        "Odisha ke Dr APJ Abdul Kalam Island se hua, aur agle din doosra. Thos indhan wali motor, kam ooncha raasta, aur "
        "target par sateek vaar.\n\n"
        "28-29 July 2025 ko User Evaluation Trials mein lagaataar do udaanein hui: ek maximum range par, ek minimum par; "
        "dono baar nishaana sateek. Pralay alag-alag tarah ke warhead le ja sakti hai.\n\n"
        "Range ~150-500 km aur udaan ke beech raasta badalne ki kshamta media reports mein bataayi gayi hai, official "
        "release mein nahi.\n\n"
        "Sources: PIB / Ministry of Defence (22 Dec 2021 and 23 Dec 2021, Pralay flight tests; 29 Jul 2025, Pralay user "
        "evaluation trials).\n\n"
        "Aap kis par zyada bharosa karenge: Pralay ya BrahMos? Comment mein likhiye."
    ),
    "tags": ["pralay missile", "drdo pralay", "quasi ballistic missile", "indian army", "tactical missile",
             "reality shift", "indian defence", "drdo"],
    "hashtags": ["#Shorts", "#Pralay", "#DRDO"],
    "pinned_comment": "Jiska raasta padha na ja sake, use rokna sabse mushkil. Aap kis par zyada bharosa karenge: Pralay ya BrahMos?",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 600, 1200, 1.12, k=1.0, ay=1150)
    island(ctx, 0.5, dusk=1.0)
    piece(ctx, lambda: tel(ctx, 520, 1760, 0.8, 0.5, erect=1.0, loaded=False, flash=0.6), 520, 0.0, s=0.8, w=520, h=1000, feet=1760, seed=1)
    mx, my = tel_mouth(520, 1760, 0.8, 1.0)
    aw.smoke(ctx, 0.4, mx, my - 40, -60, 380, n=12, r=60, col="#ECE6DA", a=0.8, fire=False)
    pc.cutout(ctx, lambda: pralay(ctx, mx + 110, my - 190, 1.05, ang=-1.05, burn=1.0, t=0.5), edge=8)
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
    big("ROKOGE", 215, 160, (1.0, 1.0, 1.0), 16)
    big("KAISE?", 380, 160, hexc("#FF5A50"), 20)
    text(ctx, "PRALAY", 540, 1800, 80, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.pralay_missile")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
