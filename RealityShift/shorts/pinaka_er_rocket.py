"""Reality Shift Short - "Pinaka: 12 Rocket, 44 Second, Ab 120 KM" (~56 s, 7 scenes). PAPER CUT-OUT.

Slot: Sat 26 Dec 2026 #2 (Reality Shift Defence Tech). Rebuilt 23 Dec 2026 to the rudram_2_missile standard: torn-paper
sets with real set pieces, an 8x8 launcher with two six-tube pods that elevate, outriggers that drop, and a ripple salvo of
finned rockets with flame and smoke; no subtitles, labels only on torn paper.

  1. hook    - Desert dusk: the launcher ripples rockets into the sky from frame 1; a paper bow (Shiva's Pinaka) rises
  2. khatra  - Command tent: officers at a wall map, enemy guns/depots spread far; then one shell at a time, a clock running
  3. salvo   - ARDE scientist with the blueprint; the truck rolls in, outriggers drop, pods rise, 12 rockets go
  4. test    - June 2021, ITR Chandipur coast: date slip, tracking radar, rockets out to sea, 45 KM ring, range officer
  5. guided  - Two launchers fire 12 + 12; then the target range: a guided rocket corrects and hits the bullseye
  6. twist   - 29 Dec 2025: the same launcher fires LRGR-120 at night; control room screen, the range fan grows 45 -> 120
  7. end     - Tricolour dawn: the crew by their launcher; torn-paper poll card

Facts (see SOURCES): Pinaka is designed by DRDO's ARDE, Pune; one launcher fires 12 rockets in 44 seconds. PIB 25 Jun 2021:
Enhanced Pinaka flight-tested at ITR Chandipur, 25 rockets in quick succession, targets up to 45 km. PIB 14 Nov 2024:
Guided Pinaka PSQR validation trials, 12 rockets from each of two in-service launchers. MoD 29 Dec 2025: maiden flight of
the Pinaka Long Range Guided Rocket (LRGR-120) at ITR Chandipur to its 120 km maximum range, from an in-service Pinaka
launcher, hitting the target with "textbook precision".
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

TOPIC = "PINAKA ER MULTI BARREL ROCKET LAUNCHER DRDO"
OUTPUTS = {"edge": "pinaka_er_rocket_short.mp4", "files": "pinaka_er_rocket_short.mp4"}
LEGO = {"header": "paper_stamp", "caption": "paper_off", "transition": "paper_rip", "palette": "amber", "ending": "paperpoll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 126
MUSIC_STYLE = "pulse"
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
    "DRDO / Ministry of Defence: the Pinaka Multi-Barrel Rocket System is designed and developed by DRDO's Armament "
    "Research & Development Establishment (ARDE), Pune; one launcher fires a salvo of 12 rockets in 44 seconds.",
    "PIB / Ministry of Defence press release, 25 June 2021: Enhanced Pinaka rockets flight-tested at ITR Chandipur, "
    "Odisha; 25 rockets launched in quick succession against targets at different ranges, able to destroy targets up to 45 km.",
    "PIB / Ministry of Defence press release, 14 November 2024: Guided Pinaka weapon system completed its PSQR validation "
    "flight trials; 12 rockets each from two in-service launchers upgraded by the production agencies were tested.",
    "Ministry of Defence statement, 29 December 2025 (reported by DD News / All India Radio): maiden flight test of the "
    "Pinaka Long Range Guided Rocket (LRGR-120) at ITR Chandipur to its maximum range of 120 km, launched from an "
    "in-service Pinaka launcher; it carried out all planned in-flight manoeuvres and hit the target with textbook precision.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Desert dusk: the Pinaka launcher ripples rockets into the sky; a paper bow rises",
       [("एक ट्रक, बारह रॉकेट,", "EK TRUCK, BAARAH ROCKET,"),
        ("और सिर्फ चवालीस सेकंड।", "AUR SIRF CHAWALEES SECOND."),
        ("नाम है पिनाका—", "NAAM HAI PINAKA—"),
        ("शिव के धनुष के नाम पर।", "SHIV KE DHANUSH KE NAAM PAR.")], "hook", RED),
    _s("khatra", "Command tent: officers at a wall map, enemy positions spread wide; then one shell at a time",
       [("जंग में दुश्मन एक जगह नहीं बैठता।", "JANG MEIN DUSHMAN EK JAGAH NAHI BAITHTA."),
        ("तोपें, ठिकाने और रसद,", "TOPEIN, THIKAANE AUR RASAD,"),
        ("दूर-दूर तक फैले होते हैं।", "DOOR-DOOR TAK PHAILE HOTE HAIN."),
        ("एक-एक करके निशाना लगाओ, तो वक्त निकल जाता है।", "EK-EK KARKE NISHAANA LAGAAO, TO WAQT NIKAL JAATA HAI.")],
       "build", RED),
    _s("salvo", "ARDE scientist with the blueprint; the launcher rolls in, outriggers drop, pods rise, 12 rockets go",
       [("जवाब बनाया डीआरडीओ की पुणे लैब, ए-आर-डी-ई ने।", "JAWAAB BANAAYA DRDO KI PUNE LAB, A-R-D-E NE."),
        ("एक लॉन्चर, दो पॉड, बारह ट्यूब।", "EK LAUNCHER, DO POD, BAARAH TUBE."),
        ("ट्रक के पैर जमीन पर टिके,", "TRUCK KE PAIR ZAMEEN PAR TIKE,"),
        ("और चवालीस सेकंड में, बारहों रॉकेट आसमान में।", "AUR CHAWALEES SECOND MEIN, BAARAHON ROCKET AASMAAN MEIN.")],
       "punch", GOLD),
    _s("test", "June 2021, ITR Chandipur coast: rockets fly out to sea one after another; 45 km ring",
       [("जून, दो हजार इक्कीस।", "JUNE, DO HAZAAR IKKEES."),
        ("ओडिशा के चांदीपुर में पिनाका के एनहांस्ड रॉकेट,", "ODISHA KE CHANDIPUR MEIN PINAKA KE ENHANCED ROCKET,"),
        ("एक के बाद एक, पच्चीस बार दागे गए।", "EK KE BAAD EK, PACHCHEES BAAR DAAGE GAYE."),
        ("पैंतालीस किलोमीटर तक के लक्ष्यों पर।", "PAINTAALEES KILOMETER TAK KE LAKSHYON PAR.")], "tell", SKY),
    _s("guided", "Two in-service launchers fire 12 each; a guided rocket corrects its path onto the bullseye",
       [("फिर रॉकेट को मिला दिमाग।", "PHIR ROCKET KO MILA DIMAAG."),
        ("नवंबर दो हजार चौबीस, गाइडेड पिनाका के ट्रायल पूरे।", "NOVEMBER DO HAZAAR CHAUBEES, GUIDED PINAKA KE TRIAL POORE."),
        ("सेना के दो लॉन्चरों से, बारह-बारह रॉकेट।", "SENA KE DO LAUNCHERON SE, BAARAH-BAARAH ROCKET."),
        ("अब रॉकेट सिर्फ बरसते नहीं, निशाना ढूंढते हैं।", "AB ROCKET SIRF BARASTE NAHI, NISHAANA DHOONDHTE HAIN.")],
       "punch", GREEN),
    _s("twist", "29 Dec 2025: the same launcher fires the long-range guided rocket; the range fan grows to 120 km",
       [("और असली मोड़ यहां है।", "AUR ASLI MOD YAHAN HAI."),
        ("उनतीस दिसंबर, दो हजार पच्चीस।", "UNTEES DECEMBER, DO HAZAAR PACHCHEES."),
        ("सेना के मौजूदा लॉन्चर से,", "SENA KE MAUJOODA LAUNCHER SE,"),
        ("लंबी दूरी का गाइडेड रॉकेट दागा गया।", "LAMBI DOORI KA GUIDED ROCKET DAAGA GAYA."),
        ("पूरे एक सौ बीस किलोमीटर, और निशाना एकदम सटीक।", "POORE EK SAU BEES KILOMETER, AUR NISHAANA EKDAM SATEEK.")],
       "low", SAFFRON),
    _s("end", "Tricolour dawn, the crew by their launcher; torn-paper poll card",
       [("लॉन्चर वही, पर मार पैंतालीस से एक सौ बीस किलोमीटर।", "LAUNCHER WAHI, PAR MAAR PAINTAALEES SE EK SAU BEES KILOMETER."),
        ("पिनाका की अगली छलांग क्या हो—", "PINAKA KI AGLI CHHALAANG KYA HO—"),
        ("और लंबी मार, या और ज्यादा सटीकता?", "AUR LAMBI MAAR, YA AUR ZYADA SATEEKTA?")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "PINAKA": GOLD, "ROCKET": RED, "CHAWALEES": GOLD, "DHANUSH": SAFFRON, "WAQT": RED, "A-R-D-E": SKY,
    "CHANDIPUR": SKY, "PAINTAALEES": GOLD, "GUIDED": GREEN, "BEES": GOLD, "SATEEK": GREEN,
}

# ============================================================ cast + framing
FG = 1660
fg.WHO.setdefault("pinaka_gunner", {"skin": fg.DEEP, "cloth": fg.CAMO, "hat": "helmet",
                                    "hatc": (hexc("#A8A070"), hexc("#6E6A44"), hexc("#34331E")), "tache": "#17131C",
                                    "hair": "#17131C", "age": 0.15, "iris": "#3A2414", "camo": True, "medals": 0})
fg.WHO.setdefault("pinaka_cdr", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "beret",
                                 "hatc": (hexc("#3A4A7A"), hexc("#1E2A52"), hexc("#0A1028")), "tache": "#2A2220",
                                 "hair": "#3A3430", "age": 0.5, "rank": True, "iris": "#3A2414", "medals": 3})
fg.WHO.setdefault("pinaka_sci", {"skin": fg.FAIR, "cloth": fg.COAT, "hat": "hair", "hair": "#8A847C", "tache": "#8A847C",
                                 "age": 0.65, "iris": "#3A2212", "glasses": True, "medals": 0})
fg.WHO.setdefault("pinaka_eng", {"skin": fg.DEEP, "cloth": fg.COAT, "hat": "bun", "hair": "#141014", "age": 0.05,
                                 "iris": "#2A1A10", "woman": True, "medals": 0})
fg.WHO.setdefault("pinaka_range", {"skin": fg.TAN, "cloth": fg.KHAKI, "hat": "peaked", "hatc": fg.KHAKI, "band": "#7A2A1E",
                                   "tache": "#1E1818", "beard": "#1E1818", "hair": "#1E1818", "age": 0.4, "iris": "#3A2414",
                                   "medals": 1})
fg.WHO.setdefault("pinaka_spot", {"skin": fg.TAN, "cloth": fg.CAMO, "hat": "turban",
                                  "hatc": (hexc("#5A8A5A"), hexc("#2E5A38"), hexc("#12281A")), "tache": "#17131C",
                                  "beard": "#1E181C", "hair": "#17131C", "age": 0.2, "iris": "#3A2414", "camo": True})
fg.WHO.setdefault("pinaka_driver", {"skin": fg.FAIR, "cloth": fg.OLIVE, "hat": "hair", "hair": "#241C18", "tache": "#241C18",
                                    "age": 0.25, "iris": "#3A2414", "medals": 0})


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


def who(ctx, x, feet, s, tq, role, pose, mood="firm", flip=False, seed=0, enter=None, side=-1):
    piece(ctx, lambda: person(ctx, x, feet, s, tq, role, pose=pose, mood=mood, flip=flip), x, tq, s=s, feet=feet,
          seed=seed, enter=enter, side=side)


# ============================================================ hardware (paper)
OL = hexc("#6E7A4A")
OD = hexc("#2E3620")
ELEV = 0.80          # pod angle at full elevation (rad)
PIVOT = (-250, -205)
POD_L = 440


def _camo(ctx, x0, y0, x1, y1, seed):
    r = random.Random(seed)
    for _ in range(9):
        soft(ctx, r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(26, 60), r.uniform(12, 26),
             r.choice((hexc("#3E4A2A"), hexc("#8A7A4A"), hexc("#4A3A26"))), 0.55, r.uniform(-0.5, 0.5))


def rocket(ctx, x, y, ang, s=1.0, burn=1.0, t=0.0, guided=False, canard=0.0, lrgr=False):
    """A Pinaka rocket, nose to +x: slim body, ogive nose, four wrap-around tail fins (two show), motor flame."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    L = 1.25 if lrgr else 1.0
    tail = -150 * L
    if burn > 0:
        for k, (c, a) in enumerate(((hexc("#FF6A2B"), 0.75), (hexc("#FFD27A"), 0.9), ((1, 1, 0.95), 1.0))):
            f = burn * (1 + 0.22 * math.sin(t * 40 + k)) * (1 - 0.3 * k)
            ctx.move_to(tail, -11)
            ctx.line_to(tail - 170 * f, 0)
            ctx.line_to(tail, 11)
            ctx.close_path()
            rgba(ctx, c, a)
            ctx.fill()
    body = hexc("#E8E4D4") if not lrgr else hexc("#F2F2EC")
    form(ctx, [(tail, -12), (120 * L, -12), (160 * L, -6), (176 * L, 0), (160 * L, 6), (120 * L, 12), (tail, 12)],
         body, hexc("#8A8670"), (0, -12), (0, 12), k=0.05, w=1.2, blobs=[(0, -7, 120, 3, (1, 1, 1), 0.7)])
    ctx.rectangle(90 * L, -12, 14, 24)
    rgba(ctx, hexc("#5A6A3A"))
    ctx.fill()
    ctx.rectangle(-40 * L, -12, 8, 24)
    rgba(ctx, hexc("#C8281E"))
    ctx.fill()
    for d in (-1, 1):
        form(ctx, [(tail, d * 12), (tail + 46, d * 12), (tail + 30, d * 42), (tail + 4, d * 44)], hexc("#C8C4B0"),
             hexc("#6A6650"), (tail, 0), (tail + 46, 0), k=0.05, w=1.0)
        if guided:
            a = d * canard
            ctx.save()
            ctx.translate(130 * L, d * 12)
            ctx.rotate(a)
            form(ctx, [(-14, 0), (14, 0), (6, d * 22), (-8, d * 22)], hexc("#C8C4B0"), hexc("#6A6650"), (-14, 0), (14, 0), k=0.05, w=1.0)
            ctx.restore()
    ctx.restore()


