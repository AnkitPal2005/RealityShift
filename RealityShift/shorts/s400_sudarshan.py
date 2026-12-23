"""Reality Shift Short - "S-400: Talwaar Se Pehle Dhaal" (~57 s, 9 scenes). PAPER CUT-OUT.

Slot: Sun 27 Dec 2026 #2 (Reality Shift Air Defence). Rebuilt 23 Dec 2026 to the channel standard: the S-400 itself is
drawn - the launcher truck whose four tubes rise to vertical, the panel radar on its mast that turns, the command post,
the missile popping out of the tube and turning; the threats (jet, cruise missile, drones) drawn too. No subtitles
(LEGO caption "paper_none"), torn-paper labels only. No map of India is drawn anywhere (only a plain paper globe).

  1. hook    - Night launcher site: streaks come in from the sky; the launcher raises its tubes, the radar turns: S-400
  2. khatra  - The sky in three layers: a jet high up, a cruise missile low over the hills, small drones; camera tilts down
  3. sauda   - Paper globe: a dotted route from the RUSSIA pin to the BHARAT pin, the 5 OCT 2018 slip; the officer explains
  4. battery - Desert site by day: radar, command post and launchers pan past; range rings spread over the ground (~400 KM)
  5. radar   - Command cabin: a radar scope full of tracks; the commander points, a line links one track to a launcher
  6. launch  - Close on the launcher at night: the missile pops out, lights, turns; the incoming missile is caught, blast
  7. sindoor - Airbase by day, May 2025: hardened shelter, a Su-30MKI, the S-400 behind; air warriors at ease, then cheer
  8. twist   - A torn-paper Sudarshan Chakra spins; a shield dome spreads over a hospital, a train, a temple: 2035
  9. end     - Dawn: the launcher with tubes up, the crew salutes; torn-paper question card

Facts (see SOURCES): PIB / MoD Lok Sabha reply, 2 Jan 2019 - contract signed 5 Oct 2018 for the S-400 system from
Russia; it "will provide a very capable air defence coverage to Vulnerable Areas / Vulnerable Points". PIB / PMO,
13 May 2025, PM at Adampur Air Force Station on Operation Sindoor: "modern and strong defence systems like S-400 have
given them unprecedented strength", the airbases "have not been harmed". PIB / PMO, 15 Aug 2025: PM announced Mission
Sudarshan Chakra - a national security shield to be expanded and modernised by 2035, made in India. Media-reported (said
as "kaha jaata hai" / "bataayi jaati hai", flagged in the description): the IAF calls the S-400 "Sudarshan Chakra";
range about 400 km.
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

TOPIC = "S400 SUDARSHAN CHAKRA AIR DEFENCE SHIELD INDIAN AIR FORCE"
OUTPUTS = {"edge": "s400_sudarshan_short.mp4", "files": "s400_sudarshan_short.mp4"}
LEGO = {"header": "paper_tag", "caption": "paper_none", "transition": "paper_fold", "palette": "intel", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 116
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

SOURCES = [
    "PIB / Ministry of Defence, 2 Jan 2019 (Release ID 1558148, Lok Sabha written reply): 'A contract has been signed on "
    "05 October 2018 for delivery of S-400 system from Russia ... The system will provide a very capable air defence "
    "coverage to Vulnerable Areas / Vulnerable Points.'",
    "PIB / PMO, 13 May 2025 (Release ID 2128416), PM at Adampur Air Base on Operation Sindoor: 'modern and strong defence "
    "systems like S-400 have given them unprecedented strength ... our airbases, or our other defence infrastructure, "
    "have not been harmed.'",
    "PIB / PMO, 15 Aug 2025 (Release ID 2156749), Independence Day address: Mission Sudarshan Chakra - expand, strengthen "
    "and modernise the national security shield by 2035, researched, developed and made in India; hospitals, railways and "
    "centres of faith to get security cover.",
    "Media reports (not in the official releases above): the IAF calls the S-400 'Sudarshan Chakra'; its longest-range "
    "missile is reported at about 400 km. The narration says 'kaha jaata hai' / 'bataayi jaati hai'.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Night launcher site: streaks come in; the launcher raises its tubes, the radar turns",
       [("आसमान से कुछ आ रहा है—", "AASMAAN SE KUCHH AA RAHA HAI—"),
        ("जेट, ड्रोन, या मिसाइल।", "JET, DRONE, YA MISSILE."),
        ("नीचे एक ट्रक नलियां उठाता है।", "NEECHE EK TRUCK NALIYAAN UTHAATA HAI."),
        ("ये है एस-चार सौ।", "YE HAI S-CHAAR SAU.")], "hook", RED),
    _s("khatra", "Sky in three layers: jet high, cruise missile low, small drones",
       [("आज खतरा एक तरफ से नहीं आता।", "AAJ KHATRA EK TARAF SE NAHI AATA."),
        ("जेट ऊंचाई पर, क्रूज़ मिसाइल ज़मीन के पास,", "JET OONCHAAI PAR, CRUISE MISSILE ZAMEEN KE PAAS,"),
        ("और छोटे ड्रोन— सब एक साथ।", "AUR CHHOTE DRONE— SAB EK SAATH.")], "build", RED),
    _s("sauda", "Paper globe: dotted route Russia to India, 5 OCT 2018 slip; officer explains",
       [("पांच अक्टूबर दो हज़ार अठारह, भारत ने रूस से सौदा किया।",
         "PAANCH OCTOBER DO HAZAAR ATHAARAH, BHARAT NE ROOS SE SAUDA KIYA."),
        ("संसद में सरकार ने बताया— ये अहम ठिकानों की हवाई सुरक्षा करेगा।",
         "SANSAD MEIN SARKAAR NE BATAAYA— YE AHAM THIKAANON KI HAWAI SURAKSHA KAREGA.")], "tell", SKY),
    _s("battery", "Desert site: radar, command post, launchers; range rings spread (~400 km reported)",
       [("इसमें रडार, कमांड पोस्ट और लॉन्चर मिलकर काम करते हैं।", "ISMEIN RADAR, COMMAND POST AUR LAUNCHER MILKAR KAAM KARTE HAIN."),
        ("मार करीब चार सौ किलोमीटर बताई जाती है।", "MAAR KAREEB CHAAR SAU KILOMETER BATAAYI JAATI HAI.")], "tell", GOLD),
    _s("radar", "Command cabin: scope full of tracks; commander links a track to a launcher",
       [("रडार आसमान खंगालता है,", "RADAR AASMAAN KHANGAALTA HAI,"),
        ("और कमांड पोस्ट तय करती है— किस निशाने पर कौन सी मिसाइल।", "AUR COMMAND POST TAY KARTI HAI— KIS NISHAANE PAR KAUN SI MISSILE.")],
       "tell", SKY),
    _s("launch", "Night: missile pops out of the tube, lights, turns; incoming missile caught",
       [("फिर नली से मिसाइल ऊपर उछलती है,", "PHIR NALI SE MISSILE OOPAR UCHHALTI HAI,"),
        ("मुड़ती है, सीधे खतरे की ओर।", "MUDTI HAI, SEEDHE KHATRE KI OR.")], "punch", RED),
    _s("sindoor", "Airbase, May 2025: shelter, Su-30MKI, S-400 behind; air warriors cheer",
       [("मई दो हज़ार पच्चीस, ऑपरेशन सिंदूर।", "MAY DO HAZAAR PACHCHEES, OPERATION SINDOOR."),
        ("आदमपुर में प्रधानमंत्री ने कहा—", "ADAMPUR MEIN PRADHANMANTRI NE KAHA—"),
        ("एस-चार सौ जैसे सिस्टम ने एयर डिफेंस को अभूतपूर्व ताकत दी,", "S-CHAAR SAU JAISE SYSTEM NE AIR DEFENCE KO ABHOOTPURV TAAKAT DI,"),
        ("और एयरबेस सुरक्षित रहे।", "AUR AIRBASE SURAKSHIT RAHE.")], "punch", GOLD),
    _s("twist", "Torn-paper Sudarshan Chakra spins; a shield dome spreads over hospital, train, temple",
       [("ट्विस्ट— इसे सुदर्शन चक्र कहा जाता है,", "TWIST— ISE SUDARSHAN CHAKRA KAHA JAATA HAI,"),
        ("और अब यही नाम एक मिशन का है:", "AUR AB YAHI NAAM EK MISSION KA HAI:"),
        ("दो हज़ार पैंतीस तक देश भर के लिए देसी सुरक्षा कवच।", "DO HAZAAR PAINTEES TAK DESH BHAR KE LIYE DESI SURAKSHA KAVACH.")],
       "low", SAFFRON),
    _s("end", "Dawn: launcher tubes up, crew salutes; question card",
       [("यानी जंग में तलवार से पहले ढाल चाहिए।", "YAANI JANG MEIN TALWAAR SE PEHLE DHAAL CHAAHIYE."),
        ("आपके हिसाब से अगली ढाल कैसी हो—", "AAPKE HISAAB SE AGLI DHAAL KAISI HO—"),
        ("पूरी देसी, या दोस्तों के साथ मिलकर?", "POORI DESI, YA DOSTON KE SAATH MILKAR?")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "SUDARSHAN": GOLD, "S-CHAAR": GOLD, "RADAR": RED, "SINDOOR": SAFFRON, "ADAMPUR": SKY,
    "DHAAL": GREEN, "KAVACH": GREEN, "MISSILE": RED,
}

# ============================================================ cast
FG = 1660
IAF_BLUE = (hexc("#A8B8D0"), hexc("#6A7E9E"), hexc("#2A3650"))
IAF_WORK = (hexc("#8A98B0"), hexc("#56647E"), hexc("#1E2638"))
SUIT = (hexc("#5A5A62"), hexc("#34343A"), hexc("#121216"))
CREW_CAMO = (hexc("#8A9878"), hexc("#56644A"), hexc("#20281A"))
fg.WHO.setdefault("rs_cmdr", {"skin": fg.TAN, "cloth": IAF_BLUE, "hat": "peaked", "hatc": IAF_BLUE, "band": "#1A2440",
                              "hair": "#2A2420", "tache": "#2A2420", "age": 0.5, "iris": "#3A2414", "medals": 2, "rank": True})
fg.WHO.setdefault("rs_op", {"skin": fg.FAIR, "cloth": IAF_WORK, "hat": "hair", "hair": "#241E1C", "age": 0.2,
                            "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("rs_crew", {"skin": fg.DEEP, "cloth": CREW_CAMO, "hat": "helmet", "hatc": CREW_CAMO, "hair": "#17131C",
                              "tache": "#17131C", "age": 0.3, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("rs_airwoman", {"skin": fg.TAN, "cloth": IAF_BLUE, "hat": "bun", "hair": "#1A1418", "age": 0.2,
                                  "iris": "#3A2212", "woman": True, "medals": 1})
fg.WHO.setdefault("rs_official", {"skin": fg.DEEP, "cloth": SUIT, "hat": "hair", "hair": "#8A847E", "tache": "#8A847E",
                                  "age": 0.7, "iris": "#3A2212", "glasses": True, "medals": 0})
fg.WHO.setdefault("rs_tech", {"skin": fg.TAN, "cloth": fg.COAT, "hat": "hair", "hair": "#141010", "beard": "#141010",
                              "tache": "#141010", "age": 0.35, "iris": "#3A2414", "medals": 0})


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


def man(ctx, x, feet, s, tq, who, pose="stand", mood="calm", flip=False, seed=0, enter=None, side=-1, **kw):
    piece(ctx, lambda: person(ctx, x, feet, s, tq, who, pose=pose, mood=mood, flip=flip, **kw), x, tq, s=s, feet=feet,
          seed=seed, enter=enter, side=side)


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


# ============================================================ hardware (paper)
TRUCK_L, TRUCK_D = hexc("#7A8A62"), hexc("#2A3220")


def wheels(ctx, xs, y, r):
    for wx in xs:
        circle(ctx, wx, y, r, hexc("#161814"))
        circle(ctx, wx, y, r * 0.45, hexc("#5A5E52"))


def launcher(ctx, x, y, s, elev=1.0, flip=False, smoke=0.0, empty=0):
    """S-400 launcher truck (side view, cab to +x): 8-wheel tractor cab, semi-trailer, four big tubes in a bundle that
    rise about the rear pivot (elev 0 = travel, 1 = vertical). empty = how many tube caps are already blown."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    form(ctx, [(200, -40), (200, -200), (300, -210), (350, -150), (360, -40)], TRUCK_L, TRUCK_D, (200, -210), (360, -40), k=0.05, w=1.6)
    form(ctx, [(270, -195), (330, -190), (345, -150), (270, -150)], hexc("#B8D0E0"), hexc("#2A4050"), (270, -195), (345, -150), k=0.05, w=1.2)
    form(ctx, [(-380, -40), (210, -40), (210, -100), (-380, -100)], mix(TRUCK_L, (0, 0, 0), 0.15), TRUCK_D, (0, -100), (0, -40), k=0.0, w=1.4)
    wheels(ctx, (-330, -250, -40, 40, 230, 310), -20, 38)
    an = -math.pi / 2 * clamp(elev)
    px_, py_ = -340, -224
    ux, uy = 300 * math.cos(an) - 124 * math.sin(an) + px_, 300 * math.sin(an) + 124 * math.cos(an) + py_
    line(ctx, [(-40, -100), (ux, uy)], hexc("#3A4030"), 14)                                  # erector ram
    line(ctx, [(-40, -100), (lerp(-40, ux, 0.55), lerp(-100, uy, 0.55))], hexc("#9AA48A"), 6)
    ctx.save()
    ctx.translate(px_, py_)
    ctx.rotate(an)
    for k in range(2):
        rrect(ctx, 0, 4 + 60 * k, 560, 56, 14)
        rgba(ctx, mix(hexc("#8A9A6E"), hexc("#5A6A44"), k * 0.5))
        ctx.fill_preserve()
        stroke(ctx, TRUCK_D, 2)
        cap = hexc("#2A2E26") if k < empty else hexc("#C8C0A0")
        rrect(ctx, 548, 6 + 60 * k, 18, 52, 4)
        rgba(ctx, cap)
        ctx.fill()
    for k in range(3):
        line(ctx, [(120 + 160 * k, 2), (120 + 160 * k, 122)], TRUCK_D, 4, 0.8)
    ctx.restore()
    ctx.restore()
    if smoke > 0:
        soft(ctx, x - 280 * s, y - 120 * s, 260 * s * smoke, 120 * s * smoke, hexc("#E8E4DC"), 0.8 * (1 - smoke * 0.4))


