"""Reality Shift Short - "HAL Rudra: Pahadon Mein Upar Se Ek Aankh" (~55 s, 7 scenes). PAPER CUT-OUT.

Slot: Thu 24 Dec 2026 #2 (Reality Shift Defence Tech). Rebuilt 23 Dec 2026 to the channel standard: the Rudra (ALH Mk IV)
itself is drawn - Dhruv body with the big cabin windows, engines on top, end-plate tail, skids, the nose EO ball, the
20 mm chin turret that turns, stub wings with rocket pods and missiles, spinning main and tail rotors. No subtitles
(LEGO caption "none"), torn-paper labels only, every scene moves.

  1. hook     - Himalayan valley at dusk: a tank hides behind a ridge; the Rudra rises over the far ridge, its EO beam finds it
  2. khatra   - High pass: thin air (breath puffs), a narrow road; an enemy armour column crawls round the bend; jawan watches
  3. dhruv    - HAL hangar: a plain Dhruv; the weapons go on, it becomes the camouflaged Rudra; HAL engineer, Army + IAF officers
  4. hathiyar - Over the valley: the turret swings and fires tracers, a rocket salvo, a guided missile; "900 KG" stores
  5. aankh    - Cockpit close-up: the pilot turns his head and the chin turret follows; night: infrared view, missile warning, flares
  6. helina   - High-altitude range, 11 Apr 2022: an ALH fires HELINA, it flies to the target tank, hit; scientist and officer cheer
  7. end      - Golden ridge at dawn: two Rudras fly past, the pilot and the jawan salute; torn-paper poll card

Facts (see SOURCES): HAL - Rudra is the Advanced Light Helicopter Mk IV, the armed version of the ALH (Dhruv), designed
for the Indian Army and Air Force: turret gun with ballistic computer (20 mm, nose-mounted), rocket system, air-to-air
missiles, ATGM; EW suite (RWR, LWR, MWR), flare and chaff dispenser; EO system with FLIR / CCD camera, LRF/LD; Helmet
Pointing System / helmet mounted sight; external stores up to 900 kg (4 rocket pods or 2 air-to-air or 4 air-to-ground
missiles). PIB, 11 Apr 2022: HELINA flight-tested from an ALH at high-altitude ranges, engaging a simulated tank target.
PIB, 24 Jan 2021: HELINA has a range of 7 km, designed for the weaponised ALH. PIB, 10 Jan 2023: DAC AoN for HELINA for ALH.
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
from core.figures import form, mix, person, soft, stroke, tube
from shorts.apache_vs_prachand import main_rotor, missile, rocket_pod, tail_rotor
from shorts.chabahar import Cued

TOPIC = "HAL RUDRA ALH WSI ATTACK HELICOPTER INDIAN ARMY"
OUTPUTS = {"edge": "rudra_helicopter_short.mp4", "files": "rudra_helicopter_short.mp4"}
LEGO = {"header": "paper_tag", "caption": "none", "transition": "paper_fold", "palette": "khaki", "ending": "paperpoll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 122
MUSIC_STYLE = "ambient"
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
    "HAL, 'Rudra - Advanced Light Helicopter (ALH) Mk IV' (HAL R&D capabilities brochure, hal-india.co.in, and the HAL "
    "Rudra product page): the armed version of the ALH, designed for the Indian Army and Air Force; turret gun system "
    "with ballistic computer (20 mm nose-mounted turret gun), rocket system, air-to-air missile system, ATGM system; EW "
    "suite (RWR, LWR, MWR), flare and chaff dispenser; EO system (FLIR / CCD camera, LRF/LD); Helmet Pointing System and "
    "helmet mounted sight; external stores up to 900 kg.",
    "PIB / Ministry of Defence, 11 Apr 2022 (Release ID 1815644): HELINA successfully flight-tested at high-altitude "
    "ranges from an Advanced Light Helicopter, engaging a simulated tank target; Imaging Infra-Red seeker, Lock on Before "
    "Launch.",
    "PIB / Ministry of Defence, 24 Jan 2021 (Release ID 1691896): HELINA is a 3rd generation fire-and-forget missile with "
    "a range of 7 km, designed for the weaponised version of the ALH.",
    "PIB / Ministry of Defence, 10 Jan 2023 (Release ID 1890058): DAC accorded AoN for HELINA ATGMs, launchers and support "
    "equipment to be integrated on the ALH.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Himalayan valley: a tank hides behind a ridge; the Rudra rises, its EO beam finds it",
       [("पहाड़ की आड़ में छिपा टैंक, ज़मीन से नहीं दिखता...", "PAHAAD KI AAD MEIN CHHIPA TANK, ZAMEEN SE NAHI DIKHTA..."),
        ("पर ऊपर से एक आंख उसे ढूंढ रही है।", "PAR OOPAR SE EK AANKH USE DHOONDH RAHI HAI."),
        ("ये है एचएएल रुद्र।", "YE HAI HAL RUDRA.")], "hook", RED),
    _s("khatra", "High pass: thin air, narrow road, enemy armour column round the bend; a jawan watches",
       [("ऊंचे पहाड़ों में हवा पतली होती है, घाटियां तंग।", "OONCHE PAHAADON MEIN HAWA PATLI HOTI HAI, GHAATIYAN TANG."),
        ("ज़मीन के रास्ते धीमे हैं,", "ZAMEEN KE RAASTE DHEEME HAIN,"),
        ("और दुश्मन की बख्तरबंद गाड़ियां मोड़ के पीछे इंतज़ार करती हैं।",
         "AUR DUSHMAN KI BAKHTARBAND GAADIYAN MOD KE PEECHHE INTEZAAR KARTI HAIN.")], "build", RED),
    _s("dhruv", "HAL hangar: a plain Dhruv gets its weapons and becomes the Rudra",
       [("रुद्र असल में ध्रुव का हथियारबंद रूप है—", "RUDRA ASAL MEIN DHRUV KA HATHIYAARBAND ROOP HAI—"),
        ("एडवांस्ड लाइट हेलीकॉप्टर मार्क फोर।", "ADVANCED LIGHT HELICOPTER MARK FOUR."),
        ("एचएएल ने इसे थलसेना और वायुसेना के लिए तैयार किया।", "HAL NE ISE THALSENA AUR VAYUSENA KE LIYE TAIYAAR KIYA.")], "tell", SKY),
    _s("hathiyar", "Over the valley: turret tracers, rocket salvo, guided missile",
       [("नाक के नीचे बीस एमएम की घूमने वाली तोप,", "NAAK KE NEECHE BEES MM KI GHOOMNE WAALI TOP,"),
        ("रॉकेट पॉड, हवा से हवा में मार करने वाली मिसाइलें,", "ROCKET POD, HAWA SE HAWA MEIN MAAR KARNE WAALI MISSILEIN,"),
        ("और टैंक-रोधी गाइडेड मिसाइल।", "AUR TANK-RODHI GUIDED MISSILE."),
        ("कुल नौ सौ किलो तक हथियार।", "KUL NAU SAU KILO TAK HATHIYAAR.")], "punch", GOLD),
    _s("aankh", "Cockpit: pilot turns his head, the turret follows; night infrared view, missile warning, flares",
       [("पायलट जिधर देखे, हेलमेट पॉइंटिंग सिस्टम निशाना उधर ले जाता है।",
         "PILOT JIDHAR DEKHE, HELMET POINTING SYSTEM NISHAANA UDHAR LE JAATA HAI."),
        ("इन्फ्रारेड कैमरा अंधेरे में देखता है,", "INFRARED CAMERA ANDHERE MEIN DEKHTA HAI,"),
        ("और मिसाइल आए तो सेंसर चेतावनी देते हैं— फिर फ्लेयर्स।", "AUR MISSILE AAYE TO SENSOR CHETAAVANI DETE HAIN— PHIR FLARES.")],
       "tell", SKY),
    _s("helina", "High-altitude range: an ALH fires HELINA at a target tank; hit; scientist and officer cheer",
       [("ग्यारह अप्रैल दो हज़ार बाईस, ऊंचाई वाली रेंज।", "GYAARAH APRIL DO HAZAAR BAAIS, OONCHAAI WAALI RANGE."),
        ("ध्रुव से देसी हेलिना दागी गई,", "DHRUV SE DESI HELINA DAAGI GAYI,"),
        ("और नकली टैंक निशाने पर लगा।", "AUR NAKLI TANK NISHAANE PAR LAGA."),
        ("इसकी मार सात किलोमीटर है।", "ISKI MAAR SAAT KILOMETER HAI.")], "punch", GOLD),
    _s("end", "Golden ridge at dawn: two Rudras fly past; pilot and jawan salute; poll card",
       [("यानी रुद्र को टैंक के पास जाने की ज़रूरत नहीं— वार दूर से होता है।",
         "YAANI RUDRA KO TANK KE PAAS JAANE KI ZAROORAT NAHI— VAAR DOOR SE HOTA HAI."),
        ("आपके हिसाब से पहाड़ों का असली शिकारी कौन—", "AAPKE HISAAB SE PAHAADON KA ASLI SHIKAARI KAUN—"),
        ("रुद्र या प्रचंड?", "RUDRA YA PRACHAND?")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "RUDRA": GOLD, "HAL": SKY, "TANK": RED, "DHRUV": SKY, "HELINA": GOLD,
    "PRACHAND": SAFFRON, "FLARES": RED, "SHIKAARI": GOLD,
}

# ============================================================ cast
FG = 1660
FLIGHT = (hexc("#9AA084"), hexc("#636A4E"), hexc("#262A1C"))
IAF_BLUE = (hexc("#A8B8D0"), hexc("#6A7E9E"), hexc("#2A3650"))
fg.WHO.setdefault("rud_pilot", {"skin": fg.TAN, "cloth": FLIGHT, "hat": "hair", "hair": "#17131C", "tache": "#17131C",
                                "age": 0.35, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("rud_jawan", {"skin": fg.DEEP, "cloth": fg.PARKA, "hat": "hood", "hatc": fg.PARKA, "hair": "#17131C",
                                "tache": "#17131C", "age": 0.15, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("rud_eng", {"skin": fg.FAIR, "cloth": fg.COAT, "hat": "hair", "hair": "#3A3430", "tache": "#3A3430",
                              "age": 0.55, "iris": "#3A2212", "glasses": True, "medals": 0})
fg.WHO.setdefault("rud_iaf", {"skin": fg.TAN, "cloth": IAF_BLUE, "hat": "peaked", "hatc": IAF_BLUE, "band": "#1A2440",
                              "hair": "#2A2420", "tache": "#2A2420", "age": 0.5, "iris": "#3A2414", "medals": 2, "rank": True})
fg.WHO.setdefault("rud_sci", {"skin": fg.TAN, "cloth": fg.COAT, "hat": "bun", "hair": "#1A1418", "age": 0.25,
                              "iris": "#3A2212", "woman": True, "glasses": True, "medals": 0})
fg.WHO.setdefault("rud_officer", {"skin": fg.TAN, "cloth": fg.CAMO, "hat": "beret",
                                  "hatc": (hexc("#3E8A5A"), hexc("#1A5436"), hexc("#08281A")), "hair": "#17131C",
                                  "tache": "#17131C", "age": 0.5, "iris": "#3A2414", "medals": 2, "rank": True})


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


def man(ctx, x, feet, s, tq, who, pose="stand", mood="calm", flip=False, seed=0, enter=None, side=-1, **kw):
    piece(ctx, lambda: person(ctx, x, feet, s, tq, who, pose=pose, mood=mood, flip=flip, **kw), x, tq, s=s, feet=feet,
          seed=seed, enter=enter, side=side)


# ============================================================ hardware (paper)
CAMO_L, CAMO_D = hexc("#7E8A5E"), hexc("#2A3220")
PLAIN_L, PLAIN_D = hexc("#C8CCC4"), hexc("#5A6058")


def roundel(ctx, x, y, r):
    circle(ctx, x, y, r, hexc("#FF8F1F"))
    circle(ctx, x, y, r * 0.66, (1, 1, 1))
    circle(ctx, x, y, r * 0.33, hexc("#128A2E"))


def rudra(ctx, x, y, s, t, flip=False, tilt=0.0, turret=0.0, arm=1.0, camo=1.0, spin=1.0, fire=0.0):
    """HAL Rudra (ALH Mk IV), side view, nose to +x, ~720 long at s=1. arm 0..1 slides the weapons on (a plain Dhruv at
    0), camo 0..1 paints the splinter camouflage, turret = chin-gun angle (rad, 0 = level forward), fire = muzzle flash."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(tilt)
    L, D = mix(PLAIN_L, CAMO_L, camo), mix(PLAIN_D, CAMO_D, camo)

    def splinter():
        if camo <= 0:
            return
        r = random.Random(7)
        for k in range(18):
            px, py = r.uniform(-420, 220), r.uniform(-110, 40)
            fg.smooth(ctx, [(px, py), (px + 60, py - 20), (px + 90, py + 14), (px + 24, py + 34)], k=0.02)
            rgba(ctx, hexc("#4E5A3A") if k % 2 else hexc("#9A8A5E"), 0.55 * camo)
            ctx.fill()
    form(ctx, [(-60, -70), (-420, -58), (-428, -30), (-60, 10)], L, D, (0, -70), (0, 10), k=0.05, w=1.8, inside=splinter)   # boom
    form(ctx, [(-392, -60), (-430, -190), (-466, -194), (-452, -40)], L, D, (-466, -194), (-392, -40), k=0.05, w=1.6, inside=splinter)
    form(ctx, [(-330, -44), (-370, -44), (-372, -26), (-330, -26)], D, mix(D, (0, 0, 0), 0.4), (0, -44), (0, -26), k=0.0, w=1.2)
    for ex in (-332, -372):                                                                # end-plate fins
        form(ctx, [(ex, -84), (ex - 10, -84), (ex - 12, -4), (ex - 2, -4)], L, D, (ex - 12, -84), (ex, -4), k=0.0, w=1.2)
    tail_rotor(ctx, -446, -164, 52, t * spin)
    form(ctx, [(-120, -100), (-90, -150), (60, -156), (120, -110)], mix(L, (1, 1, 1), 0.08), D, (0, -156), (0, -100), k=0.1, w=1.6,
         inside=splinter)                                                                  # engine fairing on top
    form(ctx, [(-120, -128), (-150, -132), (-152, -106), (-122, -104)], hexc("#4A4C48"), hexc("#141614"), (-120, -132),
         (-152, -104), k=0.06, w=1.2)                                                      # exhaust
    form(ctx, [(-100, -106), (60, -116), (170, -96), (240, -52), (262, -8), (240, 30), (160, 52), (0, 60), (-90, 48), (-110, 0)],
         L, D, (60, -116), (60, 60), k=0.14, w=2.2, inside=splinter, blobs=[(40, -90, 110, 14, (1, 1, 0.95), 0.3)])
    form(ctx, [(150, -94), (222, -60), (248, -14), (176, -12), (160, -50)], hexc("#D8F0FA"), hexc("#1E3E58"), (160, -94), (240, -12),
         k=0.1, w=2.6, edge=D, blobs=[(190, -66, 26, 8, (1, 1, 1), 0.8)])                  # cockpit glass
    line(ctx, [(176, -84), (176, -12)], D, 4)
    for k, wx in enumerate((-30, 50)):                                                     # cabin windows
        form(ctx, [(wx, -84), (wx + 66, -88), (wx + 70, -40), (wx + 2, -38)], hexc("#B8D8E8"), hexc("#2A4A60"), (wx, -88),
             (wx + 70, -38), k=0.15, w=2, edge=D)
    line(ctx, [(-40, -96), (-40, 40)], D, 3, 0.7)                                          # door line
    roundel(ctx, -230, -36, 17)
    ctx.save()                                                                             # chin turret + 20 mm gun
    ctx.translate(200, 58)
    circle(ctx, 0, 0, 22, hexc("#2A2E2A"))
    ctx.rotate(turret)
    line(ctx, [(0, 0), (110, 0)], hexc("#141614"), 9)
    line(ctx, [(100, 0), (118, 0)], hexc("#3A3E3A"), 13)
    if fire > 0:
        soft(ctx, 140, 0, 40 * fire, 26 * fire, hexc("#FFF0B0"), fire)
        soft(ctx, 150, 0, 70 * fire, 40 * fire, hexc("#FF8A2A"), 0.7 * fire)
    ctx.restore()
    circle(ctx, 256, -20, 20, hexc("#2A302C"))                                             # nose EO ball
    circle(ctx, 264, -22, 10, hexc("#5A7A9A"))
    circle(ctx, 268, -26, 3.5, (1, 1, 1))
    if arm > 0:                                                                            # stub wing + stores slide on
        off = (1 - arm) * 160
        form(ctx, [(-60, 20), (70, 14), (76, 34), (-64, 38)], D, mix(D, (0, 0, 0), 0.4), (0, 14), (0, 38), k=0.05, w=1.4)
        line(ctx, [(-20, 34), (-20, 50 + off)], D, 6)
        rocket_pod(ctx, -70, 20, 64 + off, 18)
        line(ctx, [(40, 30), (40, 76 + off)], D, 5)
        missile(ctx, 60, 86 + off, 0.95, 0.0, body="#D8DCD0")
    for sx_ in (-70, 140):                                                                 # skids
        line(ctx, [(sx_, 48), (sx_ - 10, 102)], hexc("#2A2E2A"), 7)
    ctx.move_to(-150, 104)
    ctx.line_to(190, 104)
    ctx.curve_to(220, 104, 236, 96, 242, 82)
    stroke(ctx, hexc("#1E2220"), 9)
    tube(ctx, [(0, -150), (0, -186)], [12, 10], (hexc("#C8CED6"), hexc("#6A7280"), hexc("#2A2E36")), 6, 1)
    circle(ctx, 0, -186, 14, hexc("#3A3E44"))
    main_rotor(ctx, 0, -188, 400, t, 4, spin)
    ctx.restore()