def muzzle(x, y, s, elev, side=0):
    """World position of the pod mouth and the launch angle for a launcher drawn at (x, y, s)."""
    a = elev * ELEV
    lx, ly = POD_L - 10, -55 - 12 * side
    wx = PIVOT[0] + lx * math.cos(a) + ly * math.sin(a)
    wy = PIVOT[1] - lx * math.sin(a) + ly * math.cos(a)
    return x + s * wx, y + s * wy, a


def launcher(ctx, x, y, s, t, elev=1.0, jacks=1.0, fired=0, roll=0.0):
    """Pinaka launcher on an 8x8 truck, cab to +x: two six-tube pods on a turntable (elev 0 = travel, 1 = firing),
    outrigger jacks (jacks 0 = up, 1 = on the ground); `fired` rockets have left their tubes."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for jx in (-300, 90):                                       # outriggers
        foot = -96 + 96 * jacks
        line(ctx, [(jx, -96), (jx, foot)], OD, 20)
        form(ctx, [(jx - 34, foot - 12), (jx + 34, foot - 12), (jx + 34, foot), (jx - 34, foot)], hexc("#4A5232"), OD,
             (0, foot - 12), (0, foot), k=0.02, w=1.0)
    form(ctx, [(-335, -126), (335, -126), (335, -76), (-335, -76)], hexc("#56603C"), OD, (0, -126), (0, -76), k=0.03, w=1.4)
    for wx in (-250, -150, 140, 240):                           # 8x8: four axles
        for mg in (0,):
            ctx.arc(wx, -50 - mg, 62, math.pi, 0)
            rgba(ctx, hexc("#3E4628"))
            ctx.fill()
        circle(ctx, wx, -46, 48, hexc("#16180F"))
        circle(ctx, wx, -46, 22, hexc("#6A6E5A"))
        for k in range(5):
            an = roll + k * math.tau / 5
            circle(ctx, wx + 13 * math.cos(an), -46 + 13 * math.sin(an), 4, hexc("#2A2C22"))
    form(ctx, [(170, -76), (170, -262), (268, -262), (334, -196), (340, -76)], OL, OD, (170, -262), (340, -76), k=0.04, w=1.4)
    _camo(ctx, 180, -250, 320, -90, 4)
    form(ctx, [(188, -246), (262, -246), (312, -196), (188, -196)], hexc("#A8D0E0"), hexc("#4A6A7A"), (188, -246), (312, -196), k=0.03, w=1.0)
    line(ctx, [(240, -190), (240, -86)], OD, 3, 0.7)
    for k in range(4):
        line(ctx, [(322, -170 + 22 * k), (340, -170 + 22 * k)], OD, 4, 0.8)
    form(ctx, [(-330, -170), (150, -170), (150, -126), (-330, -126)], OL, OD, (0, -170), (0, -126), k=0.03, w=1.2)
    _camo(ctx, -320, -168, 140, -128, 5)
    form(ctx, [(-300, -205), (-200, -205), (-180, -170), (-320, -170)], hexc("#4E5834"), OD, (0, -205), (0, -170), k=0.03, w=1.0)
    a = elev * ELEV
    ctx.save()
    ctx.translate(*PIVOT)
    ctx.rotate(-a)
    for side, (dx, dy, c) in enumerate(((-16, -22, hexc("#4E5A34")), (0, 0, OL))):     # rear pod, front pod
        form(ctx, [(dx, dy - 118), (POD_L + dx, dy - 118), (POD_L + dx, dy), (dx, dy)], c, OD, (0, dy - 118), (0, dy), k=0.02, w=1.4)
        if side:
            _camo(ctx, 10, -112, POD_L - 20, -6, 6)
            for yy in (-40, -79):
                line(ctx, [(6, yy), (POD_L - 6, yy)], OD, 3, 0.6)
            for xx in (110, 230, 350):
                line(ctx, [(xx, -118), (xx, 0)], OD, 5, 0.7)
        ctx.rectangle(POD_L + dx - 18, dy - 118, 18, 118)
        rgba(ctx, mix(c, (0, 0, 0), 0.35))
        ctx.fill()
        for row in range(3):
            tube = side * 6 + row * 2
            empty = tube < fired
            cy_ = dy - 20 - 39 * row
            circle(ctx, POD_L + dx - 9, cy_, 14, hexc("#14140E") if empty else hexc("#C8281E"))
            if not empty:
                circle(ctx, POD_L + dx - 9, cy_, 6, hexc("#F0E8D0"))
    ctx.restore()
    ctx.restore()


def bow(ctx, x, y, r, t=0.0):
    """Shiva's bow Pinaka as a golden torn-paper cut-out: recurved limbs, grip, string."""
    ctx.save()
    ctx.translate(x, y)
    pts = [(r * math.cos(a), -r * 0.55 * math.sin(a) * 1.0 + r * 0.25) for a in [math.pi * (0.08 + 0.84 * i / 30) for i in range(31)]]
    line(ctx, [(pts[0][0] + 40, pts[0][1] + 30), (pts[-1][0] - 40, pts[-1][1] + 30)], hexc("#FFF2D0"), 6)
    line(ctx, [(pts[0][0] + 40, pts[0][1] + 30)] + pts + [(pts[-1][0] - 40, pts[-1][1] + 30)], hexc("#7A4A10"), 46)
    line(ctx, [(pts[0][0] + 40, pts[0][1] + 30)] + pts + [(pts[-1][0] - 40, pts[-1][1] + 30)], hexc("#F2B43A"), 30)
    line(ctx, pts, hexc("#FFE08A"), 10, 0.8)
    rrect(ctx, -34, -r * 0.3 - 40, 68, 80, 12)
    rgba(ctx, hexc("#B8281E"))
    ctx.fill()
    ctx.restore()