def panel_radar(ctx, x, y, s, t, spin=1.0, glow_=0.0):
    """Engagement radar on a truck: a tall mast with a flat phased-array panel that turns."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-260, -40), (180, -40), (180, -110), (-260, -110)], mix(TRUCK_L, (0, 0, 0), 0.1), TRUCK_D, (0, -110), (0, -40), k=0.0, w=1.4)
    form(ctx, [(170, -40), (170, -190), (260, -196), (300, -140), (300, -40)], TRUCK_L, TRUCK_D, (170, -196), (300, -40), k=0.05, w=1.4)
    wheels(ctx, (-220, -140, 60, 140, 250), -20, 34)
    line(ctx, [(-60, -110), (-60, -420)], hexc("#3A4030"), 16)
    ctx.save()
    ctx.translate(-60, -520)
    sq = math.cos(t * 1.4 * spin)
    ctx.scale(0.15 + 0.85 * abs(sq), 1)
    form(ctx, [(-150, -110), (150, -110), (150, 110), (-150, 110)], hexc("#8A9478") if sq > 0 else hexc("#5A6448"), TRUCK_D,
         (-150, -110), (150, 110), k=0.0, w=1.6)
    if sq > 0:
        for i in range(6):
            for j in range(4):
                rrect(ctx, -135 + 46 * i, -95 + 50 * j, 40, 42, 3)
                rgba(ctx, mix(hexc("#4A5444"), hexc("#FFE08A"), glow_ * (0.5 + 0.5 * math.sin(t * 6 + i + j))))
                ctx.fill()
    ctx.restore()
    ctx.restore()


def command_post(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-260, -40), (160, -40), (160, -260), (-260, -260)], hexc("#8A9070"), TRUCK_D, (0, -260), (0, -40), k=0.0, w=1.4)
    form(ctx, [(150, -40), (150, -190), (240, -196), (280, -140), (280, -40)], TRUCK_L, TRUCK_D, (150, -196), (280, -40), k=0.05, w=1.4)
    for k in range(3):
        rrect(ctx, -220 + 120 * k, -200, 80, 50, 4)
        rgba(ctx, hexc("#FFE08A") if (k + int(t * 2)) % 3 else hexc("#3A4030"))
        ctx.fill()
    wheels(ctx, (-200, -100, 80, 220), -20, 34)
    line(ctx, [(-200, -260), (-200, -400)], hexc("#3A3A34"), 5)
    line(ctx, [(-40, -260), (-30, -360)], hexc("#3A3A34"), 4)
    circle(ctx, -30, -366, 12, hexc("#3A3A34"))
    ctx.restore()


def sam(ctx, x, y, s, ang, burn=1.0, t=0.0):
    """S-400 interceptor: a long pale body, pointed nose, small tail fins (nose to +x before rotation)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burn > 0:
        for k, (c, al) in enumerate(((hexc("#FF6A2B"), 0.7), (hexc("#FFD27A"), 0.9), ((1, 1, 0.95), 1.0))):
            f = burn * (1 + 0.2 * math.sin(t * 40 + k)) * (1 - 0.28 * k)
            ctx.move_to(-220, -18)
            ctx.line_to(-220 - 260 * f, 0)
            ctx.line_to(-220, 18)
            ctx.close_path()
            rgba(ctx, c, al)
            ctx.fill()
    form(ctx, [(-220, -22), (160, -22), (230, -6), (250, 0), (230, 6), (160, 22), (-220, 22)], hexc("#F0EEE6"), hexc("#8A8E86"),
         (0, -22), (0, 22), k=0.05, w=1.4, blobs=[(0, -12, 170, 5, (1, 1, 1), 0.8)])
    for d in (-1, 1):
        form(ctx, [(-220, d * 22), (-170, d * 22), (-190, d * 56), (-220, d * 56)], hexc("#C8CCC4"), hexc("#6A6E66"), (-220, 0),
             (-170, 0), k=0.02, w=1)
    ctx.rectangle(60, -22, 10, 44)
    rgba(ctx, hexc("#3A3E36"))
    ctx.fill()
    ctx.restore()