def tank(ctx, x, y, s, flip=True, turret=0.0, burn=0.0, hot=0.0):
    """Generic armoured vehicle (no markings), gun to +x unless flip. hot 0..1 = white-hot thermal look."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    L, D = mix(hexc("#8A7E5A"), (0.06, 0.05, 0.04), 0.7 * burn), mix(hexc("#2E2A1A"), (0, 0, 0), 0.5 * burn)
    if hot:
        L, D = mix(L, hexc("#F4F4F0"), hot), mix(D, hexc("#8A8A86"), hot)
    form(ctx, [(-190, 0), (190, 0), (220, -40), (180, -76), (-180, -76), (-216, -40)], hexc("#2A2820"), hexc("#0C0B08"), (0, -76), (0, 0),
         k=0.08, w=1.6)
    for k in range(6):
        circle(ctx, -150 + 60 * k, -30, 24, hexc("#4A4636") if not hot else hexc("#C8C8C2"))
    form(ctx, [(-200, -76), (200, -84), (230, -118), (-190, -118)], L, D, (0, -118), (0, -76), k=0.04, w=1.6)
    ctx.save()
    ctx.translate(-10, -118)
    ctx.rotate(turret)
    form(ctx, [(-110, 0), (-90, -64), (80, -70), (120, -24), (110, 0)], mix(L, (1, 1, 1), 0.06), D, (0, -70), (0, 0), k=0.12, w=1.6)
    line(ctx, [(110, -36), (380, -44)], D, 14)
    ctx.restore()
    ctx.restore()


def apc(ctx, x, y, s, flip=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    form(ctx, [(-200, -20), (180, -20), (230, -110), (100, -150), (-200, -150)], hexc("#7A7454"), hexc("#2A2818"), (0, -150), (0, -20),
         k=0.05, w=1.6)
    for k in range(4):
        circle(ctx, -150 + 100 * k, -14, 32, hexc("#1A1A16"))
        circle(ctx, -150 + 100 * k, -14, 12, hexc("#5A5A4E"))
    ctx.restore()


# ============================================================ paper worlds
def sky(ctx, cols, seed=1, span=1000):
    pc.paper_sky(ctx, tuple(hexc(c) for c in cols), seed=seed, top=120, span=span)


def peaks(ctx, base, tops, col, snow="#F4F6FA", seed=0, shadow=0.3, snow_k=0.3):
    """A torn-paper mountain range: tops = [(x, y)] summit points; snow caps above snow_k of each slope."""
    r = random.Random(seed)
    pts = [(-700, base)]
    xs = [-500] + [x for x, _ in tops] + [W + 500]
    ys = [base - 40] + [y for _, y in tops] + [base - 40]
    for i in range(len(xs) - 1):
        x0, y0, x1, y1 = xs[i], ys[i], xs[i + 1], ys[i + 1]
        vx, vy = (x0 + x1) / 2 + r.uniform(-40, 40), max(y0, y1) + (base - max(y0, y1)) * r.uniform(0.35, 0.7)
        for u in range(1, 7):
            q = u / 7
            pts.append((lerp(x0, vx, q), lerp(y0, vy, q) + r.uniform(-12, 12)))
        for u in range(0, 7):
            q = u / 7
            pts.append((lerp(vx, x1, q), lerp(vy, y1, q) + r.uniform(-12, 12)))
    pts.append((W + 700, base))
    if shadow:
        pc._poly_down(ctx, pts, 0, -10)
        ctx.set_source_rgba(0.06, 0.03, 0.02, shadow)
        ctx.fill()
    pc._poly_down(ctx, pts, 0, -4)
    ctx.set_source_rgba(*pc.PAPER, 0.85)
    ctx.fill()
    pc._poly_down(ctx, pts)
    ctx.set_source_rgb(*pc._rgb(col))
    ctx.fill()
    if snow:
        for x, y in tops:
            hgt = (base - y) * snow_k
            cap = [(x - hgt * 0.9, y + hgt)]
            for k in range(1, 6):
                cap.append((x - hgt * 0.9 + hgt * 1.8 * k / 6, y + hgt * (0.55 + 0.45 * ((k % 2) == 0)) + r.uniform(-6, 6)))
            cap += [(x + hgt * 0.9, y + hgt), (x + 4, y - 2), (x - 4, y - 2)]
            ctx.move_to(*cap[0])
            for p in cap[1:]:
                ctx.line_to(*p)
            ctx.close_path()
            ctx.set_source_rgb(*pc._rgb(snow))
            ctx.fill()


def valley(ctx, tq, dusk=0.0, night=0.0):
    a = ("#9AC8EE", "#B8D8F0", "#E8EEF2", "#F4E8D8")
    b = ("#2A2440", "#6A3E5A", "#C8645A", "#F0A062")
    c = ("#060C1E", "#0E1C3A", "#1A2E54", "#2A3A5A")
    cols = tuple(mix(mix(hexc(x), hexc(y), dusk), hexc(z), night) for x, y, z in zip(a, b, c))
    pc.paper_sky(ctx, cols, seed=11, top=120, span=1000)
    peaks(ctx, 1150, [(120, 640), (420, 720), (760, 600), (1020, 700)], mix(mix(hexc("#8A96AE"), hexc("#5A4A6A"), dusk), hexc("#1A2440"), night),
          snow=mix(hexc("#F4F6FA"), hexc("#8A9AB8"), night), seed=12, shadow=0.2)
    peaks(ctx, 1350, [(-60, 980), (300, 1050), (640, 940), (980, 1060)], mix(mix(hexc("#6A7488"), hexc("#4A3A50"), dusk), hexc("#141C30"), night),
          snow=mix(hexc("#E8ECF2"), hexc("#7A8AA8"), night), seed=13, snow_k=0.22)


def valley_floor(ctx, tq, night=0.0, y=1500):
    pc.torn_layer(ctx, y, mix(hexc("#7A6A4A"), hexc("#1A1A20"), night), seed=14, amp=20, jag=6, shadow=0.35)
    pc.torn_layer(ctx, y + 220, mix(hexc("#5A4E36"), hexc("#101016"), night), seed=15, amp=14, jag=5, shadow=0.35)


def ridge_front(ctx, y, col, seed=16):
    peaks(ctx, y + 200, [(150, y - 60), (520, y), (900, y - 90)], col, snow=None, seed=seed, snow_k=0.0)


def pass_world(ctx, tq):
    pc.paper_sky(ctx, tuple(hexc(c) for c in ("#5A7AA8", "#8AA8C8", "#C8D8E6", "#E8EEF2")), seed=21, top=120, span=1000)
    peaks(ctx, 1100, [(80, 520), (380, 600), (700, 480), (1000, 580)], hexc("#7A8698"), seed=22, shadow=0.2, snow_k=0.45)
    peaks(ctx, 1300, [(-40, 900), (400, 980), (820, 880)], hexc("#5A6478"), seed=23, snow_k=0.3)


def hangar(ctx, tq):
    ctx.set_source_rgb(*hexc("#2A3038"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(9):                                                                     # roof trusses
        x0 = -200 + 180 * k
        line(ctx, [(x0, 520), (x0 + 90, 640), (x0 + 180, 520)], hexc("#4A525C"), 6)
    line(ctx, [(-200, 520), (1300, 520)], hexc("#4A525C"), 10)
    line(ctx, [(-200, 640), (1300, 640)], hexc("#4A525C"), 8)
    for k in range(5):
        x0 = 60 + 240 * k
        glow(ctx, x0, 680, 120, hexc("#FFF0C0"), 0.35)
        rrect(ctx, x0 - 40, 660, 80, 20, 4)
        rgba(ctx, hexc("#FFF4D0"))
        ctx.fill()
    for k in range(6):                                                                     # wall panels
        rrect(ctx, -40 + 200 * k, 720, 180, 560, 6)
        rgba(ctx, hexc("#343C46"))
        ctx.fill()
    pc.torn_layer(ctx, 1300, hexc("#5A6068"), seed=31, amp=6, jag=3, shadow=0.4)            # floor
    for k in range(-2, 8):
        line(ctx, [(540 + 200 * k * 0.3, 1300), (540 + 200 * k, 1920)], hexc("#FFD23A"), 4, 0.5)


def flir_screen(ctx, x, y, w, h, tq, find=1.0):
    """Infrared view: grey world, the tank white-hot, cross-hair settling on it."""
    rrect(ctx, x - w / 2, y - h / 2, w, h, 16)
    rgba(ctx, hexc("#2A2E2A"))
    ctx.fill()
    ctx.save()
    rrect(ctx, x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 10)
    ctx.clip()
    ctx.rectangle(x - w / 2, y - h / 2, w, h)
    rgba(ctx, hexc("#3A3E3A"))
    ctx.fill()
    peaks(ctx, y + h * 0.2, [(x - w * 0.3, y - h * 0.1), (x + w * 0.2, y - h * 0.18)], hexc("#555A55"), snow=None, seed=41, shadow=0.0)
    tank(ctx, x + 60, y + h * 0.22, 0.55, flip=True, hot=1.0)
    cx, cy = lerp(x - w * 0.3, x + 60, _ease(find)), lerp(y - h * 0.25, y + h * 0.22 - 50, _ease(find))
    for d in (-1, 1):
        line(ctx, [(cx + d * 30, cy), (cx + d * 90, cy)], (1, 1, 1), 4)
        line(ctx, [(cx, cy + d * 30), (cx, cy + d * 90)], (1, 1, 1), 4)
    ctx.new_sub_path()
    ctx.arc(cx, cy, 60, 0, math.tau)
    stroke(ctx, (1, 1, 1), 3, 0.8)
    ctx.restore()


def calendar_slip(ctx, x, y, top, mid, rot=-0.04):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.rectangle(-230, -120, 460, 240)
    ctx.set_source_rgb(*hexc("#FFF8EA"))
    ctx.fill()
    ctx.rectangle(-230, -120, 460, 76)
    ctx.set_source_rgb(*hexc("#4A5A2A"))
    ctx.fill()
    text(ctx, top, 0, -82, 46, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, mid, 0, 30, 84, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def eo_beam(ctx, x0, y0, x1, y1, a=0.4, w=70):
    ang = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(ang), math.cos(ang)
    ctx.move_to(x0, y0)
    ctx.line_to(x1 + nx * w, y1 + ny * w)
    ctx.line_to(x1 - nx * w, y1 - ny * w)
    ctx.close_path()
    rgba(ctx, hexc("#FFE08A"), a)
    ctx.fill()


def breath(ctx, x, y, tq, a=0.6):
    q = (tq * 0.7) % 1
    soft(ctx, x + 60 * q, y - 20 * q, 26 + 40 * q, 18 + 26 * q, (1, 1, 1), a * (1 - q))


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: dusk valley, a tank tucked behind the near ridge, the Rudra already rising over the far ridge; on AANKH its
    nose ball throws a beam that finds the tank; on RUDRA the camera pushes onto the helicopter."""
    accent = RED

    def beats(self, d):
        return {"a": self.cue("AANKH", d * 0.35), "r": self.cue("RUDRA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "whoosh"), (b["a"], "beep"), (b["r"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["r"]) / 1.0)
        rise = _ease(tq / max(b["a"], 0.1))
        hx, hy = lerp(470, 520, rise), lerp(1020, 860, rise)
        sx, sy = pc.shake(tq, b["r"], amp=14)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(540, 600, push), lerp(1080, 1180, push), lerp(1.0, 1.18, push), k=push, ay=1180)
        valley(ctx, tq, dusk=0.8)
        pc.cutout(ctx, lambda: rudra(ctx, hx, hy, 0.8, tq, tilt=0.05, turret=0.35 * _ease((tq - b["a"]) / 0.6)), edge=6)
        valley_floor(ctx, tq, y=1560)
        pc.cutout(ctx, lambda: tank(ctx, 760, 1640, 0.85, flip=True), edge=6)
        ridge_front(ctx, 1560, "#3A3040", seed=17)
        if tq > b["a"]:
            eo_beam(ctx, hx + 0.8 * 256, hy - 16, 760, 1560, a=0.35 * _ease((tq - b["a"]) / 0.4))
            ctx.new_sub_path()
            ctx.arc(760, 1560, 120 + 10 * math.sin(tq * 8), 0, math.tau)
            stroke(ctx, hexc("#FF4A3A"), 8, 0.9 * _ease((tq - b["a"]) / 0.4))
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=3, cols=("#F4F6FA", "#D8E0EE"), fall=120, drift=40, size=(4, 9), a=0.6)
        pc.pulse(ctx, (tq - b["r"]) / 0.6, a=0.4)
        pc.label(ctx, 540, 330, ["CHHIPA", "TANK"], t - 0.05, red=("TANK",), size=104, seed=1)
        pc.label(ctx, 540, 470, ["HAL", "RUDRA"], t - b["r"], red=("RUDRA",), size=96, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Khatra(Cued):
    """High pass: a jawan in a parka at a post, breath puffing in the thin air; the camera pans along the narrow road to
    an enemy armour column creeping round the bend."""
    accent = RED

    def beats(self, d):
        return {"z": self.cue("ZAMEEN", d * 0.40), "g": self.cue("GAADIYAN", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["z"], "tick"), (b["g"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        pan = _ease((tq - b["z"]) / 1.4)
        ctx.save()
        pc.cam(ctx, lerp(380, 760, pan), lerp(1240, 1300, pan), lerp(1.1, 1.25, pan), k=1.0, ay=1100)
        pass_world(ctx, tq)
        pc.torn_layer(ctx, 1430, hexc("#8A7A5A"), seed=24, amp=30, wave=0.01, jag=6, shadow=0.35)
        form(ctx, [(-300, 1520), (1400, 1450), (1400, 1500), (-300, 1580)], hexc("#B8A888"), hexc("#7A6A4A"), (0, 1450), (0, 1580),
             k=0.0, w=1.2)                                                                     # the narrow road
        col_x = lerp(1500, 1000, _ease((tq - b["z"]) / (d - b["z"] + 0.1)))
        for i in range(3):
            fn = (lambda i=i: tank(ctx, col_x + 380 * i, 1530 - 12 * i, 0.62, flip=True)) if i != 1 else \
                (lambda i=i: apc(ctx, col_x + 380 * i, 1530 - 12 * i, 0.62, flip=True))
            pc.cutout(ctx, fn, edge=5)
        pc.torn_layer(ctx, 1600, hexc("#5A4E36"), seed=25, amp=16, jag=5, shadow=0.35)
        ctx.restore()
        jpose = "behind" if tq < b["z"] else ("stand" if tq < b["g"] else "point")
        man(ctx, 250, 2060, 0.78, tq, "rud_jawan", pose=jpose, mood="calm" if tq < b["g"] else "firm", flip=False, seed=4)
        breath(ctx, 250 + 70, 2060 - 0.78 * 800, tq)
        man(ctx, 830, 2080, 0.74, tq, "rud_officer", pose="behind" if tq < b["g"] + 0.3 else "point", mood="firm", flip=True, seed=14)
        for k in range(9):                                                                     # sandbag post (foreground)
            pc.disc(ctx, 40 + 130 * k, 1800 - 24 * (k % 2), 70, "#B8A06A", lift=6)
        pc.bits(ctx, tq, n=26, seed=5, cols=("#FFFFFF", "#E8EEF6"), fall=90, drift=80, size=(3, 8), a=0.7)
        pc.label(ctx, 540, 330, ["PATLI", "HAWA"], t - 0.05, red=("PATLI",), size=104, seed=3)
        pc.label(ctx, 540, 470, ["MOD", "KE", "PEECHHE"], t - b["g"], red=("PEECHHE",), size=80, bg="#FFF2D0", seed=4)
        pc.tear_in(ctx, t, col="#1A2030", seed=31)
        pc.grain(ctx)


class Dhruv(Cued):
    """HAL hangar: a plain grey Dhruv on the floor; on HATHIYAARBAND the camouflage comes on and the stub wing, rocket pod
    and missile slide into place - the Rudra. HAL engineer points; Army and IAF officers on either side."""
    accent = SKY

    def beats(self, d):
        return {"h": self.cue("HATHIYAARBAND", d * 0.20), "m": self.cue("MARK", d * 0.45), "v": self.cue("VAYUSENA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["h"], "pop"), (b["m"], "tick"), (b["v"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        arm = _ease((tq - b["h"] - 0.9) / 0.8)
        ctx.save()
        pc.cam(ctx, 540, 1150, lerp(1.0, 1.12, clamp(tq / max(d, 0.1))), k=0.0)
        hangar(ctx, tq)
        soft(ctx, 540, 1430, 380, 40, (0, 0, 0), 0.4)
        pc.cutout(ctx, lambda: rudra(ctx, 540, 1320, 0.95, tq, arm=arm, camo=arm, spin=0.05), edge=7)
        man(ctx, 540, 2120, 0.8, tq, "rud_eng", pose="cheer" if arm > 0.99 and tq < b["v"] else ("point" if tq > b["h"] else "stand"), mood="smile" if arm > 0.5 else "calm",
            flip=False, seed=5)
        if tq > b["v"] - 0.4:
            man(ctx, 180, 2100, 0.82, tq, "rud_officer", pose="salute" if tq > b["v"] + 0.4 else "attention", mood="firm", flip=False,
                seed=6, enter=b["v"] - 0.4, side=-1)
            man(ctx, 900, 2100, 0.82, tq, "rud_iaf", pose="salute" if b["v"] + 0.5 < tq < b["v"] + 1.6 else ("attention" if tq < b["v"] + 0.5 else "stand"), mood="firm", flip=True,
                seed=7, enter=b["v"] - 0.3, side=1)
        ctx.restore()
        if arm > 0.6:
            pc.bits(ctx, tq, n=12, seed=8, cols=("#FFD27A", "#FFFFFF"), fall=50, y0=1000, y1=1500, a=0.6)
        pc.label(ctx, 540, 330, ["DHRUV", "KA", "HATHIYAARBAND"], t - b["h"], red=("HATHIYAARBAND",), size=72, seed=5)
        if tq < b["v"]:
            pc.label(ctx, 540, 470, ["ALH", "MK", "IV"], t - b["m"], red=("IV",), size=84, bg="#FFF2D0", seed=6)
        else:
            pc.label(ctx, 540, 470, ["ARMY", "+", "IAF"], t - b["v"], red=("IAF",), size=84, bg="#FFF2D0", seed=7)
        pc.tear_in(ctx, t, col="#141A20", seed=32)
        pc.grain(ctx)


class Hathiyar(Cued):
    """Over the valley: the Rudra flies right to left; the chin turret swings down and fires tracers, then a rocket salvo,
    then a guided missile streaks off; a torn tag counts the stores."""
    accent = GOLD

    def beats(self, d):
        return {"r": self.cue("ROCKET", d * 0.28), "m": self.cue("GUIDED", d * 0.55), "k": self.cue("KILO", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "zap"), (b["r"], "whoosh"), (b["m"], "boom"), (b["k"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = clamp(tq / max(d, 0.1))
        hx, hy = lerp(860, 700, u), 900 + 20 * math.sin(tq * 2)
        s = 0.9
        sx, sy = pc.shake(tq, b["m"], amp=14)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 540, 1150, lerp(1.0, 1.08, u), k=0.0)
        valley(ctx, tq, dusk=0.3)
        valley_floor(ctx, tq, y=1580)
        tx, ty = 250, 1660
        pc.cutout(ctx, lambda: tank(ctx, tx, ty, 0.6, flip=False, burn=_ease((tq - b["m"] - 0.9) / 0.6)), edge=5)
        turret = 0.45 + 0.08 * math.sin(tq * 3)
        gun_x, gun_y = hx - s * 200, hy + s * 58
        if tq < b["r"]:
            aw.tracers(ctx, tq, gun_x - 100, gun_y + 50, tx + 60, ty - 80, n=10, spread=70, w=9)
        if b["r"] < tq < b["m"] + 0.6:
            for k in range(4):
                q = clamp((tq - b["r"] - 0.12 * k) / 0.9)
                if q > 0:
                    rx, ry = lerp(hx + s * 25, tx + 40 * k, q), lerp(hy + s * 64, ty - 60, q)
                    aw.smoke(ctx, tq, rx + 30, ry - 10, 160, -60, n=6, r=14, col="#E8E4DC", a=0.5, fire=False)
                    circle(ctx, rx, ry, 9, hexc("#FFD27A"))
        if tq > b["m"]:
            q = clamp((tq - b["m"]) / 0.9)
            mx, my = lerp(hx - s * 60, tx, q), lerp(hy + s * 86, ty - 70, q ** 1.3)
            aw.smoke(ctx, tq, mx + 40, my - 10, 260, -120, n=10, r=18, col="#EDE8DC", a=0.6, fire=False)
            pc.cutout(ctx, lambda: missile(ctx, mx, my, 1.2, math.pi + 0.6, burn=True, t=tq, body="#D8DCD0"), edge=4)
        pc.cutout(ctx, lambda: rudra(ctx, hx, hy, s, tq, flip=True, tilt=0.06, turret=turret,
                                     fire=(0.6 + 0.4 * math.sin(tq * 40)) if tq < b["r"] else 0.0), edge=6)
        if tq > b["m"] + 0.9:
            aw.blast(ctx, tx, ty - 40, clamp((tq - b["m"] - 0.9) / 1.8), s=0.8)
        ctx.restore()
        hit = tq - b["m"] - 0.9
        man(ctx, 860, 2200, 0.72, tq, "rud_jawan", pose="cheer" if hit > 0.2 else ("point" if tq > b["r"] else "stand"),
            mood="smile" if hit > 0.2 else "firm", flip=True, seed=15)
        man(ctx, 600, 2240, 0.68, tq, "rud_officer", pose="salute" if hit > 0.5 else ("point" if tq > 0.6 else "behind"), mood="firm",
            flip=True, seed=16)
        pc.pulse(ctx, (tq - b["m"]) / 0.5, col=(1.0, 0.6, 0.2), a=0.3)
        pc.label(ctx, 540, 330, ["20MM", "TOP"], t - 0.05, red=("20MM",), size=104, seed=8)
        if tq < b["k"]:
            pc.label(ctx, 540, 470, ["ROCKET", "+", "MISSILE"], t - b["r"], red=("MISSILE",), size=74, bg="#FFF2D0", seed=9)
        else:
            pc.label(ctx, 540, 470, ["900", "KG"], t - b["k"], red=("900",), size=96, bg="#FFF2D0", seed=10)
        pc.tear_in(ctx, t, col="#2A2018", seed=33)
        pc.grain(ctx)


class Aankh(Cued):
    """Cockpit close-up: the pilot in his flying helmet looks left, then right - the chin turret (inset) follows his head;
    then night: the infrared screen finds a white-hot tank; a missile warning flashes and the Rudra fires flares."""
    accent = SKY

    def beats(self, d):
        return {"i": self.cue("INFRARED", d * 0.38), "w": self.cue("CHETAAVANI", d * 0.70), "f": self.cue("FLARES", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "tick"), (b["i"], "beep"), (b["w"], "alarm"), (b["f"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["i"]:
            look = 1 if (tq / max(b["i"], 0.1)) > 0.5 else -1
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.1, clamp(tq / max(b["i"], 0.1))), k=0.0)
            sky(ctx, ("#F6D8A8", "#E8B080", "#B8806A", "#5A4A5A"), seed=51)
            peaks(ctx, 1500, [(150, 1100), (520, 1180), (900, 1080)], hexc("#7A6A6A"), seed=52, snow_k=0.25)
            man(ctx, 540, 2500, 1.7, tq, "rud_pilot", pose="stand", mood="firm", flip=(look > 0), seed=9,
                look=(look * 6, 0), front=lambda: aw.helmet(ctx, who_dark=True, mask=False))
            aw.canopy(ctx, tq, 540, 1500, 1.1)
            ctx.restore()

            def inset():
                rrect(ctx, 640, 1500, 380, 300, 18)
                rgba(ctx, hexc("#C8D8E8"))
                ctx.fill()
                ctx.save()
                rrect(ctx, 640, 1500, 380, 300, 18)
                ctx.clip()
                rudra(ctx, 780, 1600, 0.9, tq, turret=0.7 * look, arm=1.0, spin=1.0)
                ctx.restore()
            pc.cutout(ctx, inset, edge=7)
            pc.label(ctx, 540, 330, ["HELMET", "SIGHT"], t - 0.05, red=("HELMET",), size=104, seed=11)
            pc.label(ctx, 540, 470, ["JIDHAR", "NAZAR", "UDHAR", "TOP"], t - 0.7, red=("TOP",), size=66, bg="#FFF2D0", seed=12)
        else:
            u = tq - b["i"]
            warn = tq > b["w"]
            flare = tq - b["f"]
            sx, sy = pc.shake(tq, b["w"], amp=10)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.08, clamp(u / 3)), k=0.0)
            valley(ctx, tq, night=1.0)
            valley_floor(ctx, tq, night=1.0, y=1620)
            if not warn:
                pc.cutout(ctx, lambda: flir_screen(ctx, 540, 1150, 840, 620, tq, find=u / 1.2), edge=8)
            else:
                hx, hy = 560, 1000
                pc.cutout(ctx, lambda: rudra(ctx, hx, hy, 0.85, tq, flip=True, tilt=-0.08), edge=6)
                if flare > 0:
                    for k in range(8):
                        q = clamp(flare / 1.4)
                        an = math.pi * 0.25 + k * 0.12
                        fx = hx + 40 - math.cos(an) * 520 * q * (0.6 + 0.4 * k / 8)
                        fy = hy + 60 + math.sin(an) * 420 * q + 160 * q * q
                        glow(ctx, fx, fy, 50, hexc("#FFD27A"), 0.8 * (1 - q * 0.6))
                        circle(ctx, fx, fy, 12, (1, 1, 0.9))
                        aw.smoke(ctx, tq, fx + 20, fy - 20, 120, -160, n=5, r=10, col="#C8C4BC", a=0.4, fire=False)
                ctx.new_sub_path()
                ctx.arc(hx, hy, 300 + 20 * math.sin(tq * 20), 0, math.tau)
                stroke(ctx, hexc("#FF3A2A"), 10, 0.5 + 0.4 * (int(tq * 6) % 2))
            ctx.restore()
            if warn:
                pc.pulse(ctx, ((tq - b["w"]) % 0.5) / 0.5, a=0.4)
            pc.label(ctx, 540, 330, ["INFRARED", "AANKH"], u, red=("INFRARED",), size=92, seed=13)
            pc.label(ctx, 540, 470, ["MISSILE", "WARNING"] if flare <= 0 else ["FLARES!"], t - b["w"], red=("WARNING", "FLARES!"),
                     size=78, bg="#FFF2D0", seed=14)
            pc.tear_in(ctx, u, col="#060C1E", seed=34)
        pc.grain(ctx)


class Helina(Cued):
    """High-altitude range, 11 Apr 2022: snow, a target tank far right; an ALH fires HELINA, it streaks across and hits;
    the DRDO scientist and the Army officer at the observation post cheer; the 7 KM tag."""
    accent = GOLD

    def beats(self, d):
        return {"f": self.cue("HELINA", d * 0.30), "h": self.cue("NISHAANE", d * 0.60), "k": self.cue("KILOMETER", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["f"], "whoosh"), (b["h"], "boom"), (b["k"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        fly = clamp((tq - b["f"]) / max(b["h"] - b["f"], 0.2))
        hit = tq - b["h"]
        sx, sy = pc.shake(tq, b["h"], amp=24)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(420, 700, fly), 1150, lerp(1.0, 1.15, fly), k=0.0)
        pc.paper_sky(ctx, tuple(hexc(c) for c in ("#7AA8D8", "#A8C8E8", "#D8E8F4", "#F4F8FC")), seed=61, top=120, span=1000)
        peaks(ctx, 1150, [(100, 560), (450, 640), (800, 540), (1100, 620)], hexc("#9AA6BA"), seed=62, snow_k=0.6)
        pc.torn_layer(ctx, 1300, hexc("#EEF2F8"), seed=63, amp=18, jag=5, shadow=0.25)        # snowfield
        pc.cutout(ctx, lambda: tank(ctx, 900, 1420, 0.55, flip=True, burn=_ease(hit / 0.6) if hit > 0 else 0.0), edge=5)
        pc.cutout(ctx, lambda: rudra(ctx, 420, 900, 0.62, tq, arm=1.0, camo=0.0, tilt=0.04), edge=5)   # a plain ALH, as tested
        if 0 < fly < 1 and hit < 0:
            mx, my = lerp(470, 880, fly), lerp(980, 1360, fly) - 120 * math.sin(math.pi * fly)
            aw.smoke(ctx, tq, mx - 40, my - 10, -300, -100, n=10, r=16, col="#C8CCD4", a=0.6, fire=False)
            pc.cutout(ctx, lambda: missile(ctx, mx, my, 1.4, 0.35 + 0.3 * fly, burn=True, t=tq, body="#E8ECE4"), edge=4)
        aw.blast(ctx, 900, 1380, clamp(hit / 1.3), s=0.9)
        if hit > 0:
            pc.bits(ctx, tq, n=24, seed=9, cols=("#3A3428", "#8A7E5A", "#FF8A2A"), fall=200, drift=60, y0=1000, y1=1500,
                    a=max(0.0, 1 - hit))
        pc.torn_layer(ctx, 1640, hexc("#D8DEE8"), seed=64, amp=10, jag=4, shadow=0.3)
        for k in range(5):
            pc.disc(ctx, 140 + 70 * k, 1680 - 18 * (k % 2), 36, "#A8986A", lift=4)
        man(ctx, 230, 2160, 0.7, tq, "rud_sci", pose="cheer" if hit > 0.2 else ("point" if fly > 0 else "stand"),
            mood="smile" if hit > 0.2 else "calm", flip=False, seed=10)
        man(ctx, 520, 2160, 0.7, tq, "rud_officer", pose="cheer" if hit > 0.4 else ("stand" if fly > 0 else "behind"), mood="smile" if hit > 0.4 else "firm",
            flip=True, seed=11)
        ctx.restore()
        if tq < b["f"] + 0.6:
            pc.cutout(ctx, lambda: calendar_slip(ctx, 700, 760, "HIGH ALTITUDE", "11 APR 2022"), edge=6)
        pc.pulse(ctx, hit / 0.6, a=0.45)
        pc.label(ctx, 540, 330, ["DESI", "HELINA"], t - b["f"], red=("HELINA",), size=104, seed=15)
        pc.label(ctx, 540, 470, ["MAAR", "7", "KM"], t - b["k"], red=("7",), size=88, bg="#FFF2D0", seed=16)
        pc.tear_in(ctx, t, col="#1A2030", seed=35)
        pc.grain(ctx)


class End(Cued):
    """Golden ridge at dawn: two Rudras sweep across behind the pilot and the jawan, who salute; the torn-paper poll."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("AAPKE", d * 0.45), "c": self.cue("PRACHAND", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["q"], "tick"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = clamp(tq / max(d, 0.1))
        ctx.save()
        pc.cam(ctx, 540, 1300, lerp(1.08, 1.0, _ease(tq / 1.5)), k=0.0)
        sky(ctx, ("#F6C886", "#F0A062", "#E8B878", "#C8D8E8"), seed=71)
        pc.rays(ctx, 540, 1150, 20, 1200, "#FFD27A", "#FFF2D0", rot=tq * 0.08, a=0.22)
        peaks(ctx, 1300, [(100, 980), (480, 1060), (860, 960)], hexc("#B88A6A"), snow="#FFF0D8", seed=72, snow_k=0.3)
        for i, (x0, y0, s_) in enumerate(((1250, 1080, 0.5), (1500, 1180, 0.4))):
            xx = lerp(x0, x0 - 1500, u)
            pc.cutout(ctx, lambda xx=xx, y0=y0, s_=s_: rudra(ctx, xx, y0, s_, tq, flip=True, tilt=0.08), edge=5)
        pc.torn_layer(ctx, 1500, hexc("#8A6A4A"), seed=73, amp=16, jag=5, shadow=0.35)
        man(ctx, 220, 2160, 0.92, tq, "rud_pilot", pose="point" if tq > b["c"] else ("salute" if tq > 0.5 else "stand"), mood="firm", flip=False, seed=12)
        man(ctx, 870, 2160, 0.9, tq, "rud_jawan", pose="cheer" if tq > b["c"] else ("salute" if tq > 0.8 else "stand"), mood="smile",
            flip=True, seed=13)
        ctx.restore()
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["VAAR", "DOOR", "SE"], t - 0.05, red=("DOOR",), size=100, seed=17)
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("ASLI", "SHIKAARI?"),
                    options=("RUDRA", "PRACHAND"), y=640)
        pc.tear_in(ctx, t, col="#2A1A10", seed=36)
        pc.grain(ctx)
        if t > d - 0.25:
            v = clamp((t - (d - 0.25)) / 0.25)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook(), Khatra(), Dhruv(), Hathiyar(), Aankh(), Helina(), End()]
SCENE_CLASSES = {"hook": Hook, "khatra": Khatra, "dhruv": Dhruv, "hathiyar": Hathiyar, "aankh": Aankh, "helina": Helina,
                 "end": End}

UPLOAD = {
    "titles": [
        "HAL Rudra Helicopter: Pahadon Mein Upar Se Ek Aankh #shorts",
        "Rudra ALH Mk IV: Dhruv Ka Hathiyarband Roop #shorts",
        "HAL Rudra Ke Hathiyar: 20mm Top, Rocket, Helina #shorts",
    ],
    "thumb_text": "CHHIPA TANK?",
    "queries": ["hal rudra helicopter", "rudra helicopter", "hal rudra"],
    "description": (
        "HAL Rudra helicopter: Dhruv (ALH Mk IV) ka hathiyarband roop, Indian Army aur Air Force ke liye.\n\n"
        "HAL ke mutabik: naak ke neeche 20 mm turret gun, rocket pods, air-to-air missile, anti-tank guided missile, kul 900 kg "
        "tak hathiyar; helmet pointing system, FLIR camera, missile warning aur flares. 11 April 2022 ko high-altitude range "
        "par ALH se desi HELINA ne simulated tank target ko nishana banaya; HELINA ki range 7 km.\n\n"
        "Sources: HAL (Rudra / ALH Mk IV); PIB / Ministry of Defence - 11 Apr 2022 (HELINA test), 24 Jan 2021 (HELINA range), "
        "10 Jan 2023 (DAC AoN for HELINA on ALH).\n\n"
        "Aapke hisaab se pahadon ka asli shikaari kaun: Rudra ya Prachand? Comment mein likhiye."
    ),
    "tags": ["hal rudra", "rudra helicopter", "alh mk iv", "dhruv helicopter", "helina missile", "indian army aviation",
             "indian army", "reality shift"],
    "hashtags": ["#Shorts", "#HALRudra", "#IndianArmy"],
    "pinned_comment": "Pahadon ka asli shikaari kaun: Rudra ya Prachand? Aapka jawab?",
}


def thumbnail(ctx):
    tq = 0.35
    ctx.save()
    pc.cam(ctx, 540, 1150, 1.15, k=1.0, ay=1060)
    valley(ctx, tq, dusk=0.8)
    pc.cutout(ctx, lambda: rudra(ctx, 470, 960, 1.0, tq, tilt=0.05, turret=0.35), edge=7)
    valley_floor(ctx, tq, y=1470)
    pc.cutout(ctx, lambda: tank(ctx, 720, 1540, 0.75, flip=True), edge=6)
    ridge_front(ctx, 1660, "#3A3040", seed=17)
    man(ctx, 200, 2330, 1.0, tq, "rud_pilot", pose="point", mood="firm", flip=False, seed=30,
        front=lambda: aw.helmet(ctx, who_dark=True, mask=False))
    eo_beam(ctx, 470 + 256, 943, 700, 1460, a=0.35)
    ctx.new_sub_path()
    ctx.arc(700, 1470, 140, 0, math.tau)
    stroke(ctx, hexc("#FF4A3A"), 10, 0.9)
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
    big("CHHIPA", 230, 170, (1, 1, 1), 16)
    big("TANK?", 410, 180, hexc("#FF5A50"), 20)
    text(ctx, "RUDRA", 540, 1830, 90, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.rudra_helicopter")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