def salvo(ctx, tq, t0, mz, n=12, dt=0.3, speed=1500.0, grav=340.0, s=1.0, life=1.7, smoke=True, seed=1, guided=False):
    """Ripple salvo from the muzzle mz=(x, y, angle): rocket k leaves at t0 + k*dt. Returns how many have left."""
    x0, y0, a = mz
    out, live = 0, []
    r = random.Random(seed)
    jit = [(r.uniform(-1, 1), r.uniform(0.9, 1.1)) for _ in range(n)]
    for k in range(n):
        g = tq - (t0 + k * dt)
        if g < 0:
            continue
        out += 1
        if g > life:
            continue
        sp = speed * jit[k][1]
        vx, vy = sp * math.cos(a + 0.03 * jit[k][0]), -sp * math.sin(a + 0.03 * jit[k][0])
        px, py = x0 + vx * g, y0 + vy * g + 0.5 * grav * g * g
        ang = math.atan2(vy + grav * g, vx)
        live.append((px, py, ang, g))
    for px, py, ang, g in live:
        if smoke:
            aw.smoke(ctx, tq + g, px - 150 * s * math.cos(ang), py - 150 * s * math.sin(ang), -360 * s * math.cos(ang),
                     -360 * s * math.sin(ang), n=8, r=20 * s, col="#E8E2D4", a=0.55, fire=False)
    for k in range(n):                                            # muzzle flash + ground dust at each launch
        g = tq - (t0 + k * dt)
        if 0 <= g < 0.25:
            soft(ctx, x0, y0, 90 * s, 70 * s, hexc("#FFD27A"), 0.8 * (1 - g / 0.25))
    if live:
        pc.cutout(ctx, lambda: [rocket(ctx, px, py, ang, s=s, t=tq, guided=guided, canard=0.3 * math.sin(tq * 9))
                                for px, py, ang, g in live], edge=4)
    return out


def last_launch(tq, t0, n=12, dt=0.3):
    k = int(clamp((tq - t0) / dt, 0, n - 1))
    return t0 + k * dt if tq >= t0 else 1e9


def slip(ctx, x, y, rows, rot=-0.04, head="#2E6A3A"):
    """A paper date slip: coloured head row + two lines."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.rectangle(-280, -160, 560, 320)
    ctx.set_source_rgb(*hexc("#FFF8EA"))
    ctx.fill()
    ctx.rectangle(-280, -160, 560, 84)
    ctx.set_source_rgb(*hexc(head))
    ctx.fill()
    text(ctx, rows[0], 0, -118, 54, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, rows[1], 0, -4, 72, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    text(ctx, rows[2], 0, 86, 48, hexc("#5A4A3A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def tree(ctx, x, y, s, seed=0):
    """Desert khejri tree: forked trunk, flat paper canopy."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    line(ctx, [(0, 0), (-6, -90), (-40, -150)], hexc("#3A2A1A"), 16)
    line(ctx, [(-6, -90), (36, -160)], hexc("#3A2A1A"), 12)
    r = random.Random(seed)
    for k in range(6):
        pc.disc(ctx, -70 + 30 * k + r.uniform(-8, 8), -170 - 24 * math.sin(k * 0.6) + r.uniform(-8, 8), 40, "#4A5A2A", lift=3)
    ctx.restore()


def tank_hulk(ctx, x, y, s):
    """Old target tank hulk on the range (rusty, no turret markings)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-170, 0), (170, 0), (190, -50), (-190, -50)], hexc("#6A4A32"), hexc("#2A1A10"), (0, -50), (0, 0), k=0.03, w=1.2)
    form(ctx, [(-90, -50), (80, -50), (60, -110), (-70, -110)], hexc("#7A5A3A"), hexc("#3A2A1A"), (0, -110), (0, -50), k=0.05, w=1.0)
    line(ctx, [(60, -86), (230, -100)], hexc("#3A2A1A"), 14)
    for k in range(6):
        circle(ctx, -150 + 60 * k, -10, 20, hexc("#2A1E14"))
    ctx.restore()


def radar_tower(ctx, x, y, s, t):
    """Range tracking radar: lattice tower with a turning dish."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):
        line(ctx, [(d * 70, 0), (d * 30, -420)], hexc("#C8CCD0"), 10)
    for k in range(6):
        yy = -70 * k
        w = 70 - 40 * k / 6
        line(ctx, [(-w, yy), (w, yy - 70)], hexc("#A8ACB0"), 5)
        line(ctx, [(w, yy), (-w, yy - 70)], hexc("#A8ACB0"), 5)
    form(ctx, [(-60, -420), (60, -420), (60, -480), (-60, -480)], hexc("#E8ECF0"), hexc("#6A7078"), (0, -480), (0, -420), k=0.03, w=1.0)
    ctx.save()
    ctx.translate(0, -560)
    ctx.scale(0.3 + 0.7 * abs(math.cos(t * 1.3)), 1)
    form(ctx, [(-120, -70), (0, -90), (120, -70), (140, 0), (120, 70), (0, 90), (-120, 70), (-140, 0)],
         hexc("#F2F2EE"), hexc("#7A7E84"), (-120, -90), (120, 90), k=0.15, w=1.4)
    ctx.restore()
    ctx.restore()