def enemy_jet(ctx, x, y, s, ang=0.0, burn=0.6, t=0.0):
    """Generic grey delta fighter (no markings), nose to -x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    f = burn * (1 + 0.2 * math.sin(t * 40))
    ctx.move_to(200, -14)
    ctx.line_to(200 + 160 * f, 0)
    ctx.line_to(200, 14)
    ctx.close_path()
    rgba(ctx, hexc("#FFB040"), 0.9)
    ctx.fill()
    form(ctx, [(-260, 0), (-150, -22), (200, -22), (200, 22), (-150, 18)], hexc("#9A9EA6"), hexc("#3A3E46"), (0, -22), (0, 22), k=0.08, w=1.4)
    form(ctx, [(-60, 10), (150, 10), (190, 90), (130, 90)], hexc("#7A7E86"), hexc("#2A2E36"), (0, 10), (0, 90), k=0.0, w=1.2)
    form(ctx, [(110, -20), (190, -20), (200, -110), (170, -110)], hexc("#8A8E96"), hexc("#2A2E36"), (0, -110), (0, -20), k=0.0, w=1.2)
    form(ctx, [(-170, -18), (-90, -20), (-70, -36), (-150, -36)], hexc("#3A5A7A"), hexc("#0A1A2A"), (0, -36), (0, -18), k=0.1, w=1)
    ctx.restore()


def cruise(ctx, x, y, s, t=0.0):
    """Generic low-flying cruise missile, nose to -x, with small wings."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(160, -8)
    ctx.line_to(160 + 90 * (1 + 0.2 * math.sin(t * 40)), 0)
    ctx.line_to(160, 8)
    ctx.close_path()
    rgba(ctx, hexc("#FFB040"), 0.9)
    ctx.fill()
    form(ctx, [(-160, 0), (-120, -16), (160, -16), (160, 16), (-120, 16)], hexc("#B8B4AA"), hexc("#4A463E"), (0, -16), (0, 16), k=0.1, w=1.2)
    form(ctx, [(-10, 0), (50, 0), (70, 50), (30, 50)], hexc("#8A867E"), hexc("#3A362E"), (0, 0), (0, 50), k=0.0, w=1)
    ctx.restore()


def drone(ctx, x, y, s, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-70, 0), (-40, -16), (70, -12), (80, 0), (70, 12), (-40, 16)], hexc("#6A6A62"), hexc("#2A2A24"), (0, -16), (0, 16), k=0.1, w=1)
    form(ctx, [(-20, -10), (20, -10), (0, -110), (-10, -110)], hexc("#7A7A72"), hexc("#2A2A24"), (0, -110), (0, -10), k=0.0, w=1)
    form(ctx, [(-20, 10), (20, 10), (0, 110), (-10, 110)], hexc("#5A5A52"), hexc("#2A2A24"), (0, 10), (0, 110), k=0.0, w=1)
    circle(ctx, 76, 0, 10 + 4 * math.sin(t * 50), hexc("#C8C8C0"), 0.6)
    ctx.restore()


def scope(ctx, x, y, r, t, tracks=8, lock=-1, lock_u=0.0):
    """Big radar scope: range rings, sweep, track boxes; lock = index of the track the commander picks."""
    for dx, dy, c, a in ((12, 14, (0.02, 0.02, 0.02), 0.5), (0, 0, hexc("#2A2C28"), 1.0)):
        ctx.arc(x + dx, y + dy, r + 22, 0, math.tau)
        rgba(ctx, c, a)
        ctx.fill()
    ctx.arc(x, y, r, 0, math.tau)
    rgba(ctx, hexc("#06200F"))
    ctx.fill()
    for k in range(1, 5):
        ctx.new_sub_path()
        ctx.arc(x, y, r * k / 4, 0, math.tau)
        stroke(ctx, hexc("#3AE07A"), 2, 0.45)
    an = t * 2.2
    ctx.move_to(x, y)
    ctx.arc(x, y, r, an - 0.6, an)
    ctx.close_path()
    rgba(ctx, hexc("#3AE07A"), 0.3)
    ctx.fill()
    r_ = random.Random(9)
    pts = []
    for i in range(tracks):
        a_, d_ = r_.uniform(math.pi * 1.0, math.pi * 2.0), r_.uniform(0.35, 0.92)
        d_ = d_ - 0.05 * t % 0.3
        px, py = x + r * d_ * math.cos(a_), y + r * d_ * math.sin(a_)
        pts.append((px, py))
        circle(ctx, px, py, 7, hexc("#D8FFE4"))
        ctx.rectangle(px - 16, py - 16, 32, 32)
        stroke(ctx, hexc("#FF6A5A") if i == lock else hexc("#7AFFA8"), 3 if i == lock else 1.5, 0.9)
    if 0 <= lock < tracks and lock_u > 0:
        px, py = pts[lock]
        q = _ease(lock_u)
        line(ctx, [(x, y), (lerp(x, px, q), lerp(y, py, q))], hexc("#FF6A5A"), 5)
    return pts


# ============================================================ paper worlds
def sky(ctx, cols, seed=1, span=1000):
    pc.paper_sky(ctx, tuple(hexc(c) for c in cols), seed=seed, top=120, span=span)


