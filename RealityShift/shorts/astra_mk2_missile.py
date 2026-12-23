"""Reality Shift Short - "Astra: Nazar Se Pare Ka Vaar" (~56 s, 9 scenes). PAPER CUT-OUT.

Slot: Sat 26 Dec 2026 (Reality Shift Defence Tech). Rebuilt 23 Dec 2026 to the rudram_2_missile.py standard: real set
pieces per scene (sky, old dogfight hills, radar map, Goa coast, seeker lab, Odisha sea range, ITR control room, airbase
apron), the Su-30MKI (shorts/su30.py flanker_side), a paper LCA Tejas, Astra drawn with wings/fins/plume, motion in
every scene, no subtitles, torn-paper labels only.

  1. hook    - Su-30MKI in the clouds, Astra under the belly; it drops, lights and streaks off at a far red lock box
  2. khatra  - Old close dogfight over dusk hills, tracers; cut to the pilot in the cockpit, red warning
  3. bvr     - Paper radar map: small NAZAR circle, big radar cone; the far blip is locked and Astra's path draws out
  4. goa     - 23 Aug 2023 slip on the Goa coast; the Tejas test pilot; Tejas releases Astra over the sea
  5. seeker  - DRDO lab: the Astra nose opens, the RF seeker dish swings and sends waves; two scientists react
  6. test    - 11 Jul 2025 off Odisha: Su-30MKI fires two Astras, two high-speed target drones go down
  7. range   - ITR control room: two converging tracks; then a torn card with industry chits, HAL and 50+
  8. aage    - Tejas + Su-30 sweep a clean sky; then a blueprint card: Astra Mk1 vs a longer Mk2 (reported)
  9. end     - Airbase apron at dawn: pilots and an air officer; torn-paper poll card

Facts (see SOURCES): PIB/MoD 23 Aug 2023: LCA Tejas (LSP-7) test-fired Astra, an indigenous Beyond Visual Range Air-to-
Air Missile, off the Goa coast; all test objectives met. MoD 11 Jul 2025: DRDO + IAF flight-tested Astra with an
indigenous radio-frequency (RF) seeker designed and developed by DRDO from a Su-30MKI off Odisha; two launches against
high-speed unmanned aerial targets at different ranges, both intercepted and destroyed with pin-point accuracy; tracked
by ITR Chandipur range instruments; more than 50 Indian industries incl. HAL took part; Astra range > 100 km. Astra Mk2's
longer range is a media report, said as "bataayi jaati hai".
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
from shorts.su30 import CAMO as FLANKER, flanker_side

TOPIC = "ASTRA BVRAAM DRDO AIR TO AIR MISSILE SUKHOI TEJAS"
OUTPUTS = {"edge": "astra_mk2_missile_short.mp4", "files": "astra_mk2_missile_short.mp4"}
LEGO = {"header": "paper", "caption": "paper_off", "transition": "tear", "palette": "amber", "ending": "paperpoll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 128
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
    "PIB / Ministry of Defence press release, 23 August 2023: LCA Tejas (LSP-7) successfully test-fired the indigenous "
    "Astra Beyond Visual Range Air-to-Air Missile off the coast of Goa; all test objectives were met.",
    "Ministry of Defence / PIB, 11 July 2025: DRDO and the IAF flight-tested Astra BVRAAM with an indigenous radio "
    "frequency (RF) seeker, designed and developed by DRDO, from a Su-30 Mk-I off the coast of Odisha; two launches "
    "against high-speed unmanned aerial targets at different ranges, both intercepted and destroyed with pin-point "
    "accuracy; validated by range tracking instruments of ITR Chandipur; more than 50 Indian industries including HAL "
    "contributed; Astra has a range of more than 100 km.",
    "Astra Mk2 (longer-range version, in development): its range figures come from media reports, not an official "
    "release, so the narration says 'bataayi jaati hai'.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Su-30MKI in the clouds; Astra drops, lights and streaks at a far red lock box",
       [("सौ किलोमीटर दूर दुश्मन जेट।", "SAU KILOMETER DOOR DUSHMAN JET."),
        ("पायलट की आंख उसे देख नहीं सकती...", "PILOT KI AANKH USE DEKH NAHI SAKTI..."),
        ("फिर भी मिसाइल छूट चुकी है—", "PHIR BHI MISSILE CHHOOT CHUKI HAI—"),
        ("अस्त्र।", "ASTRA.")], "hook", RED),
    _s("khatra", "Old close dogfight over dusk hills; the pilot in the cockpit, red warning",
       [("पहले हवाई लड़ाई में पायलट को", "PEHLE HAWAI LADAAI MEIN PILOT KO"),
        ("दुश्मन के पास जाना पड़ता था,", "DUSHMAN KE PAAS JAANA PADTA THA,"),
        ("आंखों से देखकर निशाना लगाने।", "AANKHON SE DEKHKAR NISHAANA LAGAANE."),
        ("यानी खुद भी निशाने पर।", "YAANI KHUD BHI NISHAANE PAR.")], "build", RED),
    _s("bvr", "Radar map: small eye circle, big radar cone, far blip locked, Astra path drawn",
       [("बियॉन्ड विजुअल रेंज, यानी नजर से परे।", "BEYOND VISUAL RANGE, YAANI NAZAR SE PARE."),
        ("विमान का रडार दुश्मन को पकड़ता है,", "VIMAAN KA RADAR DUSHMAN KO PAKADTA HAI,"),
        ("और अस्त्र वहीं से छूट जाती है।", "AUR ASTRA WAHIN SE CHHOOT JAATI HAI.")], "tell", SKY),
    _s("goa", "Goa coast date slip; the Tejas test pilot; Tejas releases Astra over the sea",
       [("तेईस अगस्त, दो हजार तेईस।", "TEIS AUGUST, DO HAZAAR TEIS."),
        ("गोवा के तट पर, हल्के लड़ाकू विमान तेजस से", "GOA KE TAT PAR, HALKE LADAAKU VIMAAN TEJAS SE"),
        ("अस्त्र दागी गई— और परीक्षण सफल रहा।", "ASTRA DAAGI GAYI— AUR PAREEKSHAN SAFAL RAHA.")], "tell", SKY),
    _s("seeker", "DRDO lab: Astra nose opens, RF seeker dish swings; scientists react",
       [("पर असली सवाल था मिसाइल की आंख—", "PAR ASLI SAWAAL THA MISSILE KI AANKH—"),
        ("आखिरी पलों में निशाना ढूंढने वाला", "AAKHIRI PALON MEIN NISHAANA DHOONDHNE WAALA"),
        ("रेडियो फ्रीक्वेंसी सीकर।", "RADIO FREQUENCY SEEKER."),
        ("अब वो भी डीआरडीओ ने खुद बनाया।", "AB WO BHI DRDO NE KHUD BANAAYA.")], "punch", GOLD),
    _s("test", "Off Odisha: Su-30MKI fires two Astras; two target drones go down",
       [("ग्यारह जुलाई, दो हजार पच्चीस, ओडिशा तट।", "GYAARAH JULY, DO HAZAAR PACHCHEES, ODISHA TAT."),
        ("सुखोई तीस से दो अस्त्र,", "SUKHOI TEES SE DO ASTRA,"),
        ("तेज रफ्तार मानवरहित लक्ष्यों पर।", "TEZ RAFTAAR MAANAVRAHIT LAKSHYON PAR."),
        ("दोनों, सटीक निशाने से गिरे।", "DONON, SATEEK NISHAANE SE GIRE.")], "punch", RED),
    _s("range", "ITR control room: converging tracks; industry chits, HAL, 50+",
       [("चांदीपुर रेंज ने हर उड़ान ट्रैक की।", "CHANDIPUR RANGE NE HAR UDAAN TRACK KI."),
        ("और इसे बनाने में, एचएएल समेत", "AUR ISE BANAANE MEIN, HAL SAMET"),
        ("पचास से ज्यादा भारतीय उद्योग जुड़े।", "PACHAAS SE ZYADA BHARATIYA UDYOG JUDE.")], "tell", GREEN),
    _s("aage", "Tejas + Su-30 sweep the sky; blueprint card Mk1 vs Mk2 (reported)",
       [("मतलब— अब पास जाने की मजबूरी नहीं।", "MATLAB— AB PAAS JAANE KI MAJBOORI NAHI."),
        ("अगला कदम, अस्त्र मार्क दो,", "AGLA KADAM, ASTRA MARK DO,"),
        ("जिसकी मार और लंबी बताई जाती है।", "JISKI MAAR AUR LAMBI BATAAYI JAATI HAI.")], "low", SAFFRON),
    _s("end", "Airbase apron at dawn: pilots and an air officer; poll card",
       [("अस्त्र की सबसे ज्यादा जरूरत किस विमान को है—", "ASTRA KI SABSE ZYADA ZAROORAT KIS VIMAAN KO HAI—"),
        ("सुखोई तीस या तेजस?", "SUKHOI TEES YA TEJAS?")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "ASTRA": GOLD, "TEJAS": SKY, "SUKHOI": SKY, "RADAR": RED, "DRDO": SAFFRON, "SEEKER": GOLD, "AANKH": RED,
    "NAZAR": RED, "SAFAL": GREEN, "SATEEK": GREEN, "UDYOG": SAFFRON,
}

# ============================================================ cast + framing
FG = 1660
fg.WHO.setdefault("astra_pilot", {"skin": fg.TAN, "cloth": (hexc("#8A9888"), hexc("#56645A"), hexc("#222A24")),
                                  "hat": "hair", "hair": "#17131C", "tache": "#17131C", "age": 0.3, "iris": "#3A2414",
                                  "medals": 0})
fg.WHO.setdefault("astra_tpilot", {"skin": fg.FAIR, "cloth": (hexc("#C89A5A"), hexc("#8E6430"), hexc("#3E2A12")),
                                   "hat": "hair", "hair": "#2A1E18", "age": 0.42, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("astra_ctrl", {"skin": fg.DEEP, "cloth": (hexc("#7E9AC0"), hexc("#4E6A90"), hexc("#1E2A40")),
                                 "hat": "hair", "hair": "#1E1818", "tache": "#1E1818", "age": 0.38, "iris": "#3A2414",
                                 "medals": 1})
fg.WHO.setdefault("astra_sci", {"skin": fg.DEEP, "cloth": fg.COAT, "hat": "hair", "hair": "#C8C4BC", "tache": "#C8C4BC",
                                "age": 0.7, "iris": "#3A2212", "glasses": True, "medals": 0})
fg.WHO.setdefault("astra_eng", {"skin": fg.TAN, "cloth": fg.COAT, "hat": "bun", "hair": "#1A1418", "age": 0.1,
                                "iris": "#3A2212", "woman": True, "glasses": False, "medals": 0})
fg.WHO.setdefault("astra_range", {"skin": fg.TAN, "cloth": (hexc("#E8E0C8"), hexc("#B8AE90"), hexc("#5A5440")),
                                  "hat": "hair", "hair": "#2A2420", "beard": "#2A2420", "tache": "#2A2420", "age": 0.5,
                                  "iris": "#3A2414", "glasses": True, "medals": 0})
fg.WHO.setdefault("astra_chief", {"skin": fg.TAN, "cloth": (hexc("#9AB0CC"), hexc("#6A80A0"), hexc("#2A3448")),
                                  "hat": "peaked", "hatc": (hexc("#5A6E90"), hexc("#34445E"), hexc("#141C2A")),
                                  "band": "#151A28", "hair": "#8A857E", "tache": "#8A857E", "age": 0.62,
                                  "rank": True, "iris": "#3A2414", "medals": 3})


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


def helmet_front(ctx):
    return lambda: aw.helmet(ctx, mask=True)


# ============================================================ hardware (paper)
def astra(ctx, x, y, s, ang=0.0, burn=0.0, t=0.0, mk2=False, name=True):
    """Astra BVRAAM: long slim white body, grey radome, four long mid strakes, cruciform tail fins; nose to +x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    L = 300 if mk2 else 240                      # Mk2 drawn longer (dual-pulse motor section)
    if burn > 0:
        for k, (c, a) in enumerate(((hexc("#FF6A2B"), 0.7), (hexc("#FFD27A"), 0.9), ((1, 1, 0.95), 1.0))):
            f = burn * (1 + 0.22 * math.sin(t * 40 + k)) * (1 - 0.28 * k)
            ctx.move_to(-L, -13)
            ctx.line_to(-L - 230 * f, 0)
            ctx.line_to(-L, 13)
            ctx.close_path()
            rgba(ctx, c, a)
            ctx.fill()
    form(ctx, [(-L, -14), (170, -14), (225, -7), (250, 0), (225, 7), (170, 14), (-L, 14)], hexc("#F6F6F2"),
         hexc("#9AA0A8"), (0, -14), (0, 14), k=0.06, w=1.4, blobs=[(0, -8, 160, 3, (1, 1, 1), 0.8)])
    form(ctx, [(170, -14), (225, -7), (250, 0), (225, 7), (170, 14)], hexc("#8A929C"), hexc("#3A4048"), (170, -14),
         (250, 14), w=1.0)
    for d in (-1, 1):
        form(ctx, [(-120, d * 14), (90, d * 14), (70, d * 34), (-110, d * 34)], hexc("#D8DCE0"), hexc("#7A808A"),
             (-120, 0), (90, 0), w=1.0)
        form(ctx, [(-L, d * 14), (-L + 50, d * 14), (-L + 24, d * 56), (-L, d * 56)], hexc("#D8DCE0"), hexc("#7A808A"),
             (-L, 0), (-L + 50, 0), w=1.0)
    for bx in (130, -L + 70):
        ctx.rectangle(bx, -14, 8, 28)
        rgba(ctx, hexc("#E89A2A"))
        ctx.fill()
    if name:
        text(ctx, "ASTRA MK2" if mk2 else "ASTRA", -30, 2, 16, hexc("#3A3A44"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def tejas(ctx, x, y, L, ang=0.0, t=0.0, burner=0.0, astra_on=False):
    """LCA Tejas side view: compound-delta wing (seen edge-on, a low triangle), one tall fin, bubble canopy,
    side intake with the roundel, tricolour fin flash; nose to +x. Coordinates in a 600-long body."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(L / 600, L / 600)
    if burner > 0:
        for k, (c, a) in enumerate(((hexc("#FF6A2B"), 0.6), ((1, 0.85, 0.4), 0.8), ((1, 1, 0.9), 0.9))):
            f = burner * (1 + 0.2 * math.sin(t * 50 + k)) * (1 - 0.3 * k)
            ctx.move_to(-290, -12)
            ctx.line_to(-290 - 160 * f, 0)
            ctx.line_to(-290, 12)
            ctx.close_path()
            rgba(ctx, c, a)
            ctx.fill()
    body, dark = hexc("#A8B2BC"), hexc("#4E5862")
    form(ctx, [(-250, -24), (-275, -150), (-225, -150), (-170, -28)], mix(body, dark, 0.15), dark, (-260, -150),
         (-170, -24), k=0.05, w=1.2)                                                       # fin
    for k, cc in enumerate((SAFFRON, (1, 1, 1), hexc("#138808"))):                         # fin flash
        ctx.rectangle(-262 + 4 * k, -130 + 20 * k, 40, 18)
        rgba(ctx, cc)
        ctx.fill()
    form(ctx, [(-292, -14), (-262, -28), (110, -32), (200, -26), (262, -12), (305, 0), (262, 10), (150, 22),
               (-250, 24), (-292, 12)], body, dark, (0, -32), (0, 24), k=0.08, w=1.4,
         blobs=[(20, -20, 200, 5, (1, 1, 1), 0.5)])
    form(ctx, [(-262, 20), (60, 18), (-150, 64), (-270, 60)], mix(body, dark, 0.45), dark, (-260, 18), (60, 64),
         k=0.04, w=1.2)                                                                    # delta wing
    form(ctx, [(30, 10), (130, 8), (130, 30), (40, 30)], mix(body, dark, 0.6), dark, (30, 8), (130, 30), k=0.05,
         w=1.0)                                                                            # intake
    for k, cc in enumerate((SAFFRON, (1, 1, 1), hexc("#138808"))):
        circle(ctx, 0, 6, 17 - k * 5.5, cc)
    ctx.move_to(240, -16)                                                                  # canopy
    ctx.curve_to(210, -56, 140, -60, 110, -30)
    ctx.close_path()
    rgba(ctx, hexc("#2C6DB5"))
    ctx.fill()
    line(ctx, [(175, -52), (170, -30)], hexc("#1E2A34"), 3)
    line(ctx, [(305, 0), (345, -2)], hexc("#3A4048"), 4)                                    # pitot
    rrect(ctx, -300, -14, 14, 28, 4)
    rgba(ctx, hexc("#3A3F46"))
    ctx.fill()
    if astra_on:
        astra(ctx, -40, 40, 0.42, name=False)
    ctx.restore()


def bandit(ctx, x, y, L, ang=0.0, t=0.0, burner=0.0):
    """Generic enemy fighter (no nation): dark slate, twin fins, sharp nose; nose to -x (it faces the hero)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(-L / 600, L / 600)
    if burner > 0:
        ctx.move_to(-290, -12)
        ctx.line_to(-290 - 140 * burner * (1 + 0.2 * math.sin(t * 50)), 0)
        ctx.line_to(-290, 12)
        ctx.close_path()
        rgba(ctx, hexc("#FF8A3A"), 0.8)
        ctx.fill()
    body, dark = hexc("#5A5E68"), hexc("#1E2026")
    for dx in (14, 0):
        form(ctx, [(-230 + dx, -22), (-268 + dx, -130), (-232 + dx, -130), (-160 + dx, -26)],
             mix(body, dark, 0.3 if dx else 0.0), dark, (-260, -130), (-160, -22), k=0.05, w=1.2)
    form(ctx, [(-290, -16), (120, -28), (230, -16), (310, 0), (230, 12), (100, 22), (-290, 18)], body, dark, (0, -28),
         (0, 22), k=0.08, w=1.4)
    form(ctx, [(-240, 18), (40, 16), (-170, 58)], mix(body, dark, 0.5), dark, (-240, 16), (40, 58), k=0.04, w=1.0)
    ctx.move_to(220, -14)
    ctx.curve_to(190, -46, 130, -48, 100, -24)
    ctx.close_path()
    rgba(ctx, hexc("#6A2A2A"))
    ctx.fill()
    ctx.restore()


def drone(ctx, x, y, s, ang=0.0, t=0.0):
    """High-speed target drone: orange body, straight wings, twin tail, little jet glow."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    soft(ctx, 120, 0, 40, 16, hexc("#FFB060"), 0.6 + 0.3 * math.sin(t * 30))
    form(ctx, [(-110, -16), (70, -16), (100, -6), (100, 6), (70, 16), (-110, 16), (-130, 0)], hexc("#FF8A2A"),
         hexc("#A8480E"), (0, -16), (0, 16), k=0.1, w=1.2)
    form(ctx, [(-40, 6), (10, 6), (-10, 60), (-30, 60)], hexc("#E86A1A"), hexc("#8A3A0E"), (-40, 6), (10, 60), w=1.0)
    form(ctx, [(70, -12), (100, -12), (110, -50), (92, -50)], hexc("#E86A1A"), hexc("#8A3A0E"), (70, -50), (110, -12),
         w=1.0)
    line(ctx, [(-130, 0), (-150, 0)], hexc("#2A2A2A"), 4)
    ctx.restore()


def seeker(ctx, x, y, r, t, swing=1.0, glowk=0.0):
    """RF seeker head: gimballed flat-plate antenna in a ring, swinging side to side."""
    ctx.save()
    ctx.translate(x, y)
    circle(ctx, 0, 0, r * 1.18, hexc("#3A4048"))
    circle(ctx, 0, 0, r * 1.08, hexc("#6A7480"))
    sq = 0.55 + 0.45 * abs(math.cos(t * 1.8 * swing))
    ctx.save()
    ctx.scale(sq, 1)
    circle(ctx, 0, 0, r, hexc("#C8A86A"))
    for k in range(-3, 4):
        line(ctx, [(k * r * 0.26, -r * 0.92 * math.sqrt(max(0.0, 1 - (k * 0.26) ** 2))),
                   (k * r * 0.26, r * 0.92 * math.sqrt(max(0.0, 1 - (k * 0.26) ** 2)))], hexc("#7A5A2A"), 4)
    for k in range(-2, 3):
        line(ctx, [(-r * 0.8, k * r * 0.3), (r * 0.8, k * r * 0.3)], hexc("#8A6A3A"), 2, 0.8)
    ctx.restore()
    circle(ctx, 0, 0, r * 0.12, hexc("#2A2A2A"))
    if glowk > 0:
        glow(ctx, 0, 0, r * 1.4, hexc("#FFD27A"), 0.35 * glowk)
    ctx.restore()


def palm(ctx, x, y, h, t, seed=0):
    r = random.Random(seed)
    lean = r.uniform(-0.25, 0.25)
    top = (x + h * math.sin(lean), y - h)
    ctx.move_to(x - 12, y)
    ctx.curve_to(x - 8, y - h * 0.5, top[0] - 8, top[1] + 40, top[0] - 4, top[1])
    ctx.line_to(top[0] + 6, top[1])
    ctx.curve_to(top[0] + 8, top[1] + 40, x + 10, y - h * 0.5, x + 14, y)
    ctx.close_path()
    rgba(ctx, hexc("#6A4A2A"))
    ctx.fill()
    for k in range(7):
        a = -math.pi + k * math.pi / 6 + 0.06 * math.sin(t * 2 + k + seed)
        ex, ey = top[0] + 170 * math.cos(a), top[1] + 70 * math.sin(a) + 60
        ctx.move_to(*top)
        ctx.curve_to(top[0] + 90 * math.cos(a), top[1] - 50, ex - 20 * math.cos(a), ey - 50, ex, ey)
        ctx.curve_to(ex - 30 * math.cos(a), ey - 20, top[0] + 60 * math.cos(a), top[1] - 10, *top)
        rgba(ctx, hexc("#2E7A3A") if k % 2 else hexc("#3E9A48"))
        ctx.fill()


def slip(ctx, x, y, top, mid, low, rot=-0.04):
    """Torn-paper date card (header strip + two lines)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.rectangle(-270, -150, 540, 300)
    ctx.set_source_rgb(*hexc("#FFF8EA"))
    ctx.fill()
    ctx.rectangle(-270, -150, 540, 80)
    ctx.set_source_rgb(*hexc("#1F5FAF"))
    ctx.fill()
    text(ctx, top, 0, -110, 52, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, mid, 0, 0, 72, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    text(ctx, low, 0, 80, 46, hexc("#5A4A3A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def reticle(ctx, x, y, r, t, col=RED, a=1.0):
    """Red lock box: four corner brackets that breathe."""
    rr = r * (1 + 0.06 * math.sin(t * 9))
    for sx in (-1, 1):
        for sy in (-1, 1):
            line(ctx, [(x + sx * rr, y + sy * rr * 0.4), (x + sx * rr, y + sy * rr), (x + sx * rr * 0.4, y + sy * rr)],
                 col, 8, a)


# ============================================================ paper worlds
def paper_sky(ctx, cols, seed=1, top=120, span=1000):
    pc.paper_sky(ctx, tuple(hexc(c) for c in cols), seed=seed, top=top, span=span)


def clouds(ctx, tq, speed=0.0, y0=600, y1=1500, n=7, seed=31, a=0.9, col="#F6F6F2"):
    r = random.Random(seed)
    for k in range(n):
        y = lerp(y0, y1, k / max(1, n - 1)) + r.uniform(-60, 60)
        x = ((r.uniform(0, 1600) - tq * speed * (0.6 + 0.8 * r.random())) % 2000) - 400
        rad = r.uniform(70, 140)
        for j in range(4):
            pc.disc(ctx, x + j * rad * 0.8, y - (j % 2) * rad * 0.4, rad, col, a=a, lift=6)


def high_sky(ctx, tq, speed=400):
    """Hook / aage: deep blue stratosphere bands, a pale sun and a cloud deck far below."""
    paper_sky(ctx, ("#1E3A78", "#2E5AA0", "#4A82C4", "#8ABCE6"), seed=3, top=100, span=1100)
    pc.disc(ctx, 880, 330, 70, "#FFF2C8", a=0.9)
    clouds(ctx, tq, speed=speed, y0=1350, y1=1800, n=7, seed=5, a=0.95)


def dusk_hills(ctx, tq):
    """Khatra: an old low-level fight - orange dusk, big sun, three torn ridges."""
    paper_sky(ctx, ("#F6C27A", "#EE9A5A", "#D06A4A", "#8A3E4A"), seed=13, top=100, span=900)
    pc.disc(ctx, 300, 900, 150, "#FFE08A", a=0.95)
    for k, (y, c) in enumerate(((1180, "#5A3A4A"), (1380, "#432C3A"), (1600, "#2E1E2A"))):
        pc.torn_layer(ctx, y, hexc(c), seed=14 + k, amp=60 - 12 * k, wave=0.008, jag=6, shadow=0.35)


def radar_map(ctx, tq):
    """Bvr: a dark navy paper map with a grid, coastline scrap and range-ring arcs."""
    ctx.set_source_rgb(*hexc("#0E1E34"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(-2, 16):
        line(ctx, [(k * 90, -200), (k * 90, H + 200)], hexc("#1E3654"), 2)
        line(ctx, [(-200, k * 130), (W + 200, k * 130)], hexc("#1E3654"), 2)
    pc.torn_layer(ctx, 1500, hexc("#1A2E22"), seed=33, amp=40, wave=0.01, jag=6, shadow=0.4)


def goa_coast(ctx, tq):
    """Goa: bright day sky, Arabian Sea bands, a sand strip with palms in front."""
    paper_sky(ctx, ("#BFE6FF", "#9AD2F6", "#78BCEA", "#58A2D8"), seed=41, top=100, span=900)
    clouds(ctx, tq, speed=40, y0=420, y1=700, n=3, seed=42, a=0.9)
    for k, (y, c) in enumerate(((1080, "#2E86B8"), (1180, "#2678A8"), (1300, "#1E6898"))):
        pc.torn_layer(ctx, y + 5 * math.sin(tq * 2 + k), hexc(c), seed=43 + k + int(tq * 4) % 3, amp=8, wave=0.02,
                      jag=3, shadow=0.2)
    pc.torn_layer(ctx, 1560, hexc("#E8C88A"), seed=47, amp=14, jag=4, shadow=0.35)


def lab(ctx, tq):
    """Seeker: pale-green DRDO lab wall, a tool board, a long bench."""
    ctx.set_source_rgb(*hexc("#CFE0D4"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(6):
        ctx.rectangle(-200 + 260 * k, 560, 200, 300)
        ctx.set_source_rgb(*hexc("#B8CCBF"))
        ctx.fill()
    pc.torn_layer(ctx, 1360, hexc("#7A8A80"), seed=52, amp=6, jag=3, shadow=0.35)
    pc.torn_layer(ctx, 1480, hexc("#4A5850"), seed=53, amp=4, jag=2, shadow=0.4)


def odisha_sea(ctx, tq):
    """Test: noon sea range off Odisha - hazy white-blue sky, a steel sea, a tracking ship far off."""
    paper_sky(ctx, ("#DDEEFA", "#C2DFF4", "#A6CCEA", "#8AB6DC"), seed=61, top=100, span=1100)
    for k, (y, c) in enumerate(((1380, "#4A6E92"), (1500, "#3E6084"), (1660, "#325274"))):
        pc.torn_layer(ctx, y + 4 * math.sin(tq * 2 + k), hexc(c), seed=62 + k, amp=6, wave=0.02, jag=3, shadow=0.2)
    ctx.save()
    ctx.translate(850, 1395)
    ctx.scale(0.5, 0.5)
    form(ctx, [(-220, 0), (240, 0), (200, 50), (-190, 50)], hexc("#5A6A7A"), hexc("#1E2834"), (0, 0), (0, 50), w=1.2)
    form(ctx, [(-80, 0), (-60, -70), (60, -70), (80, 0)], hexc("#7A8A9A"), hexc("#2E3A48"), (0, -70), (0, 0), w=1.0)
    line(ctx, [(0, -70), (0, -150)], hexc("#2E3A48"), 6)
    ctx.restore()


def control_room(ctx, tq):
    ctx.set_source_rgb(*hexc("#26303C"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(4):
        ctx.rectangle(-100 + 330 * k, 540, 300, 18)
        ctx.set_source_rgb(*hexc("#3A4656"))
        ctx.fill()
    pc.torn_layer(ctx, 1320, hexc("#3A4450"), seed=72, amp=6, jag=3, shadow=0.4)


def apron(ctx, tq):
    """End: airbase apron at dawn - saffron-white-green paper sky, a curved hangar, the concrete."""
    paper_sky(ctx, ("#FF9933", "#FFC88A", "#FFF2DC", "#BFE0B0"), seed=81, top=100, span=1000)
    pc.rays(ctx, 540, 1150, 20, 1500, "#FFD27A", "#FFF2D0", rot=tq * 0.1, a=0.25)
    ctx.move_to(-100, 1250)
    ctx.curve_to(100, 900, 500, 900, 700, 1250)
    ctx.close_path()
    rgba(ctx, hexc("#8A96A0"))
    ctx.fill()
    ctx.rectangle(80, 1080, 440, 170)
    rgba(ctx, hexc("#2A3038"))
    ctx.fill()
    pc.torn_layer(ctx, 1250, hexc("#A8A8A0"), seed=82, amp=8, jag=3, shadow=0.35)
    for k in range(5):
        line(ctx, [(-100 + 300 * k, 1450), (60 + 300 * k, 1450)], hexc("#F2E2A0"), 10, 0.9)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: the Su-30MKI big in a deep sky with Astra under the belly and a far red lock box; on CHHOOT the
    missile drops, lights and streaks off; on ASTRA the camera rides with it through the clouds."""
    accent = RED

    def beats(self, d):
        return {"c": self.cue("CHHOOT", d * 0.30), "a": self.cue("ASTRA", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "whoosh"), (b["c"], "boom"), (b["a"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        rel = tq - b["c"]
        sx, sy = pc.shake(tq, b["c"], amp=16)
        ctx.save()
        ctx.translate(sx, sy)
        if tq < b["a"]:
            pc.cam(ctx, 540, 900, lerp(1.15, 1.0, _ease(tq / max(b["a"], 0.1))), k=0.3)
            high_sky(ctx, tq, speed=600)
            reticle(ctx, 900, 520, 50, tq)
            pc.cutout(ctx, lambda: bandit(ctx, 900, 520, 110, 0.0, tq), edge=4)
            jx, jy = 440 + 30 * math.sin(tq), 980
            pc.cutout(ctx, lambda: flanker_side(ctx, jx, jy, 620, -0.05, tq, burner=0.6, c=FLANKER), edge=6)
            if rel < 0:
                pc.cutout(ctx, lambda: astra(ctx, jx + 40, jy + 70, 0.75, ang=-0.05), edge=5)
            else:
                e = 1 - math.exp(-0.9 * max(0.0, rel - 0.25))      # streaks off toward the far lock box
                y0 = jy + 70 + 50 * min(rel, 0.25) / 0.25
                mx, my, ms = lerp(jx + 60, 860, e), lerp(y0, 560, e), lerp(0.75, 0.2, e)
                if rel > 0.25:
                    line(ctx, [(jx + 60, y0), (lerp(jx + 60, mx, 0.5), lerp(y0, my, 0.5) + 30), (mx - 230 * ms, my)],
                         hexc("#FFFFFF"), 18, 0.5)
                pc.cutout(ctx, lambda: astra(ctx, mx, my, ms, ang=-0.45 * e, burn=_ease((rel - 0.2) / 0.2), t=tq),
                          edge=5)
        else:
            u = tq - b["a"]
            pc.cam(ctx, 540, 960, lerp(1.2, 1.0, _ease(u / 0.6)), k=0.0)
            paper_sky(ctx, ("#2E5AA0", "#3E6EB4", "#5A8ACA", "#8ABCE6"), seed=4, top=100, span=1100)
            clouds(ctx, tq, speed=2600, y0=500, y1=1700, n=9, seed=6, a=0.9)
            for k in range(12):
                y = 760 + 36 * k
                x0 = ((k * 173 - tq * 3200) % 1600) - 300
                line(ctx, [(x0, y), (x0 + 240, y)], (1, 1, 1), 4, 0.6)
            pc.bits(ctx, tq, n=18, seed=3, cols=("#FFFFFF", "#DDEBFA"), fall=-900, drift=20, size=(6, 12), y0=500,
                    y1=1700, a=0.8)
            pc.cutout(ctx, lambda: astra(ctx, 560 + 6 * math.sin(tq * 20), 980, 1.55, burn=1.0, t=tq), edge=7)
        ctx.restore()
        pc.pulse(ctx, rel / 0.6, a=0.45)
        pc.label(ctx, 540, 330, ["100", "KM", "DOOR"], t - 0.05, red=("100",), size=110, seed=1)
        pc.label(ctx, 540, 470, ["ASTRA"], t - b["a"], red=("ASTRA",), size=90, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Khatra(Cued):
    """An old close fight over dusk hills: the Su-30 chases a bandit that turns, tracers fly; on KHUD cut to the
    pilot in the cockpit, red warning light, the bandit's nose filling the mirror."""
    accent = RED

    def beats(self, d):
        return {"a": self.cue("AANKHON", d * 0.30), "k": self.cue("KHUD", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["a"], "tick"), (b["k"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["k"]:
            u = clamp(tq / max(b["k"], 0.1))
            ctx.save()
            pc.cam(ctx, 540, 900, lerp(1.0, 1.15, u), k=0.3)
            dusk_hills(ctx, tq)
            a0 = tq * 1.4
            ex, ey = 640 + 150 * math.cos(a0), 760 + 110 * math.sin(a0)
            hx, hy = ex - 300, ey + 200 - 60 * math.sin(a0)
            pc.cutout(ctx, lambda: bandit(ctx, ex, ey, 360, -0.25 * math.sin(a0), tq, burner=0.5), edge=5)
            pc.cutout(ctx, lambda: flanker_side(ctx, hx, hy, 460, -0.35 + 0.2 * math.sin(a0), tq, burner=0.5, c=FLANKER),
                      edge=5)
            if tq > b["a"]:
                aw.tracers(ctx, tq, hx + 220, hy - 60, ex - 60, ey, n=8, spread=50)
                pc.bits(ctx, tq, n=14, seed=9, cols=("#FFD27A", "#FF8A3A"), fall=160, drift=40, size=(5, 10), y0=600,
                        y1=1300, a=0.8)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BILKUL", "PAAS"], t - 0.1, red=("PAAS",), size=100, seed=3)
            pc.label(ctx, 540, 470, ["AANKHON", "SE", "NISHAANA"], t - b["a"], red=("AANKHON",), size=66, bg="#FFF2D0",
                     seed=4)
        else:
            u = tq - b["k"]
            sx, sy = pc.shake(tq, b["k"], amp=14, decay=4)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.1, clamp(u / 2)), k=0.0)
            paper_sky(ctx, ("#E89A5A", "#C86A4A", "#8A3E4A", "#4A2234"), seed=15, top=100, span=900)
            pc.cutout(ctx, lambda: bandit(ctx, 840 - 40 * clamp(u / 2), 760, 300, 0.15, tq, burner=0.4), edge=5)
            piece(ctx, lambda: person(ctx, 480, 2500, 1.7, tq, "astra_pilot", pose="stand",
                                      mood="fear" if u > 0.4 else "strain", flip=False, front=helmet_front(ctx)),
                  480, tq, s=1.7, feet=2500, seed=5)
            aw.canopy(ctx, tq, 540, 1500, 1.1)
            if int(tq * 6) % 2 == 0:
                glow(ctx, 860, 1650, 90, hexc("#FF2A1A"), 0.8)
            circle(ctx, 860, 1650, 30, hexc("#FF4A3A"))
            ctx.restore()
            pc.pulse(ctx, u / 0.7, a=0.5)
            pc.label(ctx, 540, 330, ["KHUD", "NISHAANE", "PAR"], t - b["k"], red=("KHUD",), size=92, seed=6)
            pc.tear_in(ctx, u)
        pc.grain(ctx)


class Bvr(Cued):
    """Paper radar map: our jet at the bottom; a small dashed NAZAR circle (what an eye sees) and the big radar
    cone; the far blip lights, a lock box clamps on, then Astra's path inks out to it. A fighter controller points."""
    accent = SKY

    def beats(self, d):
        return {"r": self.cue("RADAR", d * 0.30), "w": self.cue("WAHIN", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "beep"), (b["r"], "beep"), (b["w"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        jx, jy = 380, 1380
        bx, by = 700, 640
        lock = _ease((tq - b["r"]) / 0.4)
        fly = clamp((tq - b["w"]) / max(d - b["w"] - 0.3, 0.5))
        ctx.save()
        pc.cam(ctx, lerp(540, 520, lock), lerp(1100, 1000, lock), lerp(1.0, 1.12, clamp(tq / max(d, 0.1))), k=0.2)
        radar_map(ctx, tq)
        for k, r in enumerate((300, 560, 820)):
            ctx.new_sub_path()
            ctx.arc(jx, jy, r, math.pi * 1.1, math.pi * 1.9)
            stroke(ctx, hexc("#3AE07A"), 3, 0.5)
        an = math.pi * 1.5 + 0.35 * math.sin(tq * 1.6)                 # radar cone sweeping
        ctx.move_to(jx, jy)
        ctx.arc(jx, jy, 900, an - 0.28, an + 0.28)
        ctx.close_path()
        rgba(ctx, hexc("#3AE07A"), 0.16)
        ctx.fill()
        ctx.set_dash([14, 12])
        ctx.new_sub_path()
        ctx.arc(jx, jy, 130, 0, math.tau)
        stroke(ctx, hexc("#FFD27A"), 5, 0.9)
        ctx.set_dash([])
        pc.cutout(ctx, lambda: flanker_side(ctx, jx, jy, 200, -1.2, tq, c=FLANKER), edge=4)
        on = tq > b["r"] or int(tq * 4) % 2 == 0
        if on:
            circle(ctx, bx, by, 18, hexc("#FF5A4A"))
            glow(ctx, bx, by, 70, hexc("#FF5A4A"), 0.4)
        if lock > 0:
            reticle(ctx, bx, by, lerp(140, 60, lock), tq, a=lock)
        if fly > 0:
            pts = [(lerp(jx, bx, i / 30), lerp(jy, by, i / 30) - 120 * math.sin(math.pi * i / 30)) for i in range(31)]
            n = max(2, int(31 * fly))
            ctx.set_dash([18, 10])
            line(ctx, pts[:n], hexc("#FFD27A"), 6)
            ctx.set_dash([])
            px, py = pts[n - 1]
            qx, qy = pts[min(n, 30)]
            pc.cutout(ctx, lambda: astra(ctx, px, py, 0.35, ang=math.atan2(qy - py, qx - px + 0.01), burn=1.0, t=tq,
                                         name=False), edge=3)
        piece(ctx, lambda: person(ctx, 880, 2200, 0.85, tq, "astra_ctrl",
                                  pose="behind" if tq > b["w"] + 0.8 else ("point" if tq > b["r"] else "stand"),
                                  mood="firm", flip=True), 880, tq, s=0.85, feet=2200, seed=7)
        piece(ctx, lambda: person(ctx, 175, 2260, 0.8, tq, "astra_chief",
                                  pose="point" if tq > b["w"] else "stand", mood="firm", flip=False),
              175, tq, s=0.8, feet=2260, seed=8)
        ctx.restore()
        pc.label(ctx, 540, 330, ["NAZAR", "SE", "PARE"], t - 0.1, red=("NAZAR",), size=100, seed=7)
        pc.label(ctx, 540, 470, ["RADAR", "LOCK"], t - b["r"], red=("LOCK",), size=74, bg="#FFF2D0", seed=8)
        pc.paper_label(ctx, jx + 10, jy + 220, ["SU-30MKI"], size=38, bg=hexc("#F2E2BE"), seed=9, rot=0.02)
        pc.tear_in(ctx, tq)
        pc.grain(ctx)


class Goa(Cued):
    """23 Aug 2023 slip over the Goa coast; the Tejas test pilot (cockpit insert); then the Tejas over the sea drops
    Astra, which lights and streaks off; palms in front."""
    accent = SKY

    def beats(self, d):
        return {"t": self.cue("TEJAS", d * 0.25), "g": self.cue("DAAGI", d * 0.50), "s": self.cue("SAFAL", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["t"], "whoosh"), (b["g"], "boom"), (b["s"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ins = min(b["t"] + 1.2, b["g"] - 0.6)
        if tq < b["t"]:
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.1, clamp(tq / max(b["t"], 0.1))), k=0.0)
            goa_coast(ctx, tq)
            for k, (x, h) in enumerate(((90, 520), (980, 600), (860, 430))):
                palm(ctx, x, 1700, h, tq, seed=k)
            pc.cutout(ctx, lambda: slip(ctx, 540, 860, "23 AUG 2023", "LCA TEJAS", "GOA TAT"), edge=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["GOA", "TAT"], t - 0.1, red=("GOA",), size=100, seed=10)
        elif tq < ins:
            u = tq - b["t"]
            ctx.save()
            pc.cam(ctx, 540, 900, lerp(1.05, 1.0, clamp(u)), k=0.0)
            paper_sky(ctx, ("#BFE6FF", "#9AD2F6", "#78BCEA", "#58A2D8"), seed=44, top=100, span=900)
            clouds(ctx, tq, speed=500, y0=800, y1=1500, n=5, a=0.8)
            piece(ctx, lambda: person(ctx, 540, 2500, 1.7, tq, "astra_tpilot", pose="stand",
                                      mood="firm" if u < 0.5 else "speak", flip=True, front=helmet_front(ctx)),
                  540, tq, s=1.7, feet=2500, seed=11)
            aw.canopy(ctx, tq, 540, 1500, 1.1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["LCA", "TEJAS"], t - b["t"], red=("TEJAS",), size=100, seed=11)
            pc.tear_in(ctx, u)
        else:
            rel = tq - b["g"]
            sx, sy = pc.shake(tq, b["g"], amp=10, decay=4)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 900, lerp(1.1, 1.0, clamp((tq - ins) / 2)), k=0.0)
            goa_coast(ctx, tq)
            jx = lerp(-150, 380, _ease((tq - ins) / 0.7)) + 40 * max(0.0, rel)
            jy = 700 - 30 * math.sin(tq * 1.5)
            pc.cutout(ctx, lambda: tejas(ctx, jx, jy, 620, -0.04, tq, burner=0.6, astra_on=rel < 0), edge=6)
            if rel > -0.05:                                      # drops, lights, then shrinks away toward the horizon
                e = 1 - math.exp(-1.1 * max(0.0, rel - 0.25))
                y0 = jy + 30 + 40 * min(max(rel, 0), 0.25) / 0.25
                mx, my, ms = lerp(jx + 20, 930, e), lerp(y0, 560, e), lerp(0.5, 0.16, e)
                if rel > 0.25:
                    line(ctx, [(jx + 20, y0), (lerp(jx + 20, mx, 0.4), lerp(y0, my, 0.4)), (mx - 240 * ms, my)],
                         hexc("#FFFFFF"), 16, 0.5)
                pc.cutout(ctx, lambda: astra(ctx, mx, my, ms, ang=-0.3 * e, burn=_ease((rel - 0.2) / 0.2), t=tq),
                          edge=4)
            for k, (x, h) in enumerate(((90, 520), (980, 600))):
                palm(ctx, x, 1700, h, tq, seed=k)
            piece(ctx, lambda: person(ctx, 330, 2280, 0.8, tq, "astra_eng",
                                      pose="cheer" if tq > b["s"] else ("point" if rel > 0.3 else "stand"),
                                      mood="smile" if tq > b["s"] else "calm", flip=False), 330, tq, s=0.8, feet=2280, seed=14)
            piece(ctx, lambda: person(ctx, 750, 2280, 0.8, tq, "astra_range",
                                      pose="cheer" if tq > b["s"] + 0.3 else ("point" if rel > 0.0 else "stand"),
                                      mood="smile" if tq > b["s"] else "firm", flip=True), 750, tq, s=0.8, feet=2280, seed=15)
            ctx.restore()
            if tq > b["s"]:
                pc.bits(ctx, tq, n=24, seed=16, cols=("#FF9933", "#FFFFFF", "#138808"), fall=200, drift=40, y0=500, y1=1500)
            pc.label(ctx, 540, 330, ["TEJAS", "SE", "ASTRA"], t - ins, red=("ASTRA",), size=96, seed=12)
            pc.label(ctx, 540, 470, ["TEST", "SAFAL"], t - b["s"], red=("SAFAL",), size=74, bg="#FFF2D0", seed=13)
        pc.grain(ctx)


class Seeker(Cued):
    """DRDO RF lab: an Astra on a cradle; the camera pushes in as the radome swings open on AANKH; the seeker dish
    swings and sends waves; on DRDO the two scientists turn to camera, the senior one cheers."""
    accent = GOLD

    def beats(self, d):
        return {"k": self.cue("AANKH", d * 0.12), "s": self.cue("SEEKER", d * 0.45), "d": self.cue("DRDO", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"], "beep"), (b["d"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        op = _ease((tq - b["k"]) / 0.6)
        push = _ease((tq - b["k"]) / max(b["s"] - b["k"], 0.5)) * (1 - _ease((tq - b["d"]) / 0.6))
        ok = _ease((tq - b["d"]) / 0.4)
        ctx.save()
        pc.cam(ctx, lerp(540, 760, push), lerp(1100, 1180, push), lerp(1.0, 1.55, push), k=push * 0.8)
        lab(ctx, tq)
        ctx.save()                                               # cradle + missile
        form(ctx, [(120, 1360), (160, 1270), (200, 1360)], hexc("#5A6470"), hexc("#2A3038"), (120, 1270), (200, 1360))
        form(ctx, [(560, 1360), (600, 1270), (640, 1360)], hexc("#5A6470"), hexc("#2A3038"), (560, 1270), (640, 1360))
        ctx.restore()
        pc.cutout(ctx, lambda: astra(ctx, 470, 1240, 1.25, ang=0.0, name=True), edge=6)
        if op > 0:                                               # the radome swung up and away, seeker exposed
            def cone():
                ctx.save()
                ctx.translate(770, 1240)
                ctx.rotate(-1.3 * op)
                form(ctx, [(0, -18), (70, -9), (100, 0), (70, 9), (0, 18)], hexc("#8A929C"), hexc("#3A4048"),
                     (0, -18), (100, 18), w=1.0)
                ctx.restore()
            pc.cutout(ctx, cone, edge=3)
            pc.cutout(ctx, lambda: seeker(ctx, 790, 1240, 22 + 0 * op, tq, glowk=0.0), edge=3)
            for k in range(4):                                   # RF waves
                q = (tq * 0.9 + k / 4) % 1
                if tq > b["s"]:
                    ctx.new_sub_path()
                    ctx.arc(800, 1240, 40 + 420 * q, -0.5, 0.5)
                    stroke(ctx, hexc("#E89A2A"), 7 * (1 - q), 0.9 * (1 - q))
        piece(ctx, lambda: person(ctx, 250, 2250, 0.95, tq, "astra_sci",
                                  pose="cheer" if ok > 0.5 else ("point" if tq > b["s"] else "stand"),
                                  mood="smile" if ok > 0.5 else "calm", flip=False), 250, tq, s=0.95, feet=2250, seed=12)
        piece(ctx, lambda: person(ctx, 930, 2250, 0.9, tq, "astra_eng",
                                  pose="cheer" if ok > 0.7 else ("point" if tq > b["k"] else "stand"),
                                  mood="smile" if ok > 0.5 else "calm", flip=True), 930, tq, s=0.9, feet=2250, seed=13)
        ctx.restore()
        if push > 0.35:                                          # inset: the seeker face, big
            pc.cutout(ctx, lambda: seeker(ctx, 800, 830, 140, tq, glowk=op), edge=7)
        pc.label(ctx, 540, 330, ["MISSILE", "KI", "AANKH"], t - 0.1, red=("AANKH",), size=96, seed=14)
        pc.label(ctx, 540, 470, ["RF", "SEEKER"], t - b["s"], red=("SEEKER",), size=74, bg="#FFF2D0", seed=15)
        pc.label(ctx, 540, 610, ["DRDO", "NE", "BANAAYA"], t - b["d"], red=("DRDO",), size=62, bg="#DFF5E0", seed=16)
        pc.tear_in(ctx, tq, col="#1E2A24")
        pc.grain(ctx)


class Test(Cued):
    """11 Jul 2025 off Odisha: the Su-30MKI fires one Astra, then a second; two orange target drones run in from the
    right; each one bursts and falls in torn bits. A pilot insert cheers on DONON."""
    accent = RED

    def beats(self, d):
        return {"s": self.cue("SUKHOI", d * 0.15), "l": self.cue("LAKSHYON", d * 0.40), "d": self.cue("DONON", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"], "boom"), (b["l"], "boom"), (b["d"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        h1, h2 = b["l"], b["d"]
        sx, sy = pc.shake(tq, h1, amp=14, decay=5)
        sx2, sy2 = pc.shake(tq, h2, amp=20, decay=4)
        ctx.save()
        ctx.translate(sx + sx2, sy + sy2)
        pc.cam(ctx, 560, 900, lerp(1.0, 1.1, clamp(tq / max(d, 0.1))), k=0.2)
        odisha_sea(ctx, tq)
        jx, jy = 280 + 20 * math.sin(tq), 1060
        pc.cutout(ctx, lambda: flanker_side(ctx, jx, jy, 420, -0.06, tq, burner=0.5, c=FLANKER), edge=5)
        for i, (l0, hit, ty) in enumerate(((b["s"], h1, 620), (b["s"] + 0.5, h2, 860))):
            dx = lerp(1250, 760 - 60 * i, clamp(tq / max(hit, 0.1)))            # drone running in
            if tq < hit:
                pc.cutout(ctx, lambda dx=dx, ty=ty: drone(ctx, dx, ty, 0.6, ang=0.0, t=tq), edge=4)
                if tq > l0:
                    u = clamp((tq - l0) / max(hit - l0, 0.1))
                    mx, my = lerp(jx + 60, dx, u), lerp(jy + 40, ty, u) - 120 * math.sin(math.pi * u)
                    nx, ny = lerp(jx + 60, dx, min(u + 0.03, 1)), lerp(jy + 40, ty, min(u + 0.03, 1)) - 120 * math.sin(
                        math.pi * min(u + 0.03, 1))
                    ang = math.atan2(ny - my, nx - mx + 0.01)
                    aw.smoke(ctx, tq, mx - 60 * math.cos(ang), my - 60 * math.sin(ang), -380 * math.cos(ang),
                             -380 * math.sin(ang), n=10, r=18, col="#F2EEE4", a=0.7, fire=False)
                    pc.cutout(ctx, lambda mx=mx, my=my, ang=ang: astra(ctx, mx, my, 0.42, ang=ang, burn=1.0, t=tq,
                                                                         name=False), edge=4)
            else:
                q = clamp((tq - hit) / 2.4)
                hx = 760 - 60 * i
                soft(ctx, hx, ty, 220 * _ease(q * 4), 200 * _ease(q * 4), hexc("#FF8A2A"), 0.9 * (1 - q) ** 0.5)
                soft(ctx, hx, ty, 120 * _ease(q * 4), 110 * _ease(q * 4), hexc("#FFF0B0"), 0.9 * (1 - q))
                pc.cutout(ctx, lambda hx=hx, ty=ty, q=q: drone(ctx, hx + 80 * q, ty + 700 * q * q, 0.5, ang=1.2 * q, t=tq),
                          edge=3)
                pc.bits(ctx, tq, n=16, seed=20 + i, cols=("#FF8A2A", "#A8480E", "#3A3A3A"), fall=260, drift=50,
                        size=(8, 18), y0=ty - 60, y1=ty + 500, a=max(0.0, 1 - q))
                aw.smoke(ctx, tq, hx, ty + 300 * q, 0, -200, n=8, r=30, col="#5A5A5A", a=0.5 * (1 - q), fire=False)
        if tq > h1:
            piece(ctx, lambda: person(ctx, 230, 2350, 1.0, tq, "astra_pilot", pose="cheer" if tq > h2 + 0.2 else "point",
                                      mood="smile" if tq > h2 else "firm", flip=False, front=helmet_front(ctx)),
                  230, tq, s=1.0, feet=2350, seed=21, enter=h1 + 0.2, side=-1)
        ctx.restore()
        pc.pulse(ctx, (tq - h2) / 0.6, a=0.45)
        pc.label(ctx, 540, 330, ["11", "JULY", "2025"], t - 0.1, red=("2025",), size=96, seed=17)
        pc.label(ctx, 540, 470, ["DO", "LAKSHYA", "DO", "VAAR"], t - b["s"], red=("DO",), size=64, bg="#FFF2D0", seed=18)
        pc.label(ctx, 540, 1760, ["DONON", "GIRE"], t - h2, red=("GIRE",), size=72, bg="#DFF5E0", seed=19)
        pc.tear_in(ctx, tq, col="#1A2A3A")
        pc.grain(ctx)


class Range(Cued):
    """ITR Chandipur control room: a radar screen where the missile track meets the drone track; a window on the
    coast with a tracking tower; the range officer and an engineer. On HAL a torn card of industry chits slides in."""
    accent = GREEN

    def beats(self, d):
        return {"h": self.cue("HAL", d * 0.45), "p": self.cue("PACHAAS", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "beep"), (b["h"], "tick"), (b["p"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        tr = clamp(tq / max(b["h"], 0.1))
        card = _ease((tq - b["h"]) / 0.45)
        ctx.save()
        pc.cam(ctx, lerp(540, 560, card), 1100, lerp(1.0, 1.1, clamp(tq / max(d, 0.1))), k=0.0)
        control_room(ctx, tq)
        ctx.rectangle(690, 620, 330, 260)                              # window: coast + tracking tower
        ctx.set_source_rgb(*hexc("#F2C890"))
        ctx.fill()
        ctx.rectangle(690, 790, 330, 90)
        ctx.set_source_rgb(*hexc("#3A6A9A"))
        ctx.fill()
        form(ctx, [(840, 790), (856, 690), (872, 690), (888, 790)], hexc("#6A6A6A"), hexc("#2A2A2A"), (840, 690),
             (888, 790), w=1.0)
        circle(ctx, 864, 680, 22, hexc("#E8E8E8"))
        line(ctx, [(690, 620), (1020, 620), (1020, 880), (690, 880), (690, 620)], hexc("#1A2028"), 14)

        def screen():
            ctx.rectangle(60, 600, 580, 440)
            ctx.set_source_rgb(*hexc("#0A1A12"))
            ctx.fill()
            for k in range(1, 4):
                ctx.new_sub_path()
                ctx.arc(350, 820, 70 * k, 0, math.tau)
                stroke(ctx, hexc("#1E4A2E"), 2)
            hx, hy = 470, 720
            m = [(lerp(120, hx, i / 30), lerp(980, hy, i / 30) - 80 * math.sin(math.pi * i / 30)) for i in range(31)]
            g = [(lerp(620, hx, i / 30), lerp(640, hy, i / 30)) for i in range(31)]
            n = max(2, int(31 * tr))
            line(ctx, m[:n], hexc("#3AE07A"), 6)
            line(ctx, g[:n], hexc("#FF8A2A"), 6)
            circle(ctx, *m[n - 1], 10, hexc("#B8FFD0"))
            circle(ctx, *g[n - 1], 10, hexc("#FFD0A0"))
            if tr >= 1:
                for dx, dy in ((-1, -1), (1, 1), (-1, 1), (1, -1)):
                    line(ctx, [(hx, hy), (hx + 30 * dx, hy + 30 * dy)], hexc("#FFE08A"), 6)
        pc.cutout(ctx, screen, edge=8)
        pc.paper_label(ctx, 350, 1090, ["ITR", "CHANDIPUR"], size=40, bg=hexc("#F2E2BE"), seed=30, rot=0.0)
        piece(ctx, lambda: person(ctx, 260, 2200, 0.95, tq, "astra_range",
                                  pose="point" if tq < b["h"] else ("cheer" if tq > b["p"] else "stand"),
                                  mood="smile" if tq > b["p"] else "calm", flip=False), 260, tq, s=0.95, feet=2200, seed=22)
        piece(ctx, lambda: person(ctx, 820, 2200, 0.9, tq, "astra_eng",
                                  pose="cheer" if tq > b["p"] else ("show" if tq > b["h"] else "stand"),
                                  mood="smile" if tq > b["h"] else "calm", flip=True), 820, tq, s=0.9, feet=2200, seed=23)
        if card > 0:
            def chits():
                ctx.save()
                ctx.translate(540 + (1 - card) * 900, 1120)
                ctx.rotate(0.03)
                ctx.rectangle(-300, -200, 600, 400)
                ctx.set_source_rgb(*hexc("#FFF8EA"))
                ctx.fill()
                for i in range(12):
                    cx, cy = -240 + (i % 6) * 96, -110 + (i // 6) * 120
                    ctx.rectangle(cx - 36, cy - 30, 72, 60)
                    ctx.set_source_rgb(*mix(hexc("#5A7A9A"), hexc("#C8783A"), (i % 4) / 3))
                    ctx.fill()
                    ctx.move_to(cx - 26, cy + 20)
                    for j in range(3):
                        ctx.line_to(cx - 26 + j * 18, cy - 10 + 10 * (j % 2))
                    ctx.line_to(cx + 26, cy + 20)
                    ctx.close_path()
                    ctx.set_source_rgb(*hexc("#F2E8D8"))
                    ctx.fill()
                text(ctx, "HAL + 50 UDYOG", 0, 150, 56, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
                ctx.restore()
            pc.cutout(ctx, chits, edge=7)
        ctx.restore()
        pc.label(ctx, 540, 330, ["HAR", "UDAAN", "TRACK"], t - 0.1, red=("TRACK",), size=96, seed=24)
        pc.label(ctx, 540, 470, ["50+", "BHARATIYA", "UDYOG"], t - b["p"], red=("50+",), size=70, bg="#FFF2D0", seed=25)
        if tq > b["p"]:
            pc.bits(ctx, tq, n=20, seed=26, cols=("#FF9933", "#FFFFFF", "#138808"), fall=180, drift=40, y0=500, y1=1300)
        pc.tear_in(ctx, tq, col="#141A22")
        pc.grain(ctx)


class Aage(Cued):
    """A Tejas and a Su-30MKI sweep a clean high sky; on AGLA a blueprint card slides up: Astra Mk1 above, the longer
    Mk2 drawn under it with a dashed range bar running past Mk1's; MEDIA REPORTS stamp on BATAAYI."""
    accent = SAFFRON

    def beats(self, d):
        return {"g": self.cue("AGLA", d * 0.45), "b": self.cue("BATAAYI", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["g"], "whoosh"), (b["b"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["g"]:
            u = tq / max(b["g"], 0.1)
            ctx.save()
            pc.cam(ctx, 540, 900, lerp(1.1, 1.0, _ease(u)), k=0.0)
            high_sky(ctx, tq, speed=500)
            x = lerp(-200, 900, _ease(u))
            pc.cutout(ctx, lambda: tejas(ctx, x, 760, 520, -0.05, tq, burner=0.6), edge=6)
            pc.cutout(ctx, lambda: flanker_side(ctx, x - 280, 1080, 640, -0.05, tq, burner=0.6, c=FLANKER), edge=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["PAAS", "JAANA", "ZAROORI", "NAHI"], t - 0.1, red=("NAHI",), size=80, seed=27)
        else:
            u = tq - b["g"]
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.12, clamp(u / 3)), k=0.0)
            ctx.set_source_rgb(*hexc("#1E4E8A"))
            ctx.rectangle(-900, -900, W + 1800, H + 1800)
            ctx.fill()
            for k in range(-2, 18):
                line(ctx, [(k * 70, -200), (k * 70, H + 200)], hexc("#3A6AA8"), 2, 0.6)
                line(ctx, [(-200, k * 110), (W + 200, k * 110)], hexc("#3A6AA8"), 2, 0.6)
            yy = 1600 - 640 * _ease(u / 0.5)
            pc.cutout(ctx, lambda: astra(ctx, 520, yy - 300, 1.3, name=True), edge=6)
            pc.cutout(ctx, lambda: astra(ctx, 520, yy, 1.3, mk2=True, name=True, burn=0.0), edge=6)
            bar = _ease((tq - b["b"]) / 0.6)
            line(ctx, [(120, yy + 160), (120 + 520, yy + 160)], hexc("#FFFFFF"), 8)
            text(ctx, "MK1", 120, yy + 200, 34, (1, 1, 1), font=CAPTION_FONT, bold=False, anchor="l")
            if bar > 0:
                ctx.set_dash([20, 12])
                line(ctx, [(120, yy + 250), (120 + 520 + 300 * bar, yy + 250)], hexc("#FFD27A"), 8)
                ctx.set_dash([])
                text(ctx, "MK2 ?", 120, yy + 290, 34, hexc("#FFD27A"), font=CAPTION_FONT, bold=False, anchor="l")
            piece(ctx, lambda: person(ctx, 860, 2200, 0.8, tq, "astra_sci", pose="point" if tq > b["b"] else "stand",
                                      mood="calm", flip=True), 860, tq, s=0.8, feet=2200, seed=34, enter=b["g"] + 0.3, side=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["AGLA", "KADAM"], t - b["g"], red=("AGLA",), size=100, seed=28)
            pc.label(ctx, 540, 470, ["ASTRA", "MK2"], t - b["g"] - 0.2, red=("MK2",), size=78, bg="#FFF2D0", seed=29)
            pc.label(ctx, 540, 1760, ["MEDIA", "REPORTS"], t - b["b"], size=44, bg="#F2E2BE", seed=30, rot=0.02)
            pc.tear_in(ctx, u, col="#0E2440")
        pc.grain(ctx)


class End(Cued):
    """Airbase apron at dawn: a Tejas parked by the hangar, the Su-30 pilot, the Tejas test pilot and an air
    officer; they salute in turn; the torn-paper poll card; loops to the hook."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("ZAROORAT", d * 0.05), "c": self.cue("SUKHOI", d * 0.60)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1300, lerp(1.1, 1.0, _ease(tq / 1.5)), k=0.0)
        apron(ctx, tq)
        pc.cutout(ctx, lambda: tejas(ctx, lerp(880, 740, _ease(tq / 3.0)), 1320, 560, 0.0, tq), edge=6)
        piece(ctx, lambda: person(ctx, 170, 2120, 0.92, tq, "astra_pilot",
                                  pose="point" if tq > b["c"] else ("salute" if tq > 0.6 else "attention"), mood="firm",
                                  flip=False), 170, tq, s=0.92, feet=2120, seed=31)
        piece(ctx, lambda: person(ctx, 520, 2160, 0.98, tq, "astra_chief",
                                  pose="stand" if tq > b["c"] else ("salute" if tq > 1.0 else "attention"), mood="firm",
                                  flip=False), 520, tq, s=0.98, feet=2160, seed=32)
        piece(ctx, lambda: person(ctx, 900, 2120, 0.92, tq, "astra_tpilot",
                                  pose="point" if tq > b["c"] + 0.4 else ("salute" if tq > 1.4 else "attention"), mood="firm",
                                  flip=True), 900, tq, s=0.92, feet=2120, seed=33)
        ctx.restore()
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("ASTRA KISKO", "PEHLE?"),
                    options=("SU-30MKI", "TEJAS"), y=640)
        pc.grain(ctx)
        if t > d - 0.25:
            v = clamp((t - (d - 0.25)) / 0.25)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook(), Khatra(), Bvr(), Goa(), Seeker(), Test(), Range(), Aage(), End()]
SCENE_CLASSES = {"hook": Hook, "khatra": Khatra, "bvr": Bvr, "goa": Goa, "seeker": Seeker, "test": Test,
                 "range": Range, "aage": Aage, "end": End}

UPLOAD = {
    "titles": [
        "Astra Missile: Dushman Dikhe Bina Vaar, DRDO Seeker #shorts",
        "DRDO Astra BVRAAM Kya Hai? Su-30MKI Aur Tejas #shorts",
        "Astra Missile Test: Do Drone, Do Vaar, Dono Gire #shorts",
    ],
    "thumb_text": "NAZAR SE PARE",
    "queries": ["astra missile", "drdo astra missile", "astra bvraam"],
    "description": (
        "Astra missile kya hai? DRDO ki desi Astra BVRAAM (beyond visual range air-to-air missile) - 23 Aug 2023 ko "
        "Goa tat par LCA Tejas se test, aur 11 July 2025 ko Su-30MKI se desi RF seeker ke saath do high-speed "
        "drone lakshya gire.\n\n"
        "Official (Ministry of Defence): range 100 km se zyada; seeker DRDO ne design kiya; HAL samet 50 se zyada "
        "Bharatiya udyog. Astra Mk2 ki lambi maar media reports mein bataayi gayi hai, official release mein nahi.\n\n"
        "Sources: PIB / Ministry of Defence (23 Aug 2023, Tejas Astra test); Ministry of Defence / PIB "
        "(11 July 2025, Astra with indigenous RF seeker from Su-30 Mk-I).\n\n"
        "Astra ki sabse zyada zaroorat kis vimaan ko hai: Su-30MKI ya Tejas? Comment mein likhiye."
    ),
    "tags": ["astra missile", "drdo astra", "astra bvraam", "lca tejas", "su 30 mki", "indian air force",
             "reality shift", "indian defence"],
    "hashtags": ["#Shorts", "#AstraMissile", "#DRDO"],
    "pinned_comment": "Astra ki sabse zyada zaroorat kis vimaan ko hai: Su-30MKI ya Tejas? Aapki raay?",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 560, 1000, 1.15, k=1.0, ay=1100)
    high_sky(ctx, 0.5, speed=0)
    reticle(ctx, 880, 640, 70, 0.3)
    pc.cutout(ctx, lambda: bandit(ctx, 880, 640, 160, 0.0, 0.3), edge=4)
    aw.smoke(ctx, 0.4, 160, 1240, -500, 220, n=12, r=34, col="#EDE8DC", a=0.75, fire=False)
    pc.cutout(ctx, lambda: flanker_side(ctx, 380, 1420, 520, -0.12, 0.3, burner=0.6, c=FLANKER), edge=6)
    pc.cutout(ctx, lambda: astra(ctx, 520, 1040, 1.5, ang=-0.42, burn=1.0, t=0.5), edge=7)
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
    big("NAZAR", 215, 160, (1.0, 1.0, 1.0), 16)
    big("SE PARE!", 380, 150, hexc("#FF5A50"), 20)
    text(ctx, "ASTRA", 540, 1760, 90, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.astra_mk2_missile")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