# ============================================================ paper worlds
def desert(ctx, tq, dusk=1.0):
    cols = ("#2E2448", "#6A3450", "#C85A3E", "#F2A55A") if dusk else ("#8EC0E4", "#A8D0EC", "#D8E4E4", "#F0E2BE")
    pc.paper_sky(ctx, tuple(hexc(c) for c in cols), seed=11 if dusk else 13, top=120, span=1000)
    if dusk:
        glow(ctx, 860, 1040, 300, hexc("#FFB860"), 0.5)
        pc.disc(ctx, 860, 1040, 95, "#FFD27A")
    else:
        pc.disc(ctx, 190, 640, 70, "#FFF4C8")
    pc.torn_layer(ctx, 1110, hexc("#7A5070" if dusk else "#C8B48A"), seed=14, amp=34, wave=0.004, jag=4, shadow=0.25)
    pc.torn_layer(ctx, 1200, hexc("#B06A44" if dusk else "#DDB878"), seed=15, amp=40, wave=0.005, jag=4, shadow=0.3)
    for x, y, s, sd in ((90, 1250, 0.8, 1), (980, 1235, 0.7, 2)):
        tree(ctx, x, y, s, sd)
    pc.torn_layer(ctx, 1380, hexc("#8E5A36" if dusk else "#C89E62"), seed=16, amp=30, wave=0.004, jag=5, shadow=0.35)
    if not dusk:
        for fx in (60, 1010):
            line(ctx, [(fx, 1390), (fx, 1250)], hexc("#3A2A1A"), 6)
            ctx.move_to(fx, 1250)
            ctx.line_to(fx + 60 + 6 * math.sin(tq * 6 + fx), 1270)
            ctx.line_to(fx, 1290)
            ctx.close_path()
            rgba(ctx, hexc("#D8281E"))
            ctx.fill()
    pc.torn_layer(ctx, 1640, hexc("#6A4026" if dusk else "#A87E4A"), seed=17, amp=16, jag=5, shadow=0.4)