def night_site(ctx, tq):
    sky(ctx, ("#04081A", "#0A1430", "#14244A", "#22345A"), seed=11)
    r = random.Random(12)
    for _ in range(50):
        circle(ctx, r.uniform(0, W), r.uniform(150, 1100), r.uniform(1.5, 3.5), (1, 1, 0.9), r.uniform(0.3, 0.8))
    pc.torn_layer(ctx, 1280, hexc("#1A1E26"), seed=13, amp=30, wave=0.008, jag=6, shadow=0.3)     # far ridge
    pc.torn_layer(ctx, 1460, hexc("#2A2A22"), seed=14, amp=10, jag=5, shadow=0.35)


def night_ground(ctx, y=1720):
    pc.torn_layer(ctx, y, hexc("#1C1C16"), seed=15, amp=10, jag=5, shadow=0.4)


def desert(ctx, tq):
    sky(ctx, ("#8AC0E8", "#B8D8F0", "#F0E4C8", "#F4D8A8"), seed=21)
    pc.disc(ctx, 860, 520, 70, "#FFF4C8")
    pc.torn_layer(ctx, 1240, hexc("#E0C08A"), seed=22, amp=26, wave=0.006, jag=5, shadow=0.25)
    pc.torn_layer(ctx, 1420, hexc("#D0A870"), seed=23, amp=16, jag=5, shadow=0.3)


def desert_front(ctx, y=1720):
    pc.torn_layer(ctx, y, hexc("#B88E58"), seed=24, amp=14, jag=5, shadow=0.35)
    for k in range(5):
        x0 = 100 + 220 * k
        line(ctx, [(x0, y + 40), (x0 - 20, y - 20)], hexc("#6A7A3A"), 4)
        line(ctx, [(x0, y + 40), (x0 + 24, y - 14)], hexc("#6A7A3A"), 4)


def layered_sky(ctx, tq, y_off=0.0):
    pc.paper_sky(ctx, tuple(hexc(c) for c in ("#1A2A5A", "#3A5A8A", "#7A9AC0", "#C8D8E8")), seed=31, top=120, span=1400)
    pc.torn_layer(ctx, 1500, hexc("#5A6A4A"), seed=32, amp=60, wave=0.008, jag=8, shadow=0.3)
    pc.torn_layer(ctx, 1640, hexc("#3E4A32"), seed=33, amp=40, wave=0.01, jag=6, shadow=0.35)
    for k, (y, lab_a) in enumerate(((560, 0.25), (1000, 0.2), (1380, 0.2))):
        line(ctx, [(-200, y), (1300, y)], (1, 1, 1), 3, lab_a)


def globe(ctx, x, y, r, tq):
    """Plain paper globe (no borders): ocean disc, latitude / longitude lines."""
    pc.disc(ctx, x, y, r, "#6A9AC8", lift=10)
    ctx.save()
    ctx.arc(x, y, r, 0, math.tau)
    ctx.clip()
    for k in range(-3, 4):
        yy = y + r * k / 4
        ctx.save()
        ctx.translate(x, yy)
        ctx.scale(1, 0.18)
        ctx.new_sub_path()
        ctx.arc(0, 0, r * math.sqrt(max(0.0, 1 - (k / 4) ** 2)), 0, math.tau)
        ctx.restore()
        stroke(ctx, (1, 1, 1), 2, 0.4)
    for k in range(-3, 4):
        ctx.save()
        ctx.translate(x + 30 * math.sin(tq * 0.3), y)
        ctx.scale(abs(k) / 3.5 + 0.02, 1)
        ctx.new_sub_path()
        ctx.arc(0, 0, r, 0, math.tau)
        ctx.restore()
        stroke(ctx, (1, 1, 1), 2, 0.3)
    ctx.restore()


def pin(ctx, x, y, col, a=1.0):
    ctx.move_to(x, y)
    ctx.curve_to(x - 40, y - 50, x - 40, y - 100, x, y - 100)
    ctx.curve_to(x + 40, y - 100, x + 40, y - 50, x, y)
    rgba(ctx, hexc(col), a)
    ctx.fill()
    circle(ctx, x, y - 70, 14, (1, 1, 1), a)