def tent(ctx, tq):
    ctx.set_source_rgb(*hexc("#4E5434"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(-2, 9):
        x = 140 * k + 30
        line(ctx, [(x, 0), (x + 60, 1500)], hexc("#3A4026"), 10, 0.7)
    for k, (y, c) in enumerate(((240, "#5E6440"), (420, "#565C3A"))):
        pc.torn_layer(ctx, y, hexc(c), seed=40 + k, amp=8, jag=3, shadow=0.2)
    sw = 0.08 * math.sin(tq * 1.4)
    lx, ly = 540 + 220 * math.sin(sw), 470 + 30 * (1 - math.cos(sw))
    line(ctx, [(540, 240), (lx, ly)], hexc("#1A1A12"), 4)
    glow(ctx, lx, ly + 20, 260, hexc("#FFE0A0"), 0.35)
    circle(ctx, lx, ly + 20, 22, hexc("#FFF0C0"))
    pc.torn_layer(ctx, 1500, hexc("#3A3424"), seed=43, amp=10, jag=4, shadow=0.4)


MARKS = [(250, 700, "gun"), (720, 690, "depot"), (420, 860, "gun"), (860, 900, "post"), (180, 980, "depot"),
         (600, 1010, "gun"), (900, 1060, "gun")]


def wall_map(ctx, tq, shown, hit=-1):
    """Paper ops map: terrain patches, a river, the border; enemy markers pop in (shown 0..7)."""
    ctx.rectangle(80, 570, 920, 560)
    ctx.set_source_rgb(*hexc("#EADCB4"))
    ctx.fill()
    r = random.Random(5)
    for _ in range(10):
        soft(ctx, r.uniform(120, 960), r.uniform(620, 1090), r.uniform(60, 140), r.uniform(30, 70), hexc("#B8C08A"), 0.6)
    ctx.move_to(80, 820)
    ctx.curve_to(300, 760, 500, 960, 1000, 900)
    stroke(ctx, hexc("#5A8AC0"), 14)
    for k in range(18):
        x = 100 + 52 * k
        line(ctx, [(x, 1110 - 10 * math.sin(k)), (x + 28, 1105 - 10 * math.sin(k + 0.5))], hexc("#B8281E"), 6)
    for k in range(1, 6):
        line(ctx, [(80 + 153 * k, 570), (80 + 153 * k, 1130)], hexc("#8A7A5A"), 1.5, 0.5)
    for i, (x, y, kind) in enumerate(MARKS[:shown]):
        c = hexc("#4A4A4A") if i < hit else hexc("#C8281E")
        if kind == "gun":
            ctx.move_to(x, y - 30)
            ctx.line_to(x + 30, y + 22)
            ctx.line_to(x - 30, y + 22)
            ctx.close_path()
        else:
            ctx.rectangle(x - 26, y - 22, 52, 44)
        rgba(ctx, c)
        ctx.fill()
        if i < hit:
            line(ctx, [(x - 34, y - 34), (x + 34, y + 34)], hexc("#1A1410"), 8)
            line(ctx, [(x + 34, y - 34), (x - 34, y + 34)], hexc("#1A1410"), 8)
    for d in range(4):
        circle(ctx, 80 + (d % 2) * 920, 570 + (d // 2) * 560, 12, hexc("#B8281E"))


def clock(ctx, x, y, r, tq, fast=1.0):
    pc.disc(ctx, x, y, r, "#FFF8EA")
    for k in range(12):
        an = k * math.tau / 12
        line(ctx, [(x + 0.8 * r * math.cos(an), y + 0.8 * r * math.sin(an)), (x + 0.92 * r * math.cos(an), y + 0.92 * r * math.sin(an))],
             hexc("#1A1410"), 4)
    an = -math.pi / 2 + tq * 2.6 * fast
    line(ctx, [(x, y), (x + 0.78 * r * math.cos(an), y + 0.78 * r * math.sin(an))], hexc("#C8281E"), 7)
    an2 = -math.pi / 2 + tq * 0.25 * fast
    line(ctx, [(x, y), (x + 0.5 * r * math.cos(an2), y + 0.5 * r * math.sin(an2))], hexc("#1A1410"), 10)
    circle(ctx, x, y, 8, hexc("#1A1410"))


def coast(ctx, tq, night=0.0):
    day = ("#BFE0F2", "#A8D0EA", "#F2DCB0", "#F6C890")
    dark = ("#0A1028", "#14204A", "#22306A", "#34407A")
    cols = tuple(mix(hexc(a), hexc(b), night) for a, b in zip(day, dark))
    pc.paper_sky(ctx, cols, seed=21, top=120, span=980)
    if night:
        pc.disc(ctx, 860, 520, 60, "#F6F0D8")
        r = random.Random(3)
        for _ in range(40):
            circle(ctx, r.uniform(0, W), r.uniform(150, 900), r.uniform(2, 4), (1, 1, 1), 0.7)
    for k, (y, c) in enumerate(((1040, "#3A6A9A"), (1100, "#2E5A8A"), (1180, "#244C7A"))):
        pc.torn_layer(ctx, y + 5 * math.sin(tq * 2 + k), mix(hexc(c), hexc("#0A1430"), 0.6 * night),
                      seed=22 + k + int(tq * 4) % 3, amp=8, wave=0.02, jag=3, shadow=0.2)
    pc.torn_layer(ctx, 1300, mix(hexc("#E2CC96"), hexc("#3A3A4A"), 0.7 * night), seed=26, amp=12, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1600, mix(hexc("#C8AE76"), hexc("#2A2A36"), 0.7 * night), seed=27, amp=10, jag=5, shadow=0.4)


def target_range(ctx, tq, scorch=0.0):
    pc.paper_sky(ctx, (hexc("#C8D8E0"), hexc("#D8D8C8"), hexc("#E8D8B4"), hexc("#E0C894")), seed=31, top=120, span=980)
    pc.torn_layer(ctx, 1000, hexc("#A89070"), seed=32, amp=40, wave=0.005, jag=5, shadow=0.25)
    pc.torn_layer(ctx, 1080, hexc("#C8A874"), seed=33, amp=14, jag=4, shadow=0.3)
    for k, (rx, c) in enumerate(((330, "#F6F0E0"), (250, "#C8281E"), (170, "#F6F0E0"), (90, "#C8281E"))):
        ctx.save()
        ctx.translate(600, 1300)
        ctx.scale(1, 0.24)
        ctx.arc(0, 0, rx, 0, math.tau)
        ctx.restore()
        rgba(ctx, mix(hexc(c), hexc("#2A1E14"), scorch * (0.4 + 0.15 * k)))
        ctx.fill()
    tank_hulk(ctx, 260, 1240, 0.55)
    tank_hulk(ctx, 900, 1290, 0.5)
    pc.torn_layer(ctx, 1560, hexc("#8E7048"), seed=34, amp=12, jag=5, shadow=0.4)


def sandbags(ctx, x, y, n=5):
    for row in range(2):
        for k in range(n - row):
            cx = x + 92 * k + 46 * row
            cy = y - 50 * row
            form(ctx, [(cx - 48, cy), (cx - 44, cy - 46), (cx + 44, cy - 46), (cx + 48, cy)], hexc("#C8B080"), hexc("#6A5A3A"),
                 (cx, cy - 46), (cx, cy), k=0.3, w=1.0)


def control_room(ctx, tq):
    ctx.set_source_rgb(*hexc("#222C36"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(7):
        line(ctx, [(160 * k, 540), (160 * k, 1240)], hexc("#2C3844"), 6)
    pc.torn_layer(ctx, 1240, hexc("#3A4652"), seed=51, amp=6, jag=3, shadow=0.4)
    for k in range(9):
        circle(ctx, 90 + 110 * k, 1300, 12, hexc("#5FE08A") if (k + int(tq * 3)) % 3 else hexc("#FFA53A"))
    pc.torn_layer(ctx, 1520, hexc("#2A333C"), seed=52, amp=6, jag=3, shadow=0.4)


def range_fan(ctx, tq, grow, dot, hit):
    """Control-room screen: launcher icon bottom-left, the 45 km arc and the 120 km arc sweeping out, the flight dot."""
    ctx.rectangle(60, 560, 960, 640)
    ctx.set_source_rgb(*hexc("#0A1A16"))
    ctx.fill()
    for k in range(8):
        line(ctx, [(60 + 120 * k, 560), (60 + 120 * k, 1200)], hexc("#163A2E"), 2)
    cx, cy = 130, 1150
    r45 = 260
    r120 = r45 * 120 / 45
    ctx.new_sub_path()
    ctx.arc(cx, cy, r45, -math.pi / 2, 0)
    stroke(ctx, hexc("#FFD166"), 6)
    text(ctx, "45 KM", cx + r45 * 0.70 + 50, cy - r45 * 0.70 - 10, 40, hexc("#FFD166"), font=CAPTION_FONT, bold=False)
    if grow > 0:
        rr = lerp(r45, min(r120, 860), grow)
        ctx.new_sub_path()
        ctx.arc(cx, cy, rr, -math.pi / 2, -math.pi / 2 + (math.pi / 2) * min(1, grow * 1.2))
        stroke(ctx, hexc("#5FE08A"), 8)
        if grow > 0.9:
            text(ctx, "120 KM", cx + rr * 0.72, cy - rr * 0.70 - 30, 52, hexc("#5FE08A"), font=CAPTION_FONT, bold=False)
    rocket_icon = [(cx + 40, cy - 30)]
    tx, ty = cx + min(r120, 860) * math.cos(-0.5), cy + min(r120, 860) * math.sin(-0.5)
    pts = []
    for i in range(41):
        u = i / 40
        pts.append((lerp(cx, tx, u), lerp(cy, ty, u) - 260 * math.sin(math.pi * u)))
    n = max(2, int(41 * clamp(dot)))
    line(ctx, pts[:n], hexc("#3AE07A"), 5)
    circle(ctx, *pts[n - 1], 10, hexc("#B8FFD0"))
    for k in range(3):
        ctx.new_sub_path()
        ctx.arc(tx, ty, 18 + 14 * k + (10 * hit if hit > 0 else 0), 0, math.tau)
        stroke(ctx, hexc("#FF6A5A") if hit > 0 else hexc("#FFA53A"), 4, 0.9)
    form(ctx, [(cx - 40, cy + 20), (cx + 40, cy + 20), (cx + 40, cy - 6), (cx - 40, cy - 6)], hexc("#8E9A60"), OD, (0, cy - 6), (0, cy + 20), w=1.0)
    line(ctx, [(cx - 20, cy - 6)] + rocket_icon, hexc("#8E9A60"), 12)


def tricolour(ctx, tq):
    pc.paper_sky(ctx, (hexc("#FF9933"), hexc("#FFC88A"), hexc("#FFFFFF"), hexc("#8AC88A")), seed=71, top=120, span=1100)
    pc.rays(ctx, 540, 1050, 20, 1500, "#FFD27A", "#FFF2D0", rot=tq * 0.1, a=0.3)
    pc.torn_layer(ctx, 1400, hexc("#5A6A4A"), seed=72, amp=10, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1700, hexc("#3E4A30"), seed=73, amp=10, jag=4, shadow=0.4)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: dusk desert, the launcher already rippling rockets skyward; on PINAKA a golden paper bow rises."""
    accent = RED

    def beats(self, d):
        return {"c": self.cue("CHAWALEES", d * 0.25), "p": self.cue("PINAKA", d * 0.55), "dh": self.cue("DHANUSH", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["c"], "whoosh"), (b["p"], "boom"), (b["dh"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        t0 = -0.25
        sx, sy = pc.shake(tq, last_launch(tq, t0, dt=0.34), amp=9, decay=8)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 470, 1180, lerp(1.15, 1.0, _ease(tq / 2.6)), k=0.55)
        desert(ctx, tq, dusk=1.0)
        bu = _ease((tq - b["dh"]) / 0.6)
        if bu > 0:
            glow(ctx, 770, 980, 340 * bu, hexc("#FFD27A"), 0.5)
            pc.cutout(ctx, lambda: bow(ctx, 770, 1100 - 100 * bu, 270 * bu, tq), edge=7)
        X, Y, S = 470, 1560, 1.2
        mz = muzzle(X, Y, S, 1.0)
        aw.smoke(ctx, tq, X - 200, Y - 40, -300, -60, n=10, r=60, col="#C8A880", a=0.45, fire=False)
        fired = salvo(ctx, tq, t0, mz, n=12, dt=0.34, speed=1050, grav=200, s=0.85, life=2.4, seed=2)
        piece(ctx, lambda: launcher(ctx, X, Y, S, tq, elev=1.0, jacks=1.0, fired=fired), X, tq, s=S, w=360, h=760, feet=Y, seed=1)
        pc.bits(ctx, tq, n=22, seed=3, cols=("#E8C890", "#C8A070", "#FFE0A0"), fall=-60, drift=40, size=(6, 14), y0=1200, y1=1800, a=0.8)
        ctx.restore()
        pc.pulse(ctx, (tq - b["p"]) / 0.6, col=(1.0, 0.6, 0.1), a=0.35)
        if tq < b["p"]:
            pc.label(ctx, 540, 330, ["12", "ROCKET"], t - 0.05, red=("12",), size=120, seed=1)
            pc.label(ctx, 540, 480, ["44", "SECOND"], t - b["c"], red=("44",), size=90, bg="#FFF2D0", seed=2)
        else:
            pc.label(ctx, 540, 330, ["PINAKA"], t - b["p"], red=("PINAKA",), size=130, seed=3)
            pc.label(ctx, 540, 480, ["SHIV", "KA", "DHANUSH"], t - b["dh"], red=("DHANUSH",), size=76, bg="#FFF2D0", seed=4)
        pc.grain(ctx)


class Khatra(Cued):
    """Command tent: the commander and range officer at a wall map, enemy positions pop in far apart;
    then close on the map: one shell at a time, a clock spinning."""
    accent = RED

    def beats(self, d):
        return {"f": self.cue("TOPEIN", d * 0.18), "e": self.cue("KARKE", d * 0.60), "w": self.cue("WAQT", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["f"], "tick"), (b["e"], "thud"), (b["w"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["e"]:
            shown = int(clamp((tq - b["f"]) / 1.6) * 7) + (1 if tq > b["f"] else 0)
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.1, clamp(tq / max(b["e"], 0.1))), k=0.0)
            tent(ctx, tq)
            pc.cutout(ctx, lambda: wall_map(ctx, tq, min(7, shown)), edge=8)
            who(ctx, 230, 2080, 1.05, tq, "pinaka_cdr", pose=("behind" if tq > b["f"] + 2.2 else "point") if tq > b["f"] else "stand", mood="firm",
                flip=False, seed=4)
            who(ctx, 860, 2080, 1.0, tq, "pinaka_range", pose="behind" if tq < b["f"] + 0.8 else ("point" if tq < b["e"] - 0.6 else "attention"),
                mood="calm", flip=True, seed=5)
            ctx.restore()
            pc.label(ctx, 540, 330, ["DOOR-DOOR", "THIKAANE"], t - b["f"], red=("DOOR-DOOR",), size=88, seed=5)
            pc.tear_in(ctx, t, col="#1A1A12")
        else:
            u = tq - b["e"]
            hit = int(u / 0.9)
            ctx.save()
            pc.cam(ctx, 520, 860, lerp(1.35, 1.5, clamp(u / 3)), k=0.0)
            tent(ctx, tq)
            pc.cutout(ctx, lambda: wall_map(ctx, tq, 7, hit=hit), edge=8)
            if hit < 7:
                tx, ty, _ = MARKS[hit]
                q = (u % 0.9) / 0.9
                px, py = lerp(120, tx, q), lerp(1120, ty, q) - 160 * math.sin(math.pi * q)
                circle(ctx, px, py, 12, hexc("#1A1410"))
                if q > 0.85:
                    soft(ctx, tx, ty, 60, 50, hexc("#FFA53A"), 0.8)
            ctx.restore()
            pc.cutout(ctx, lambda: clock(ctx, 880, 1290, 120, tq, fast=2.0), edge=6)
            pc.label(ctx, 540, 330, ["EK-EK", "KARKE?"], u, red=("KARKE?",), size=96, seed=6)
            pc.label(ctx, 540, 480, ["WAQT", "KHATAM"], t - b["w"], red=("WAQT",), size=76, bg="#FFF2D0", seed=7)
            pc.tear_in(ctx, u, col="#2A1A10", seed=24)
        pc.grain(ctx)


class Salvo(Cued):
    """The ARDE scientist holds up the blueprint; the launcher rolls in, outriggers drop, pods rise; 12 rockets ripple out."""
    accent = GOLD

    def beats(self, d):
        return {"l": self.cue("LAUNCHER", d * 0.30), "j": self.cue("PAIR", d * 0.50), "f": self.cue("CHAWALEES", d * 0.68)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["l"], "whoosh"), (b["j"], "thud"), (b["f"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["l"]:
            ctx.save()
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.1, clamp(tq / max(b["l"], 0.1))), k=0.0)
            desert(ctx, tq, dusk=0.0)

            def blueprint():
                ctx.save()
                ctx.translate(700, 950)
                ctx.rotate(0.03)
                ctx.rectangle(-300, -230, 600, 460)
                ctx.set_source_rgb(*hexc("#1E4A8A"))
                ctx.fill()
                for k in range(1, 12):
                    line(ctx, [(-300 + 50 * k, -230), (-300 + 50 * k, 230)], hexc("#3A6AAA"), 1.5)
                ctx.restore()
                ctx.save()
                ctx.translate(730, 1080)
                ctx.scale(0.55, 0.55)
                ctx.push_group()
                launcher(ctx, 0, 0, 1.0, tq, elev=_ease(tq / 1.2), jacks=1.0)
                pat = ctx.pop_group()
                ctx.set_source_rgba(0.9, 0.95, 1.0, 0.9)
                ctx.mask(pat)
                ctx.restore()
                text(ctx, "ARDE PUNE", 700, 1140, 44, (1, 1, 1), font=CAPTION_FONT, bold=False)
            pc.cutout(ctx, blueprint, edge=7)
            who(ctx, 260, 2100, 1.15, tq, "pinaka_sci", pose="show" if tq < 1.0 else "point", mood="speak", flip=False, seed=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["DRDO", "ARDE", "PUNE"], t - 0.1, red=("ARDE",), size=96, seed=8)
        else:
            u = tq - b["l"]
            X, Y, S = 560, 1600, 1.05
            drive = _ease(u / 0.9)
            X = lerp(1500, 500, drive)
            jacks = _ease((tq - b["j"]) / 0.4)
            elev = _ease((tq - b["j"] - 0.35) / 0.7)
            t0 = b["f"]
            sx, sy = pc.shake(tq, last_launch(tq, t0, dt=0.3), amp=10, decay=8)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 520, 1250, lerp(1.0, 1.1, clamp((tq - b["f"]) / 2.0)), k=0.25)
            desert(ctx, tq, dusk=0.0)
            if drive < 1:
                aw.smoke(ctx, tq, X + 380, Y - 30, 400, -40, n=8, r=50, col="#E0C89A", a=0.5, fire=False)
            mz = muzzle(X, Y, S, elev)
            fired = salvo(ctx, tq, t0, mz, n=12, dt=0.3, speed=1500, s=0.75, seed=4) if elev > 0.95 else 0
            piece(ctx, lambda: launcher(ctx, X, Y, S, tq, elev=elev, jacks=jacks, fired=fired, roll=-u * 8 * (1 - drive)), X, tq,
                  s=S, w=360, h=760, feet=Y, seed=7)
            who(ctx, 130, 2020, 0.9, tq, "pinaka_gunner", pose="cheer" if fired >= 6 else ("point" if jacks > 0.5 else "attention"),
                mood="awe" if fired else "firm", flip=False, seed=8, enter=b["l"] + 0.3, side=-1)
            ctx.restore()
            pc.bits(ctx, tq, n=18, seed=9, cols=("#E8C890", "#C8A070"), fall=-40, drift=50, size=(6, 12), y0=1300, y1=1800,
                    a=0.6 * jacks)
            pc.label(ctx, 540, 330, ["1", "LAUNCHER", "12", "TUBE"], u, red=("12",), size=84, seed=9)
            pc.label(ctx, 540, 480, ["12", "IN", "44", "SEC"], t - b["f"], red=("44",), size=80, bg="#FFF2D0", seed=10)
            pc.tear_in(ctx, u, col="#2A1A10", seed=25)
        pc.grain(ctx)


class Test(Cued):
    """June 2021 at ITR Chandipur: a date slip over the coast, then the launcher fires out to sea, rockets splash
    far off, a 45 KM ring on the water; the range officer and the tracking radar follow every flight."""
    accent = SKY

    def beats(self, d):
        return {"c": self.cue("CHANDIPUR", d * 0.15), "p": self.cue("PACHCHEES", d * 0.48), "k": self.cue("PAINTAALEES", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["c"], "tick"), (b["p"], "boom"), (b["k"], "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["p"]
        X, Y, S = 340, 1520, 0.72
        mz = muzzle(X, Y, S, 0.8)
        ctx.save()
        pc.cam(ctx, lerp(540, 590, _ease(u / 2.0)), 1150, lerp(1.0, 1.1, clamp(tq / d)), k=0.2)
        coast(ctx, tq)
        pc.cutout(ctx, lambda: radar_tower(ctx, 980, 1310, 0.6, tq), edge=6)
        for k in range(25):                                         # splashes far out at sea
            g = tq - (b["p"] + 0.13 * k) - 1.1
            if 0 < g < 0.7:
                sx_ = 700 + (k * 53) % 300
                for j in range(3):
                    soft(ctx, sx_ + 14 * (j - 1), 1040 - 60 * g * (1 + j), 20, 50 * (1 - g), (1, 1, 1), 0.8 * (1 - g / 0.7))
        ring = _ease((tq - b["k"]) / 0.5)
        if ring > 0:
            ctx.save()
            ctx.translate(X, 1060)
            ctx.scale(1, 0.12)
            ctx.new_sub_path()
            ctx.arc(0, 0, 560 * ring, -math.pi / 2, math.pi / 2)
            ctx.restore()
            ctx.set_dash([24, 16])
            stroke(ctx, (1, 1, 1), 6, 0.9)
            ctx.set_dash([])
        n = salvo(ctx, tq, b["p"], mz, n=25, dt=0.13, speed=1300, grav=420, s=0.55, life=1.3, seed=6)
        piece(ctx, lambda: launcher(ctx, X, Y, S, tq, elev=0.8, jacks=1.0, fired=min(12, n)), X, tq, s=S, w=360, h=760, feet=Y, seed=9)
        who(ctx, 840, 2120, 0.95, tq, "pinaka_range", pose=("cheer" if tq > b["k"] + 0.6 else "point") if u > 0 else "behind", mood="firm", flip=True, seed=10)
        who(ctx, 560, 2160, 0.9, tq, "pinaka_eng", pose="cheer" if tq > b["k"] + 0.4 else "stand", mood="smile" if tq > b["k"] else "calm",
            flip=False, seed=11, enter=b["p"] + 0.4, side=1)
        ctx.restore()
        if u < 0.4:
            k = _ease((tq - 0.05) / 0.4) * (1 - _ease(u / 0.4) if u > 0 else 1)
            pc.cutout(ctx, lambda: slip(ctx, 540 - 1100 * (1 - k) * (u > 0), 780 - 600 * (1 - k) * (u <= 0), ("JUNE 2021", "ITR CHANDIPUR", "ENHANCED PINAKA")), edge=6)
        pc.label(ctx, 540, 330, ["CHANDIPUR", "2021"], t - b["c"], red=("2021",), size=96, seed=11)
        if tq < b["k"]:
            pc.label(ctx, 540, 480, ["25", "ROCKET"], t - b["p"], red=("25",), size=84, bg="#FFF2D0", seed=12)
        else:
            pc.label(ctx, 540, 480, ["45", "KM", "TAK"], t - b["k"], red=("45",), size=84, bg="#FFF2D0", seed=13)
        pc.grain(ctx)


class Guided(Cued):
    """Two in-service launchers fire 12 each; then the target range: the old unguided arc drifts wide (dashed) while
    the guided rocket flicks its canards and drops onto the bullseye; blast; the spotter cheers."""
    accent = GREEN

    def beats(self, d):
        return {"g": self.cue("GUIDED", d * 0.18), "l": self.cue("LAUNCHERON", d * 0.40), "n": self.cue("DHOONDHTE", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["l"], "boom"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        cut = (b["l"] + b["n"]) / 2
        if tq < cut:
            ctx.save()
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.12, clamp(tq / max(cut, 0.1))), k=0.2)
            desert(ctx, tq, dusk=0.0)
            el = lerp(0.25, 1.0, _ease((tq - b["g"]) / 0.9))
            for i, (X, sd) in enumerate(((290, 3), (790, 5))):
                S = 0.62
                Y = 1600 - 90 * i
                mz = muzzle(X, Y, S, el)
                n = salvo(ctx, tq, b["l"] + 0.12 * i, mz, n=12, dt=0.22, speed=1200, grav=250, s=0.5, life=2.0, seed=sd,
                          guided=True) if el > 0.98 else 0
                piece(ctx, lambda X=X, Y=Y, n=n: launcher(ctx, X, Y, S, tq, elev=el, jacks=1.0, fired=n), X, tq, s=S, w=360,
                      h=760, feet=Y, seed=12 + i)
            who(ctx, 560, 1960, 0.72, tq, "pinaka_driver", pose="salute" if tq > b["l"] else "attention", mood="firm", flip=True,
                seed=14)
            ctx.restore()
            pc.label(ctx, 540, 330, ["GUIDED", "PINAKA"], t - 0.05, red=("GUIDED",), size=100, seed=14)
            pc.label(ctx, 540, 480, ["2", "LAUNCHER", "12+12"], t - b["l"], red=("12+12",), size=76, bg="#FFF2D0", seed=15)
            pc.tear_in(ctx, t, col="#1A1A12", seed=26)
        else:
            u = tq - cut
            fly = clamp(u / max(b["n"] + 0.3 - cut, 0.3))
            hit = tq - (b["n"] + 0.3)
            sx, sy = pc.shake(tq, b["n"] + 0.3, amp=26, decay=4)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, lerp(540, 600, fly), lerp(1000, 1200, fly), lerp(1.0, 1.18, fly), k=0.4 * fly)
            target_range(ctx, tq, scorch=_ease(hit / 0.6))
            dash = [(lerp(-60, 1000, q), lerp(560, 1350, q) - 240 * math.sin(math.pi * q * 0.8)) for q in [i / 30 for i in range(31)]]
            ctx.set_dash([18, 14])
            line(ctx, dash, (1, 1, 1), 5, 0.7)
            ctx.set_dash([])
            if hit < 0:
                q = fly
                px, py = lerp(-40, 600, q), lerp(520, 1290, q ** 1.4)
                q2 = min(1, q + 0.03)
                ang = math.atan2(lerp(520, 1290, q2 ** 1.4) - py, lerp(-40, 600, q2) - px)
                aw.smoke(ctx, tq, px - 80 * math.cos(ang), py - 80 * math.sin(ang), -260 * math.cos(ang), -260 * math.sin(ang), n=10, r=22,
                         col="#EDE8DC", a=0.6, fire=False)
                pc.cutout(ctx, lambda: rocket(ctx, px, py, ang, s=0.8, t=tq, guided=True, canard=0.5 * math.sin(tq * 12)), edge=5)
            aw.blast(ctx, 600, 1290, clamp(hit / 1.3), s=1.0)
            if hit > 0:
                pc.bits(ctx, tq, n=28, seed=15, cols=("#3A2A1E", "#C8A070", "#FF8A2A"), fall=220, drift=60, size=(8, 18), y0=800,
                        y1=1500, a=max(0.0, 1 - hit))
            pc.cutout(ctx, lambda: sandbags(ctx, 40, 1820, n=5), edge=5)
            who(ctx, 230, 2160, 0.95, tq, "pinaka_spot", pose="cheer" if hit > 0.2 else ("point" if u > 0.3 else "attention"), mood="awe" if hit > 0 else "firm",
                flip=False, seed=16)
            ctx.restore()
            pc.pulse(ctx, hit / 0.6, a=0.45)
            pc.label(ctx, 540, 330, ["SEEDHA", "NISHAANA"], t - b["n"], red=("NISHAANA",), size=96, seed=16)
            pc.tear_in(ctx, u, col="#2A1A10", seed=27)
        pc.grain(ctx)


class Twist(Cued):
    """Night at Chandipur: a 29 DEC 2025 slip, the same launcher fires one long-range guided rocket; cut to the control
    room: the range fan grows from 45 to 120 km and the flight dot lands on the target; the scientists cheer."""
    accent = SAFFRON

    def beats(self, d):
        return {"dt": self.cue("UNTEES", d * 0.12), "dg": self.cue("DAAGA", d * 0.45), "b": self.cue("BEES", d * 0.65),
                "s": self.cue("SATEEK", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["dt"], "tick"), (b["dg"], "boom"), (b["b"], "beep"), (b["s"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        cut = b["dg"] + 0.8
        if tq < cut:
            X, Y, S = 520, 1580, 1.0
            mz = muzzle(X, Y, S, 1.0)
            sx, sy = pc.shake(tq, b["dg"], amp=16, decay=6)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 500, 1250, lerp(1.0, 1.12, clamp(tq / max(cut, 0.1))), k=0.3)
            coast(ctx, tq, night=1.0)
            g = tq - b["dg"]
            if g > 0:
                glow(ctx, X, Y - 300, 700, hexc("#FFB860"), 0.45 * max(0, 1 - g))
                x0, y0, a = mz
                px, py = x0 + 1400 * g * math.cos(a), y0 - 1400 * g * math.sin(a)
                aw.smoke(ctx, tq, px - 200 * math.cos(a), py + 200 * math.sin(a), -600 * math.cos(a), 600 * math.sin(a), n=12,
                         r=34, col="#B8B4C8", a=0.6, fire=False)
                pc.cutout(ctx, lambda: rocket(ctx, px, py, -a, s=0.95, t=tq, guided=True, lrgr=True), edge=5)
            piece(ctx, lambda: launcher(ctx, X, Y, S, tq, elev=1.0, jacks=1.0, fired=1 if g > 0 else 0), X, tq, s=S, w=360, h=760,
                  feet=Y, seed=17)
            ctx.restore()
            if tq < b["dg"]:
                k = _ease((tq - b["dt"]) / 0.4)
                if k > 0:
                    pc.cutout(ctx, lambda: slip(ctx, 560, 820 - 500 * (1 - k), ("29 DEC 2025", "LRGR-120", "SAME LAUNCHER"),
                                                head="#B8281E"), edge=6)
            pc.label(ctx, 540, 330, ["ASLI", "MOD"], t - 0.05, red=("MOD",), size=110, seed=17)
            pc.label(ctx, 540, 480, ["WAHI", "LAUNCHER"], t - b["dg"], red=("WAHI",), size=80, bg="#FFF2D0", seed=18)
        else:
            u = tq - cut
            grow = _ease((tq - b["b"]) / 0.8)
            dot = clamp(u / max(b["s"] - cut, 0.3))
            hit = tq - b["s"]
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.08, clamp(u / 2)), k=0.0)
            control_room(ctx, tq)
            pc.cutout(ctx, lambda: range_fan(ctx, tq, grow, dot, hit), edge=8)
            who(ctx, 260, 2180, 1.0, tq, "pinaka_eng", pose="cheer" if hit > 0 else ("point" if grow > 0 else "stand"), mood="smile" if hit > 0 else "calm",
                flip=False, seed=18)
            who(ctx, 820, 2180, 1.0, tq, "pinaka_sci", pose="cheer" if hit > 0.2 else ("point" if grow > 0.5 else "stand"), mood="smile" if hit > 0 else "firm",
                flip=True, seed=19)
            ctx.restore()
            pc.pulse(ctx, hit / 0.6, col=(0.2, 0.8, 0.4), a=0.35)
            pc.label(ctx, 540, 330, ["120", "KM"], t - b["b"], red=("120",), size=130, seed=19)
            pc.label(ctx, 540, 480, ["EKDAM", "SATEEK"], t - b["s"], red=("SATEEK",), size=80, bg="#FFF2D0", seed=20)
            pc.tear_in(ctx, u, col="#0A1028", seed=28)
        pc.grain(ctx)


class End(Cued):
    """Tricolour dawn: the crew by their launcher, pods half raised; takeaway slip, then the torn-paper poll card."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("AGLI", d * 0.38), "c": self.cue("LAMBI", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["q"], "tick"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 600, 1400, lerp(1.06, 1.0, _ease(tq / 1.8)), k=0.0)
        tricolour(ctx, tq)
        X, Y, S = 720, 1640, 0.9
        piece(ctx, lambda: launcher(ctx, X, Y, S, tq, elev=lerp(0.2, 0.6, _ease(tq / 2)), jacks=1.0), X, tq, s=S, w=360, h=760,
              feet=Y, seed=20)
        who(ctx, 160, 1820, 0.8, tq, "pinaka_gunner", pose="salute" if tq > 0.5 else "attention", mood="firm", flip=False, seed=21)
        who(ctx, 410, 1850, 0.84, tq, "pinaka_cdr", pose="stand" if tq < b["q"] else "point", mood="firm", flip=False, seed=22)
        who(ctx, 660, 1840, 0.8, tq, "pinaka_driver", pose="attention" if tq < b["c"] else "salute", mood="smile", flip=True, seed=23)
        pc.bits(ctx, tq, n=20, seed=24, cols=("#FF9933", "#FFFFFF", "#138808"), fall=90, drift=40, size=(8, 16), y0=500, y1=1500, a=0.8)
        ctx.restore()
        if tq < b["q"]:
            pc.label(ctx, 540, 360, ["45", "SE", "120", "KM"], t - 0.05, red=("120",), size=110, seed=21)
            pc.label(ctx, 540, 510, ["LAUNCHER", "WAHI"], t - 0.4, red=("WAHI",), size=80, bg="#FFF2D0", seed=22)
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("AGLI", "CHHALAANG?"),
                    options=("LAMBI MAAR", "ZYADA SATEEK"), y=640)
        pc.grain(ctx)
        if t > d - 0.25:
            v = clamp((t - (d - 0.25)) / 0.25)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook(), Khatra(), Salvo(), Test(), Guided(), Twist(), End()]
SCENE_CLASSES = {"hook": Hook, "khatra": Khatra, "salvo": Salvo, "test": Test, "guided": Guided, "twist": Twist, "end": End}

UPLOAD = {
    "titles": [
        "Pinaka Rocket: 44 Second Mein 12 Rocket, Ab 120 Km #shorts",
        "Pinaka ER Se LRGR-120 Tak: Wahi Launcher, Lambi Maar #shorts",
        "DRDO Pinaka Rocket System Kya Hai? 12 Rocket 44 Sec #shorts",
    ],
    "thumb_text": "AB 120 KM",
    "queries": ["pinaka rocket", "pinaka 120 km", "pinaka 12 rocket 44 second"],
    "description": (
        "Pinaka rocket system: ek launcher 44 second mein 12 rocket, aur ab wahi launcher 120 km tak - DRDO (ARDE Pune) "
        "ka desi multi-barrel rocket system.\n\n"
        "June 2021 mein ITR Chandipur par Enhanced Pinaka (Pinaka-ER) ke 25 rocket ek ke baad ek dage gaye, 45 km tak "
        "ke lakshyon par (PIB). November 2024 mein Guided Pinaka ke PSQR trials poore hue: do in-service launcher se "
        "12-12 rocket (PIB). 29 December 2025 ko Pinaka Long Range Guided Rocket (LRGR-120) ki pehli udaan apni poori "
        "120 km range tak hui, ek in-service Pinaka launcher se, aur nishana 'textbook precision' se laga (Ministry of "
        "Defence).\n\n"
        "Sources: DRDO / MoD (Pinaka, ARDE Pune, 12 rockets in 44 s); PIB / MoD (25 Jun 2021, Enhanced Pinaka); "
        "PIB / MoD (14 Nov 2024, Guided Pinaka); MoD via DD News / AIR (29 Dec 2025, LRGR-120).\n\n"
        "Aapke hisaab se Pinaka ki agli chhalaang kya ho: aur lambi maar, ya aur zyada sateekta? Comment mein likhiye."
    ),
    "tags": ["pinaka rocket", "pinaka er", "pinaka lrgr 120", "guided pinaka", "drdo", "indian army", "reality shift",
             "indian defence"],
    "hashtags": ["#Shorts", "#Pinaka", "#DRDO"],
    "pinned_comment": "Launcher wahi, maar 45 se 120 km. Pinaka ki agli chhalaang kya ho: aur lambi maar, ya aur zyada sateekta?",
}


def thumbnail(ctx):
    tq = 0.9
    ctx.save()
    pc.cam(ctx, 445, 1200, 1.16, k=0.6, ay=1270)
    desert(ctx, tq, dusk=1.0)
    X, Y, S = 470, 1560, 1.2
    mz = muzzle(X, Y, S, 1.0)
    fired = salvo(ctx, tq, -0.25, mz, n=12, dt=0.2, speed=1550, s=0.9, seed=2)
    piece(ctx, lambda: launcher(ctx, X, Y, S, tq, elev=1.0, jacks=1.0, fired=fired), X, tq, s=S, w=360, h=760, feet=Y, seed=1)
    ctx.restore()

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.75)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    big("AB", 215, 150, (1.0, 1.0, 1.0), 16)
    big("120 KM", 400, 190, hexc("#FFD166"), 20)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.pinaka_er_rocket")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