def cabin(ctx, tq):
    ctx.set_source_rgb(*hexc("#141A16"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(6):
        rrect(ctx, -60 + 200 * k, 560, 180, 760, 8)
        rgba(ctx, hexc("#1C241E"))
        ctx.fill()
    for k in range(10):
        circle(ctx, 40 + 110 * k, 600, 6, hexc("#FFB040") if (k + int(tq * 3)) % 4 == 0 else hexc("#3A4A3A"))
    form(ctx, [(-100, 1440), (1180, 1440), (1220, 1920), (-140, 1920)], hexc("#2E3A30"), hexc("#0A100C"), (0, 1440), (0, 1920), k=0.0, w=1.4)


def airbase(ctx, tq):
    sky(ctx, ("#8FC8F0", "#B8DCF4", "#E8F0F4", "#F4ECD8"), seed=51)
    pc.torn_layer(ctx, 1150, hexc("#9AAA7A"), seed=52, amp=10, jag=4, shadow=0.25)
    form(ctx, [(560, 1180), (620, 900), (760, 860), (900, 900), (960, 1180)], hexc("#A8A89A"), hexc("#5A5A4E"), (560, 860), (960, 1180),
         k=0.25, w=1.6)                                                                     # hardened aircraft shelter
    ctx.save()
    ctx.translate(760, 1180)
    ctx.scale(1, 0.9)
    ctx.new_sub_path()
    ctx.arc(0, 0, 150, math.pi, 0)
    ctx.restore()
    rgba(ctx, hexc("#2A2A26"))
    ctx.fill()
    pc.torn_layer(ctx, 1300, hexc("#6A6A66"), seed=53, amp=4, jag=2, shadow=0.3)            # runway / apron
    for k in range(8):
        line(ctx, [(-100 + 170 * k, 1400), (-20 + 170 * k, 1400)], (1, 1, 1), 8, 0.8)
    pc.torn_layer(ctx, 1520, hexc("#8A9A6A"), seed=54, amp=8, jag=4, shadow=0.3)


def town(ctx, tq):
    """Hospital, railway line and a temple under the sky (what the national shield is to cover)."""
    sky(ctx, ("#1A1440", "#3A2A6A", "#7A4A7A", "#E89A6A"), seed=61)
    pc.torn_layer(ctx, 1480, hexc("#4A4A3A"), seed=62, amp=8, jag=4, shadow=0.3)
    ctx.rectangle(120, 1180, 300, 300)                                                       # hospital
    rgba(ctx, hexc("#E8ECEE"))
    ctx.fill()
    for i in range(3):
        for j in range(3):
            ctx.rectangle(150 + 90 * i, 1260 + 70 * j, 50, 40)
            rgba(ctx, hexc("#FFE08A"))
            ctx.fill()
    ctx.rectangle(255, 1194, 30, 70)
    rgba(ctx, hexc("#2EA85A"))
    ctx.fill()
    ctx.rectangle(235, 1214, 70, 30)
    ctx.fill()
    form(ctx, [(700, 1480), (700, 1260), (760, 1220), (790, 1100), (820, 1220), (880, 1260), (880, 1480)], hexc("#E8B878"),
         hexc("#8A5A2A"), (700, 1100), (880, 1480), k=0.02, w=1.4)                            # temple shikhara
    line(ctx, [(790, 1100), (790, 1040)], hexc("#8A5A2A"), 4)
    ctx.move_to(790, 1040)
    ctx.line_to(840, 1056)
    ctx.line_to(790, 1072)
    ctx.close_path()
    rgba(ctx, SAFFRON)
    ctx.fill()
    pc.torn_layer(ctx, 1600, hexc("#5A5A4E"), seed=63, amp=4, jag=2, shadow=0.3)
    line(ctx, [(-100, 1630), (1200, 1630)], hexc("#2A2A26"), 6)
    for k in range(20):
        line(ctx, [(-100 + 70 * k, 1640), (-100 + 70 * k, 1660)], hexc("#3A3A34"), 6)
    tx = -900 + ((tq * 260) % 2400)                                                          # train
    for k in range(5):
        rrect(ctx, tx + 230 * k, 1520, 220, 100, 12)
        rgba(ctx, hexc("#2A5AA8") if k else hexc("#C83A2A"))
        ctx.fill()
        for j in range(3):
            rrect(ctx, tx + 230 * k + 20 + 66 * j, 1540, 46, 30, 4)
            rgba(ctx, hexc("#FFE08A"))
            ctx.fill()


def chakra(ctx, x, y, r, rot, a=1.0):
    """A torn-paper Sudarshan Chakra: a golden ring with teeth, spokes and a hub, spinning."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    n = 24
    ctx.move_to(r * 1.18, 0)
    for k in range(n * 2 + 1):
        an = k * math.pi / n
        rr = r * (1.18 if k % 2 == 0 else 1.0)
        ctx.line_to(rr * math.cos(an), rr * math.sin(an))
    ctx.close_path()
    rgba(ctx, hexc("#FFB020"), a)
    ctx.fill()
    ctx.new_sub_path()
    ctx.arc(0, 0, r * 0.82, 0, math.tau)
    rgba(ctx, hexc("#FFE08A"), a)
    ctx.fill()
    for k in range(12):
        an = k * math.tau / 12
        line(ctx, [(r * 0.16 * math.cos(an), r * 0.16 * math.sin(an)), (r * 0.8 * math.cos(an), r * 0.8 * math.sin(an))],
             hexc("#C87A10"), 8, a)
    circle(ctx, 0, 0, r * 0.18, hexc("#C87A10"), a)
    circle(ctx, 0, 0, r * 0.08, hexc("#FFF4C8"), a)
    ctx.restore()


def dome(ctx, x, y, r, a=0.35):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.75)
    ctx.new_sub_path()
    ctx.arc(0, 0, r, math.pi, 0)
    ctx.close_path()
    ctx.restore()
    rgba(ctx, hexc("#8FD8FF"), a)
    ctx.fill_preserve()
    stroke(ctx, hexc("#D8F4FF"), 8, 0.8)
    for k in range(1, 4):
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(k / 4, 0.75)
        ctx.new_sub_path()
        ctx.arc(0, 0, r, math.pi, 0)
        ctx.restore()
        stroke(ctx, hexc("#D8F4FF"), 3, 0.4)


def calendar_slip(ctx, x, y, top, mid, rot=-0.04, sc=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(sc, sc)
    ctx.rectangle(-230, -120, 460, 240)
    ctx.set_source_rgb(*hexc("#FFF8EA"))
    ctx.fill()
    ctx.rectangle(-230, -120, 460, 76)
    ctx.set_source_rgb(*hexc("#2A3650"))
    ctx.fill()
    text(ctx, top, 0, -82, 46, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, mid, 0, 30, 84, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def air_burst(ctx, x, y, q):
    """Paper fireball in the sky, q 0..1: it grows, then stays as a smoky glow (never fades to nothing)."""
    if q <= 0:
        return
    g = _ease(min(q * 2.5, 1.0))
    pc.rays(ctx, x, y, 14, 140 + 420 * g, "#FFD27A", "#FF8A3A", rot=q, a=0.5 * (1 - 0.5 * q))
    r_ = random.Random(5)
    for k in range(9):
        an = k * math.tau / 9 + r_.uniform(-0.2, 0.2)
        d_ = (90 + 120 * q) * g
        circle(ctx, x + d_ * math.cos(an), y + d_ * math.sin(an) + 60 * q, (70 + 40 * r_.random()) * g, hexc("#5A524A"), 0.35 + 0.4 * q)
    for rr, c in ((210, "#FF6A2A"), (150, "#FFB040"), (90, "#FFE08A"), (40, "#FFFFF0")):
        circle(ctx, x, y, rr * g * (1 - 0.25 * q), hexc(c), 0.95 - 0.35 * q)


def streak(ctx, x0, y0, x1, y1, u, col="#FF6A3A", w=8):
    """An incoming object's fiery trail, head at u along the path."""
    hx, hy = lerp(x0, x1, u), lerp(y0, y1, u)
    tx, ty = lerp(x0, x1, max(0.0, u - 0.25)), lerp(y0, y1, max(0.0, u - 0.25))
    line(ctx, [(tx, ty), (hx, hy)], hexc(col), w, 0.7)
    glow(ctx, hx, hy, 40, hexc("#FFD27A"), 0.8)
    circle(ctx, hx, hy, w, (1, 1, 0.9))


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: night site, the launcher and the radar already there; streaks come in from the top left; on TRUCK the
    four tubes rise to vertical and the radar panel lights; on S-CHAAR the camera pushes in on the launcher."""
    accent = RED

    def beats(self, d):
        return {"t": self.cue("TRUCK", d * 0.40), "s": self.cue("S-CHAAR", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "alarm"), (b["t"], "whoosh"), (b["s"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        elev = _ease((tq - b["t"]) / 1.2)
        push = _ease((tq - b["s"]) / 0.9)
        sx, sy = pc.shake(tq, b["s"], amp=14)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(540, 560, push), lerp(1150, 1300, push), lerp(1.0, 1.25, push), k=push, ay=1200)
        night_site(ctx, tq)
        for i in range(3):
            u = ((tq * 0.28 + i * 0.33) % 1)
            streak(ctx, -100 + 160 * i, 220 + 60 * i, 700 + 120 * i, 900 + 40 * i, u)
        piece(ctx, lambda: panel_radar(ctx, 840, 1560, 0.62, tq, glow_=elev), 840, tq, s=0.62, w=320, h=760, feet=1560, seed=1)
        piece(ctx, lambda: launcher(ctx, 420, 1700, 0.85, elev=elev), 420, tq, s=0.85, w=440, h=700, feet=1700, seed=2)
        night_ground(ctx, 1760)
        ctx.restore()
        man(ctx, 975, 1990, 0.6, tq, "rs_crew", pose="attention" if tq < b["t"] else ("point" if tq < b["s"] else "salute"),
            mood="fear" if tq < b["t"] else "firm", flip=True, seed=30, look=(400, 300))
        pc.bits(ctx, tq, n=14, seed=3, cols=("#FFD27A", "#FF8A4A"), fall=-30, drift=30, size=(3, 7), y0=900, y1=1700, a=0.6)
        pc.pulse(ctx, (tq - b["s"]) / 0.6, a=0.4)
        pc.label(ctx, 540, 330, ["JET?", "DRONE?", "MISSILE?"], t - 0.05, red=("MISSILE?",), size=84, seed=1)
        pc.label(ctx, 540, 470, ["S-400"], t - b["s"], red=("S-400",), size=110, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Khatra(Cued):
    """The sky in three layers: a jet streaks high, the camera tilts down to a cruise missile hugging the hills, then
    small drones low; three red rings mark them together on SAATH."""
    accent = RED

    def beats(self, d):
        return {"j": self.cue("JET", d * 0.22), "a": self.cue("SAATH", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["j"], "whoosh"), (b["a"], "alarm")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        tilt = _ease((tq - b["j"]) / max(b["a"] - b["j"], 0.4))
        wide = _ease((tq - b["a"]) / 0.6)
        ctx.save()
        z = lerp(lerp(1.35, 1.35, tilt), 1.0, wide)
        pc.cam(ctx, 540, lerp(lerp(700, 1300, tilt), 1000, wide), z, k=1.0, ay=1000)
        layered_sky(ctx, tq)
        jx = lerp(1200, -300, (tq * 0.22) % 1)
        pc.cutout(ctx, lambda: enemy_jet(ctx, jx, 690, 0.8, t=tq), edge=5)
        cx = lerp(1300, -300, (tq * 0.16 + 0.3) % 1)
        pc.cutout(ctx, lambda: cruise(ctx, cx, 1400 + 10 * math.sin(tq * 3), 1.0, t=tq), edge=4)
        for k in range(3):
            dx = lerp(1250, -200, (tq * 0.1 + k * 0.12) % 1)
            pc.cutout(ctx, lambda dx=dx, k=k: drone(ctx, dx, 980 + 70 * k + 12 * math.sin(tq * 4 + k), 0.8, t=tq), edge=4)
        if wide > 0:
            for (rx, ry) in ((jx, 690), (cx, 1400), (lerp(1250, -200, (tq * 0.1 + 0.12) % 1), 1050)):
                ctx.new_sub_path()
                ctx.arc(rx, ry, 140, 0, math.tau)
                stroke(ctx, hexc("#FF3A2A"), 10, 0.9 * wide)
        ctx.restore()
        pc.pulse(ctx, (tq - b["a"]) / 0.6, a=0.35)
        if tq < b["a"]:
            pc.label(ctx, 540, 330, ["JET", "UPAR"], t - b["j"], red=("JET",), size=100, seed=3)
            pc.label(ctx, 540, 470, ["MISSILE", "NEECHE"], t - b["j"] - 1.2, red=("MISSILE",), size=80, bg="#FFF2D0", seed=4)
        else:
            pc.label(ctx, 540, 330, ["SAB", "EK", "SAATH"], t - b["a"], red=("SAATH",), size=100, seed=5)
        pc.tear_in(ctx, t, col="#0A1430", seed=31)
        pc.grain(ctx)


class Sauda(Cued):
    """A plain paper globe on a desk: pins for RUSSIA and BHARAT, a dotted route draws from one to the other, the
    5 OCT 2018 slip drops in; then the officer at the right points: 'air defence for vulnerable points'."""
    accent = SKY

    def beats(self, d):
        return {"r": self.cue("ROOS", d * 0.25), "s": self.cue("SANSAD", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "tick"), (b["r"], "whoosh"), (b["s"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        route = _ease((tq - b["r"]) / 1.4)
        ctx.save()
        pc.cam(ctx, lerp(540, 600, clamp(tq / max(d, 0.1))), 1000, lerp(1.0, 1.1, clamp(tq / max(d, 0.1))), k=0.0)
        ctx.set_source_rgb(*hexc("#2A2420"))
        ctx.rectangle(-900, -900, W + 1800, H + 1800)
        ctx.fill()
        for k in range(8):
            line(ctx, [(-200, 560 + 120 * k), (1300, 560 + 120 * k)], hexc("#3A322A"), 3)
        pc.torn_layer(ctx, 1500, hexc("#6A4A30"), seed=41, amp=6, jag=3, shadow=0.4)             # desk
        globe(ctx, 520, 1060, 380, tq)
        ru, inn = (560, 820), (520, 1160)
        pin(ctx, *ru, "#C8323A")
        pin(ctx, *inn, "#FF9933")
        pc.paper_label(ctx, ru[0] + 170, ru[1] - 70, ["RUSSIA"], size=40, bg=hexc("#F2E2BE"), seed=42, rot=0.02)
        pc.paper_label(ctx, inn[0] - 180, inn[1] - 70, ["BHARAT"], size=40, bg=hexc("#F2E2BE"), seed=43, rot=-0.02)
        if route > 0:
            pts = []
            for k in range(int(30 * route) + 1):
                q = k / 30
                pts.append((lerp(ru[0], inn[0], q) + 220 * math.sin(math.pi * q), lerp(ru[1] - 60, inn[1] - 60, q)))
            for k in range(0, len(pts) - 1, 2):
                line(ctx, [pts[k], pts[k + 1]], hexc("#FFD27A"), 7)
        if tq > b["s"] - 0.3:
            man(ctx, 905, 1990, 0.8, tq, "rs_official", pose="point" if tq > b["s"] + 0.3 else "stand", mood="calm", flip=True, seed=4,
                enter=b["s"] - 0.3, side=1)
        man(ctx, 170, 1990, 0.8, tq, "rs_cmdr", pose="behind" if tq < b["s"] else "attention", mood="firm", flip=False, seed=5)
        ctx.restore()
        if b["r"] - 0.2 < tq < b["s"] + 0.2:
            pc.cutout(ctx, lambda: calendar_slip(ctx, 540, 1730, "SAUDA", "5 OCT 2018", sc=0.8), edge=6)
        pc.label(ctx, 540, 330, ["RUSSIA", "SE", "SAUDA"], t - b["r"], red=("SAUDA",), size=92, seed=6)
        pc.label(ctx, 540, 470, ["AHAM", "THIKAANE", "SURAKSHIT"], t - b["s"], red=("SURAKSHIT",), size=68, bg="#FFF2D0", seed=7)
        pc.tear_in(ctx, t, col="#140E0A", seed=32)
        pc.grain(ctx)


class Battery(Cued):
    """Desert site by day: the camera pans from the radar to the command post to the launchers; on KILOMETER range rings
    spread across the ground from the site; a small tag says the figure is a reported one."""
    accent = GOLD

    def beats(self, d):
        return {"k": self.cue("KILOMETER", d * 0.60), "b": self.cue("BATAAYI", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "beep"), (b["b"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        pan = _ease(tq / max(b["k"], 0.1))
        wide = _ease((tq - b["k"]) / 0.8)
        ctx.save()
        pc.cam(ctx, lerp(lerp(300, 1200, pan), 900, wide), lerp(1400, 1420, wide), lerp(1.2, 0.72, wide), k=1.0, ay=1300)
        desert(ctx, tq)
        if wide > 0:
            for k in range(4):
                q = clamp(wide * 1.2 - k * 0.15)
                ctx.save()
                ctx.translate(900, 1640)
                ctx.scale(1, 0.22)
                ctx.new_sub_path()
                ctx.arc(0, 0, 400 + 700 * k * q, 0, math.tau)
                ctx.restore()
                stroke(ctx, hexc("#D8281E"), 12, 0.8 * q)
        piece(ctx, lambda: panel_radar(ctx, 300, 1620, 0.7, tq, glow_=1.0), 300, tq, s=0.7, w=320, h=760, feet=1620, seed=6)
        piece(ctx, lambda: command_post(ctx, 820, 1640, 0.7, tq), 820, tq, s=0.7, w=320, h=600, feet=1640, seed=7)
        for i, lx in enumerate((1360, 1880)):
            piece(ctx, lambda lx=lx: launcher(ctx, lx, 1680, 0.75, elev=1.0), lx, tq, s=0.75, w=440, h=700, feet=1680, seed=8 + i)
        man(ctx, 1090, 1700, 0.42, tq, "rs_crew", pose="point" if pan > 0.5 else "stand", mood="firm", flip=False, seed=12)
        man(ctx, 560, 1690, 0.42, tq, "rs_tech", pose="show" if wide > 0.3 else "stand", mood="speak", flip=True, seed=29)
        desert_front(ctx, 1760)
        ctx.restore()
        pc.bits(ctx, tq, n=16, seed=13, cols=("#E8D2A0", "#C8A870"), fall=20, drift=120, size=(3, 7), y0=1300, y1=1800, a=0.6)
        pc.label(ctx, 540, 330, ["RADAR", "+", "LAUNCHER"], t - 0.05, red=("RADAR",), size=86, seed=8)
        pc.label(ctx, 540, 470, ["~400", "KM"], t - b["k"], red=("~400",), size=100, bg="#FFF2D0", seed=9)
        pc.label(ctx, 540, 1740, ["MEDIA", "REPORTS"], t - b["b"], size=46, bg="#F2E2BE", seed=10, rot=0.02)
        pc.tear_in(ctx, t, col="#2A2018", seed=33)
        pc.grain(ctx)


class Radar(Cued):
    """Command cabin: the radar scope full of tracks, the operator in his headset at the console; on POST the commander
    points, one track turns red and a line runs from it to the launcher icon."""
    accent = SKY

    def beats(self, d):
        return {"p": self.cue("POST", d * 0.35), "m": self.cue("KAUN", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "beep"), (b["p"], "beep"), (b["m"], "zap")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1000, lerp(1.0, 1.15, clamp(tq / max(d, 0.1))), k=0.0)
        cabin(ctx, tq)
        lock = 3 if tq > b["p"] else -1
        pc.cutout(ctx, lambda: scope(ctx, 540, 900, 330, tq, tracks=9, lock=lock, lock_u=(tq - b["m"]) / 0.6), edge=8)
        if tq > b["m"]:
            q = _ease((tq - b["m"]) / 0.6)

            def icon():
                ctx.save()
                ctx.translate(860, 760)
                ctx.scale(0.22, 0.22)
                launcher(ctx, 0, 0, 1.0, elev=1.0)
                ctx.restore()
            pc.cutout(ctx, icon, edge=5)
            line(ctx, [(540, 900), (lerp(540, 840, q), lerp(900, 700, q))], hexc("#FF6A5A"), 6, 0.9)
        man(ctx, 300, 2120, 1.0, tq, "rs_op", pose="stand" if tq < b["p"] * 0.5 else "point", mood="firm", flip=False, seed=13,
            front=lambda: headset(ctx))
        man(ctx, 820, 2100, 0.95, tq, "rs_cmdr", pose="behind" if tq < b["p"] else ("point" if tq < b["m"] + 0.6 else "attention"),
            mood="firm", flip=True, seed=14)
        ctx.restore()
        pc.label(ctx, 540, 330, ["AASMAAN", "PAR", "NAZAR"], t - 0.05, red=("NAZAR",), size=88, seed=11)
        pc.label(ctx, 540, 470, ["KIS", "PAR", "KAUN?"], t - b["m"], red=("KAUN?",), size=86, bg="#FFF2D0", seed=12)
        pc.tear_in(ctx, t, col="#0A0E0A", seed=34)
        pc.grain(ctx)


class Launch(Cued):
    """Close on the launcher at night: a tube cap blows, the missile pops straight up in smoke, its motor lights and it
    pitches over; cut wide: it meets the incoming missile in the sky - blast, burning bits."""
    accent = RED

    def beats(self, d):
        return {"m": self.cue("MUDTI", d * 0.45), "k": self.cue("KHATRE", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "thud"), (0.5, "whoosh"), (b["k"] + 0.6, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["k"]:
            pop = clamp((tq - 0.15) / 0.5)
            lit = tq > 0.6
            turn = _ease((tq - b["m"]) / 0.8)
            sx, sy = pc.shake(tq, 0.15, amp=18)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 400, lerp(1300, 900, _ease(tq / max(b["k"], 0.1))), 1.15, k=1.0, ay=1100)
            night_site(ctx, tq)
            piece(ctx, lambda: launcher(ctx, 520, 1740, 1.1, elev=1.0, smoke=pop, empty=1), 520, tq, s=1.1, w=440, h=760, feet=1740, seed=15)
            night_ground(ctx, 1780)
            my = lerp(1150, 200, clamp((tq - 0.15) / max(b["k"] - 0.15, 0.3)) ** 1.3)
            mx = 520 - 360 * 1.1 + 900 * turn ** 1.5
            if tq > 0.15:
                aw.smoke(ctx, tq, mx, my + 300, -40 * turn, 900, n=12, r=46, col="#E8E4DC", a=0.7, fire=False)
                pc.cutout(ctx, lambda: sam(ctx, mx, my, 0.9, -math.pi / 2 + 1.1 * turn, burn=1.0 if lit else 0.0, t=tq), edge=5)
            ctx.restore()
            man(ctx, 900, 2060, 0.72, tq, "rs_crew", pose="point" if tq > 0.6 else "attention", mood="firm", flip=True, seed=16)
            pc.label(ctx, 540, 330, ["SEEDHA", "UPAR"], t - 0.1, red=("UPAR",), size=104, seed=13)
            pc.label(ctx, 540, 470, ["PHIR", "MUDTI", "HAI"], t - b["m"], red=("MUDTI",), size=84, bg="#FFF2D0", seed=14)
        else:
            u = tq - b["k"]
            meet = 0.6
            hit = u - meet
            sx, sy = pc.shake(tq, b["k"] + meet, amp=26)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 900, lerp(1.0, 1.12, clamp(u / 2)), k=0.0)
            night_site(ctx, tq)
            if hit < 0:
                q = u / meet
                streak(ctx, -100, 300, 600, 820, lerp(0.55, 1.0, q), w=10)
                pc.cutout(ctx, lambda: sam(ctx, lerp(1100, 640, q), lerp(1300, 840, q), 0.55, math.pi + 0.8, burn=1.0, t=tq), edge=4)
            line(ctx, [(330, 1600), (420, 1250), (560, 1000), (620, 900)], hexc("#E8E4DC"), 26, 0.35)
            air_burst(ctx, 620, 900, clamp(hit / 2.0))
            if hit > 0:
                pc.bits(ctx, tq, n=26, seed=17, cols=("#FFD27A", "#FF6A2A", "#3A3A3A"), fall=260, drift=80, y0=700, y1=1500,
                        a=max(0.35, 1 - hit * 0.5))
            piece(ctx, lambda: launcher(ctx, 380, 1720, 0.55, elev=1.0, empty=1), 380, tq, s=0.55, w=440, h=760, feet=1720, seed=28)
            night_ground(ctx, 1740)
            ctx.restore()
            man(ctx, 890, 2040, 0.68, tq, "rs_crew", pose="point" if hit < 0.2 else "cheer", mood="firm" if hit < 0.2 else "smile",
                flip=True, seed=31)
            pc.pulse(ctx, hit / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["KHATRE", "KI", "OR"], u, red=("KHATRE",), size=96, seed=15)
            pc.tear_in(ctx, u, col="#04081A", seed=35)
        pc.grain(ctx)


class Sindoor(Cued):
    """An airbase by day, May 2025: the hardened shelter, a Su-30MKI on the apron, an S-400 launcher with tubes up behind;
    the air warriors stand at ease, then cheer on SURAKSHIT."""
    accent = GOLD

    def beats(self, d):
        return {"a": self.cue("ADAMPUR", d * 0.22), "s": self.cue("S-CHAAR", d * 0.45), "k": self.cue("SURAKSHIT", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["a"], "tick"), (b["s"], "beep"), (b["k"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ok = tq > b["k"]
        ctx.save()
        pc.cam(ctx, lerp(540, 600, clamp(tq / max(d, 0.1))), 1300, lerp(1.0, 1.12, clamp(tq / max(d, 0.1))), k=0.0)
        airbase(ctx, tq)
        piece(ctx, lambda: launcher(ctx, 220, 1240, 0.42, elev=1.0), 220, tq, s=0.42, w=440, h=700, feet=1240, seed=18)
        pc.cutout(ctx, lambda: flanker_side(ctx, 620, 1360, 620, 0.0, tq, burner=0.0, c=FLANKER), edge=6)
        if tq > b["s"]:
            dome(ctx, 540, 1400, lerp(200, 900, _ease((tq - b["s"]) / 1.2)), a=0.18)
        man(ctx, 190, 2150, 0.86, tq, "rs_airwoman", pose="cheer" if ok else ("attention" if tq > b["a"] else "stand"),
            mood="smile" if ok else "firm", flip=False, seed=19)
        man(ctx, 520, 2170, 0.86, tq, "rs_tech", pose="cheer" if ok else "stand", mood="smile" if ok else "calm", flip=False, seed=20)
        man(ctx, 880, 2150, 0.88, tq, "rs_cmdr", pose="salute" if ok else ("point" if tq > b["s"] else "behind"), mood="firm", flip=True,
            seed=21)
        ctx.restore()
        if ok:
            pc.bits(ctx, tq, n=20, seed=22, cols=("#FF9933", "#FFFFFF", "#138808"), fall=140, y0=600, y1=1400, a=0.8)
        pc.label(ctx, 540, 330, ["OPERATION", "SINDOOR"], t - 0.05, red=("SINDOOR",), size=92, seed=16)
        if tq < b["k"]:
            pc.label(ctx, 540, 470, ["ADAMPUR", "MAY", "2025"], t - b["a"], red=("ADAMPUR",), size=76, bg="#FFF2D0", seed=17)
        else:
            pc.label(ctx, 540, 470, ["AIRBASE", "SURAKSHIT"], t - b["k"], red=("SURAKSHIT",), size=76, bg="#FFF2D0", seed=18)
        pc.tear_in(ctx, t, col="#2A2018", seed=36)
        pc.grain(ctx)


class Twist(Cued):
    """A torn-paper Sudarshan Chakra spins in the dusk sky; on MISSION it drops lower and a shield dome spreads over a
    hospital, a train and a temple; 2035."""
    accent = SAFFRON

    def beats(self, d):
        return {"m": self.cue("MISSION", d * 0.40), "y": self.cue("PAINTEES", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["m"], "shankh"), (b["y"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        drop = _ease((tq - b["m"]) / 1.0)
        spread = _ease((tq - b["m"] - 0.3) / 1.4)
        ctx.save()
        pc.cam(ctx, 540, lerp(900, 1250, drop), lerp(1.3, 1.0, drop), k=1.0, ay=lerp(900, 1100, drop))
        town(ctx, tq)
        if spread > 0:
            dome(ctx, 540, 1500, 120 + 760 * spread, a=0.25)
        cy = lerp(900, 840, drop)
        glow(ctx, 540, cy, 320, hexc("#FFD27A"), 0.4)
        pc.cutout(ctx, lambda: chakra(ctx, 540, cy, lerp(220, 150, drop), tq * 2.4), edge=7)
        ctx.restore()
        man(ctx, 985, 2060, 0.6, tq, "rs_official", pose="stand" if tq < b["y"] else "show", mood="awe", flip=True, seed=32,
            look=(540, 700))
        pc.bits(ctx, tq, n=18, seed=23, cols=("#FFD27A", "#FFF2D0"), fall=50, drift=60, y0=500, y1=1300, a=0.7)
        pc.pulse(ctx, (tq - b["y"]) / 0.6, col=(1.0, 0.75, 0.2), a=0.35)
        pc.label(ctx, 540, 330, ["SUDARSHAN", "CHAKRA"], t - 0.05, red=("CHAKRA",), size=92, seed=19)
        if tq < b["y"]:
            pc.label(ctx, 540, 470, ["AB", "EK", "MISSION"], t - b["m"], red=("MISSION",), size=80, bg="#FFF2D0", seed=20)
        else:
            pc.label(ctx, 540, 470, ["2035", "TAK", "KAVACH"], t - b["y"], red=("2035",), size=80, bg="#FFF2D0", seed=21)
        pc.tear_in(ctx, t, col="#140A20", seed=37)
        pc.grain(ctx)


class End(Cued):
    """Dawn at the site: the launcher with tubes up, radar turning; the crew and the commander salute; the question card."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("AAPKE", d * 0.40), "c": self.cue("POORI", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["q"], "tick"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1400, lerp(1.08, 1.0, _ease(tq / 1.5)), k=0.0)
        sky(ctx, ("#F6C886", "#F0A062", "#E8B878", "#C8D8E8"), seed=71)
        pc.rays(ctx, 540, 1250, 20, 1200, "#FFD27A", "#FFF2D0", rot=tq * 0.08, a=0.22)
        pc.torn_layer(ctx, 1260, hexc("#D8B07A"), seed=72, amp=20, jag=5, shadow=0.25)
        piece(ctx, lambda: panel_radar(ctx, 860, 1450, 0.5, tq, glow_=0.6), 860, tq, s=0.5, w=320, h=760, feet=1450, seed=24)
        piece(ctx, lambda: launcher(ctx, 380, 1480, 0.6, elev=1.0), 380, tq, s=0.6, w=440, h=700, feet=1480, seed=25)
        pc.torn_layer(ctx, 1520, hexc("#B88E58"), seed=73, amp=14, jag=5, shadow=0.35)
        man(ctx, 200, 2160, 0.92, tq, "rs_crew", pose="salute" if tq > 0.5 else "attention", mood="firm", flip=False, seed=26)
        man(ctx, 880, 2160, 0.92, tq, "rs_cmdr", pose="point" if tq > b["c"] else ("salute" if tq > 0.8 else "stand"), mood="firm",
            flip=True, seed=27)
        ctx.restore()
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["PEHLE", "DHAAL"], t - 0.05, red=("DHAAL",), size=104, seed=22)
            pc.label(ctx, 540, 470, ["PHIR", "TALWAAR"], t - 0.5, red=("TALWAAR",), size=84, bg="#FFF2D0", seed=23)
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("AGLI DHAAL", "KAISI HO?"),
                    suggestions=("POORI DESI", "SAATH MILKAR"), y=640)
        pc.grain(ctx)
        if t > d - 0.25:
            v = clamp((t - (d - 0.25)) / 0.25)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook(), Khatra(), Sauda(), Battery(), Radar(), Launch(), Sindoor(), Twist(), End()]
SCENE_CLASSES = {"hook": Hook, "khatra": Khatra, "sauda": Sauda, "battery": Battery, "radar": Radar, "launch": Launch,
                 "sindoor": Sindoor, "twist": Twist, "end": End}

UPLOAD = {
    "titles": [
        "S-400 Sudarshan Chakra: Talwaar Se Pehle Dhaal #shorts",
        "S-400 Air Defence Kaise Kaam Karta Hai? #shorts",
        "Mission Sudarshan Chakra: S-400 Se 2035 Kavach Tak #shorts",
    ],
    "thumb_text": "ASMAAN KA PEHRA",
    "queries": ["s400 sudarshan chakra", "s400 air defence", "s400 india"],
    "description": (
        "S400 Sudarshan Chakra: S400 air defence India mein kaise kaam karta hai - radar, command post aur launcher.\n\n"
        "5 October 2018 ko Bharat ne Russia se S-400 ka sauda kiya; sarkaar ne Lok Sabha mein bataya ki yeh ahem thikaanon "
        "(Vulnerable Areas / Points) ko air defence dega. 13 May 2025 ko Adampur mein PM ne kaha ki Operation Sindoor mein S-400 "
        "jaise systems ne air defence ko abhootpurv taakat di aur airbase surakshit rahe. 15 Aug 2025 ko Mission Sudarshan "
        "Chakra ka ailaan hua: 2035 tak desh bhar ke liye desi suraksha kavach.\n\n"
        "Note: S-400 ko 'Sudarshan Chakra' kehna aur ~400 km range media reports mein hai, official releases mein nahi.\n\n"
        "Sources: PIB / Ministry of Defence - 2 Jan 2019 (Lok Sabha reply, S-400 contract); PIB / PMO - 13 May 2025 "
        "(Adampur Air Base address), 15 Aug 2025 (Independence Day, Mission Sudarshan Chakra).\n\n"
        "Aapke hisaab se agli dhaal kaisi ho: poori desi, ya doston ke saath milkar? Comment mein likhiye."
    ),
    "tags": ["s400", "s400 sudarshan chakra", "s400 india", "air defence", "mission sudarshan chakra", "indian air force",
             "operation sindoor", "reality shift"],
    "hashtags": ["#Shorts", "#S400", "#IndianAirForce"],
    "pinned_comment": "Agli dhaal kaisi ho: poori desi, ya doston ke saath milkar? Aapka jawab?",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 520, 1250, 1.2, k=1.0, ay=1200)
    night_site(ctx, tq)
    for i in range(3):
        streak(ctx, -100 + 160 * i, 220 + 60 * i, 700 + 120 * i, 900 + 40 * i, 0.7 - 0.15 * i)
    sam_x, sam_y = 250, 770
    aw.smoke(ctx, tq, sam_x, sam_y + 260, 0, 700, n=12, r=46, col="#E8E4DC", a=0.7, fire=False)
    pc.cutout(ctx, lambda: sam(ctx, sam_x, sam_y, 0.85, -math.pi / 2 + 0.3, burn=1.0, t=tq), edge=5)
    piece(ctx, lambda: panel_radar(ctx, 860, 1560, 0.62, tq, glow_=1.0), 860, tq, s=0.62, w=320, h=760, feet=1560, seed=1)
    piece(ctx, lambda: launcher(ctx, 440, 1700, 0.9, elev=1.0, smoke=0.6, empty=1), 440, tq, s=0.9, w=440, h=700, feet=1700, seed=2)
    night_ground(ctx, 1760)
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
    big("ASMAAN KA", 230, 150, (1, 1, 1), 16)
    big("PEHRA", 410, 190, hexc("#FF5A50"), 20)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.s400_sudarshan")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
