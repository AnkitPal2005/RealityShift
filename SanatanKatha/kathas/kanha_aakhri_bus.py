"""Kanha Aakhri Bus: Raat ke 12 baje maa ki dawa aur aakhri bus chhoot gayi (~25 s, 5 scenes).

Kalpanik prerak katha: at midnight with his mother's medicine in hand, a young man misses the last bus to his
village and has no money for a taxi. He prays to Kanha; an old bus stops with a kind, glowing driver who drops
him home. When he steps forward to pay, the seat is empty and only a glowing mor-pankh rests on the steering
wheel as Shri Krishna gives Abhaya darshan.
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import ell, eye, group, hand, ink, limb, place, shade, sheen, smooth

from kathas.daadi_morpankh import FEET, kanha_light
from kathas.eklavya_krishna import sparkle_burst

TOPIC = "KARM AUR KRIPA KANHA AAKHRI BUS MAA KI DAWA MORPANKH"
OUTPUTS = {"edge": "kanha_aakhri_bus_short.mp4", "files": "kanha_aakhri_bus_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 78
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SKIN_BOY = hexc("#CE966C")
SKIN_DRV = hexc("#C48A5E")
HAIR_C = hexc("#1B1412")
SHIRT_C = hexc("#355C8A")
SHIRT_L = hexc("#4A75A8")
PANT_C = hexc("#262D3D")
SHOE_C = hexc("#1E1A18")
KHAKI_C = hexc("#BFA57A")
KHAKI_P = hexc("#5B4C3A")
GOLD_AURA = hexc("#FFD670")
BUS_RED = hexc("#A8322D")
BUS_CREAM = hexc("#E8DCC4")

SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - emotional bhakti miracle; labelled in the description.",
    "Shri Krishna iconography (mor-pankh, pitambar, bansuri, abhaya mudra) follows common bhakti tradition.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Midnight lonely bus stop: taillights of last bus vanish, boy holds medicine box with worried face, faint Kanha glow in sky",
        "vo": [
            ("punch", [("रात के बारह बजे थे", "RAAT KE BAARAH BAJE THE"),
                       ("हाथ में माँ की दवा थी", "HAATH MEIN MAA KI DAWA THI"),
                       ("और आंखों के सामने", "AUR AANKHON KE SAAMNE"),
                       ("गांव की आखिरी बस छूट गई।", "GAON KI AAKHRI BUS CHHOOT GAYI.")], 0.04),
        ],
    },
    {
        "key": "prayer",
        "text": "",
        "visual": "Boy shows empty pocket then folds hands looking up in prayer; warm golden Kanha aura glows in night sky",
        "vo": [
            ("build", [("पास एक भी रुपया नहीं बचा था", "PAAS EK BHI RUPAYA NAHI BACHA THA"),
                       ("कि टैक्सी कर सके।", "KI TAXI KAR SAKE."),
                       ("उसने आसमान की तरफ देखा", "USNE AASMAAN KI TARAF DEKHA"),
                       ("और कहा कान्हा अब बस तू ही", "AUR KAHA KANHA AB BAS TU HI"),
                       ("माँ तक पहुंचा सकता है।", "MAA TAK PAHUCHA SAKTA HAI.")], 0.04),
        ],
    },
    {
        "key": "bus",
        "text": "",
        "visual": "An old warm-lit bus pulls up at the stop; the kind glowing driver smiles inviting the boy in",
        "vo": [
            ("tell", [("तभी एक पुरानी बस", "TABHI EK PURANI BUS"),
                      ("उसके पास आकर रुकी।", "USKE PAAS AAKAR RUKI."),
                      ("एक मुस्कुराते हुए ड्राइवर ने कहा", "EK MUSKURATE HUE DRIVER NE KAHA"),
                      ("बैठ जा बेटा", "BAITH JA BETA"),
                      ("मैं भी उसी गांव जा रहा हूँ।", "MAIN BHI USI GAON JA RAHA HOON.")], 0.04),
        ],
    },
    {
        "key": "payoff",
        "text": "",
        "visual": "Inside bus cabin at home: boy steps forward to pay, driver seat is empty with a glowing mor-pankh on the steering wheel",
        "vo": [
            ("awe", [("घर पहुंच कर जब वो", "GHAR PAHUCH KAR JAB WO"),
                     ("किराया देने आगे बढ़ा", "KIRAYA DENE AAGE BADHA"),
                     ("तो सीट खाली थी", "TO SEAT KHALI THI"),
                     ("और स्टीयरिंग पर सिर्फ", "AUR STEERING PAR SIRF"),
                     ("एक मोरपंख रखा था।", "EK MORPANKH RAKHA THA.")], 0.04),
        ],
    },
    {
        "key": "darshan",
        "text": "",
        "visual": "Radiant Shri Krishna gives smiling Abhaya darshan above the glowing mor-pankh as the boy folds his hands in devotion",
        "vo": [
            ("awe", [("अगर आप भी कान्हा जी पर", "AGAR AAP BHI KANHA JI PAR"),
                     ("विश्वास करते हैं", "VISHWAS KARTE HAIN"),
                     ("तो कमेंट में जय श्री कृष्ण", "TO COMMENT MEIN JAI SHRI KRISHNA"),
                     ("जरूर लिखें।", "ZAROOR LIKHEN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "BAARAH": GOLD_AURA, "MAA": hexc("#FF9E80"), "DAWA": hexc("#82C4FF"), "AAKHRI": hexc("#FF8A80"),
    "CHHOOT": hexc("#FF8A80"), "RUPAYA": hexc("#FF8A80"), "TAXI": hexc("#FF8A80"), "KANHA": GOLD_AURA,
    "BUS": GOLD_AURA, "DRIVER": GOLD_AURA, "BAITH": hexc("#82C4FF"), "GAON": hexc("#82C4FF"),
    "SEAT": hexc("#82C4FF"), "KHALI": hexc("#FF8A80"), "MORPANKH": hexc("#69F0AE"),
    "VISHWAS": GOLD_AURA, "JAI": GOLD_AURA, "KRISHNA": GOLD_AURA, "ZAROOR": hexc("#69F0AE"),
})


# =============================================================================
# Humanoid helpers (articulated hands, shoes, detailed faces)
# =============================================================================
def human_hand(ctx, x, y, ang, skin, scale=1.0, grip=False):
    """Articulated human hand with palm, thumb, and 4 fingers."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(scale, scale)
    # Palm
    ell(ctx, 0, 0, 15, 18)
    ink(ctx, skin, 2.5)
    # Thumb
    limb(ctx, [(-11, 2), (-21, -8), (-24, -18)], skin, 9)
    # 4 fingers
    f_len = 14 if grip else 22
    for i, fx in enumerate((-8, -2, 4, 10)):
        bend = 6 if grip else 0
        limb(ctx, [(fx, -12), (fx + bend * 0.4, -12 - f_len * 0.55), (fx + bend, -12 - f_len)], skin, 7.5)
    ctx.restore()


def shoe(ctx, x, y, dir_x=1):
    """Human sneaker/shoe with sole."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(dir_x, 1)
    smooth(ctx, [(-24, -16), (8, -20), (34, -8), (38, 4), (-26, 4)], k=0.12)
    ink(ctx, SHOE_C, 3)
    line(ctx, [(-25, 2), (37, 2)], hexc("#E8E6E1"), 6)
    ctx.restore()


def human_head(ctx, t, skin, hair_c, mood="worried", look=(0.0, 0.0), age="young", seed=1):
    """Expressive human head with jawline, ears, nose, brows, blinking eyes, layered hair."""
    # Neck
    rrect(ctx, -22, -622, 44, 48, 12)
    ink(ctx, shade(skin, 0.9), 3)
    # Ears
    for side in (-1, 1):
        ell(ctx, side * 74, -678, 13, 22)
        ink(ctx, shade(skin, 0.92), 2.5)
    # Jaw + face contour
    smooth(ctx, [
        (-70, -708), (-72, -662), (-46, -616), (0, -604),
        (46, -616), (72, -662), (70, -708), (48, -748), (-48, -748)
    ], k=0.14)
    ink(ctx, skin, 3.5)
    sheen(ctx, -22, -706, 26, 18, 0.14)

    # Hair (back/top mass)
    if age == "young":
        smooth(ctx, [
            (-76, -692), (-82, -742), (-44, -778), (12, -784),
            (66, -764), (82, -722), (72, -692), (48, -722),
            (10, -732), (-32, -722), (-58, -714)
        ], k=0.14)
        ink(ctx, hair_c, 3)
        line(ctx, [(-34, -756), (16, -762), (48, -742)], hexc("#3D312D"), 4, 0.45)
    else:
        # Neat driver hair with subtle grey-black waves
        smooth(ctx, [
            (-75, -695), (-78, -744), (-34, -772), (24, -774),
            (72, -748), (76, -695), (52, -726), (0, -734), (-52, -726)
        ], k=0.13)
        ink(ctx, hair_c, 3)

    # Eyes
    lx, ly = look
    for side in (-1, 1):
        ex, ey = side * 28, -680
        eye(ctx, ex, ey, 14, 15, t, look=(lx, ly), iris=hexc("#2C1C14"), lid=0.08 if mood == "smile" else 0.0,
            skin=skin, seed=seed + side)
        # Eyebrows
        if mood == "worried":
            line(ctx, [(ex - 16, ey - 18), (ex + 14, ey - 24)], hair_c, 5)
        elif mood == "pray":
            line(ctx, [(ex - 15, ey - 22), (ex + 14, ey - 26)], hair_c, 5)
        else:
            line(ctx, [(ex - 16, ey - 22), (ex + 15, ey - 22)], hair_c, 5)

    # Nose
    line(ctx, [(0, -680), (-4, -654), (6, -650)], shade(skin, 0.72), 3.2)

    # Mouth
    if mood == "worried":
        line(ctx, [(-16, -628), (0, -634), (16, -628)], shade(skin, 0.55), 4)
    elif mood == "pray":
        ell(ctx, 0, -630, 10, 6)
        ink(ctx, hexc("#8E423E"), 2.5)
    else:
        # Warm gentle smile
        smooth(ctx, [(-20, -632), (-8, -622), (8, -622), (20, -632)], k=0.2)
        rgba(ctx, hexc("#7A3430"))
        ctx.set_line_width(4)
        ctx.stroke()


def medicine_box(ctx, x, y, ang=0.0):
    """White/blue medicine packet with red medical cross."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    rrect(ctx, -28, -20, 56, 40, 6)
    ink(ctx, hexc("#F6F8FC"), 3)
    ctx.rectangle(-28, 6, 56, 12)
    rgba(ctx, hexc("#2E7D9E"))
    ctx.fill()
    # Red cross
    ctx.rectangle(-4, -13, 8, 18)
    ctx.rectangle(-9, -8, 18, 8)
    rgba(ctx, hexc("#D32F2F"))
    ctx.fill()
    ctx.restore()


# =============================================================================
# Characters
# =============================================================================
def young_man(ctx, x, y, s, t, pose="hold_med", mood="worried", look=(0.0, 0.0), flip=False, a=1.0):
    """Well-proportioned young man with articulated limbs, fingers, shoes, and shirt."""
    def draw():
        place(ctx, x, y, s, t, flip)

        # Legs with knees and shoes (single smooth limb per leg so no knee seam)
        step = 18 * math.sin(t * 7) if pose == "walk" else 0.0
        for side in (-1, 1):
            kx = side * 40 + side * step * 0.5
            fx = side * 44 + side * step
            limb(ctx, [(side * 36, -345), (kx, -195), (fx, -22)], PANT_C, 44)
            shoe(ctx, fx, -8, dir_x=1 if side > 0 else -1)

        # Waist + belt
        rrect(ctx, -84, -378, 168, 42, 12)
        ink(ctx, PANT_C, 3)
        rrect(ctx, -84, -382, 168, 16, 4)
        ink(ctx, hexc("#3B281E"), 2.5)
        rrect(ctx, -14, -383, 28, 18, 3)
        ink(ctx, hexc("#D4AF37"), 2)

        # Torso (collared shirt with chest pocket & buttons)
        smooth(ctx, [
            (-96, -546), (-50, -568), (50, -568), (96, -546),
            (98, -452), (82, -374), (-82, -374), (-98, -452)
        ], k=0.12)
        ink(ctx, SHIRT_C, 3.5)
        sheen(ctx, -38, -485, 28, 42, 0.14)
        # Collar & placket
        line(ctx, [(-26, -568), (0, -534), (26, -568)], SHIRT_L, 5)
        line(ctx, [(0, -534), (0, -378)], shade(SHIRT_C, 0.72), 3)
        rrect(ctx, 26, -510, 34, 38, 4)
        ink(ctx, SHIRT_L, 2)

        # Arms & hands
        Ls, Rs = (-96, -534), (96, -534)
        if pose == "hold_med":
            arms = [
                (Ls, (-124, -448), (-42, -452), -0.3, True),
                (Rs, (124, -448), (44, -452), 0.3, True),
            ]
        elif pose == "empty_pocket":
            arms = [
                (Ls, (-136, -452), (-96, -374), 0.2, False),
                (Rs, (138, -454), (176, -422), -0.8, False),
            ]
        elif pose == "namaste":
            arms = [
                (Ls, (-110, -456), (-18, -516), 0.45, False),
                (Rs, (110, -456), (18, -516), -0.45, False),
            ]
        elif pose == "offer_pay":
            arms = [
                (Ls, (-120, -444), (-52, -430), 0.2, True),
                (Rs, (132, -468), (198, -492), 1.1, False),
            ]
        else:  # stand / awe
            arms = [
                (Ls, (-126, -442), (-118, -356), 0.05, False),
                (Rs, (126, -442), (118, -356), -0.05, False),
            ]

        if pose == "namaste":
            for (sx, sy), (ex, ey), (hx, hy), _, _ in arms:
                limb(ctx, [(sx, sy), (ex, ey)], SHIRT_L, 34)
                limb(ctx, [(ex, ey), (hx, hy)], SKIN_BOY, 26)
            # Clean joined palms for namaste
            smooth(ctx, [(-16, -512), (-10, -562), (0, -572), (10, -562), (16, -512), (0, -502)], k=0.14)
            ink(ctx, SKIN_BOY, 3)
            line(ctx, [(0, -570), (0, -505)], shade(SKIN_BOY, 0.72), 2.5)
        else:
            for (sx, sy), (ex, ey), (hx, hy), hang, grip in arms:
                limb(ctx, [(sx, sy), (ex, ey)], SHIRT_L, 34)
                limb(ctx, [(ex, ey), (hx, hy)], SKIN_BOY, 26)
                human_hand(ctx, hx, hy, hang, SKIN_BOY, scale=0.95, grip=grip)

        if pose == "hold_med":
            medicine_box(ctx, 2, -456, -0.08)
        elif pose == "offer_pay":
            # Note in right hand
            ctx.save()
            ctx.translate(216, -504)
            ctx.rotate(-0.2)
            rrect(ctx, -22, -12, 44, 24, 3)
            ink(ctx, hexc("#98D49E"), 2.5)
            ctx.restore()

        human_head(ctx, t, SKIN_BOY, HAIR_C, mood=mood, look=look, age="young", seed=11)
        ctx.restore()

    group(ctx, a, draw)


def kind_driver(ctx, x, y, s, t, pose="wave", look=(-0.5, 0.0), flip=False, a=1.0):
    """Warm, serene bus driver (Kanha in human guise) with khaki shirt & subtle golden aura."""
    def draw():
        place(ctx, x, y, s, t, flip)
        glow(ctx, 0, -520, 290, GOLD_AURA, 0.25)

        for side in (-1, 1):
            limb(ctx, [(side * 38, -345), (side * 42, -195), (side * 44, -22)], KHAKI_P, 46)
            shoe(ctx, side * 44, -8, dir_x=1 if side > 0 else -1)

        rrect(ctx, -88, -378, 176, 42, 12)
        ink(ctx, KHAKI_P, 3)
        smooth(ctx, [
            (-102, -546), (-52, -570), (52, -570), (102, -546),
            (104, -452), (86, -374), (-86, -374), (-104, -452)
        ], k=0.12)
        ink(ctx, KHAKI_C, 3.5)
        line(ctx, [(-28, -570), (0, -534), (28, -570)], shade(KHAKI_C, 0.8), 5)

        Ls, Rs = (-102, -534), (102, -534)
        if pose == "wave":
            arms = [
                (Ls, (-142, -468), (-190, -516), -0.9, False),
                (Rs, (130, -445), (120, -365), -0.1, False),
            ]
        else:
            arms = [
                (Ls, (-130, -445), (-120, -365), 0.1, False),
                (Rs, (130, -445), (120, -365), -0.1, False),
            ]
        for (sx, sy), (ex, ey), (hx, hy), hang, grip in arms:
            limb(ctx, [(sx, sy), (ex, ey)], KHAKI_C, 36)
            limb(ctx, [(ex, ey), (hx, hy)], SKIN_DRV, 28)
            human_hand(ctx, hx, hy, hang, SKIN_DRV, scale=0.98, grip=grip)

        human_head(ctx, t, SKIN_DRV, HAIR_C, mood="smile", look=look, age="driver", seed=29)
        ctx.restore()

    group(ctx, a, draw)


# =============================================================================
# Backgrounds & Props
# =============================================================================
def midnight_stop_bg(ctx, t, kanha_glow=0.4):
    """Lonely midnight bus stop: starry sky, moon, streetlamp pool, road, stop shelter."""
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for at, c in ((0.0, "#070B1E"), (0.55, "#111A36"), (1.0, "#212D4D")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, GROUND + 80)
    ctx.fill()

    dv.stars(ctx, t, n=55, a=0.75)
    glow(ctx, 830, 310, 210, hexc("#E8EFFF"), 0.28)
    circle(ctx, 830, 310, 48, hexc("#F5F7FF"))

    # Subtle Kanha divine presence in the night sky
    if kanha_glow > 0:
        kanha_light(ctx, 540, 340, t, a=kanha_glow * 0.75)

    # Distant trees silhouette
    for i in range(9):
        tx = 80 + i * 135
        ell(ctx, tx, GROUND - 85, 95, 75)
        rgba(ctx, hexc("#0D1526"))
        ctx.fill()

    # Road & pavement
    ctx.rectangle(-80, GROUND - 35, W + 160, H - GROUND + 120)
    rgba(ctx, hexc("#1B202C"))
    ctx.fill()
    line(ctx, [(-80, GROUND - 35), (W + 80, GROUND - 35)], hexc("#4A5568"), 5)
    for i in range(6):
        rx = (i * 220) - 40
        rrect(ctx, rx, GROUND + 115, 110, 12, 4)
        rgba(ctx, hexc("#D6C68A"), 0.55)
        ctx.fill()

    # Streetlamp on left
    line(ctx, [(165, FEET), (165, 360), (265, 360)], hexc("#2E384D"), 14)
    glow(ctx, 265, 375, 290, hexc("#FFE094"), 0.34)
    ell(ctx, 265, 370, 26, 12)
    ink(ctx, hexc("#FFF2B8"), 2)

    # Bus stop sign post
    line(ctx, [(860, FEET), (860, 560)], hexc("#39465E"), 10)
    rrect(ctx, 818, 515, 84, 56, 8)
    ink(ctx, hexc("#28558A"), 3)


def departing_bus(ctx, x, y, s=1.0):
    """Red/cream rural bus rear view with glowing red taillights."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -180, -340, 360, 300, 24)
    ink(ctx, BUS_RED, 4)
    rrect(ctx, -165, -315, 330, 125, 12)
    ink(ctx, BUS_CREAM, 3)
    rrect(ctx, -140, -295, 280, 90, 8)
    ink(ctx, hexc("#1A2436"), 2)
    # Wheels
    for wx in (-120, 120):
        rrect(ctx, wx - 28, -40, 56, 48, 8)
        ink(ctx, hexc("#141418"), 3)
    # Red taillights
    for lx in (-142, 142):
        glow(ctx, lx, -110, 65, hexc("#FF3B30"), 0.75)
        circle(ctx, lx, -110, 18, hexc("#FF5A4E"))
    ctx.restore()


def bus_front_side(ctx, x, y, t, door_open=1.0):
    """Warm-lit old village bus arriving from the right with glowing headlight & open door."""
    ctx.save()
    ctx.translate(x, y)
    # Body
    rrect(ctx, -40, -450, 740, 410, 26)
    ink(ctx, BUS_RED, 4)
    rrect(ctx, -36, -340, 732, 145, 4)
    ink(ctx, BUS_CREAM, 3)
    # Windshield + side windows
    rrect(ctx, -12, -415, 190, 155, 14)
    ink(ctx, hexc("#23334D"), 3)
    for wx in (210, 390):
        rrect(ctx, wx, -415, 150, 130, 10)
        ink(ctx, hexc("#FFE699"), 3)
    # Open door glowing warm
    if door_open > 0.1:
        rrect(ctx, 50, -340, 125, 300, 8)
        ink(ctx, hexc("#FFF1C2"), 3)
        glow(ctx, 112, -200, 170, GOLD_AURA, 0.35 * door_open)
    # Headlight
    glow(ctx, -40, -115, 140, hexc("#FFF2A8"), 0.55)
    circle(ctx, -35, -115, 22, hexc("#FFF8D0"))
    # Wheels
    for wx in (90, 520):
        circle(ctx, wx, -25, 62, hexc("#181A20"))
        circle(ctx, wx, -25, 28, hexc("#7A8290"))
    ctx.restore()


def morpankh_prop(ctx, x, y, s, t, ang=0.0):
    """Detailed glowing peacock feather."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang + 0.04 * math.sin(t * 3))
    ctx.scale(s, s)
    glow(ctx, 0, -45, 120, GOLD_AURA, 0.45)
    line(ctx, [(0, 45), (0, -45)], hexc("#8BC34A"), 5)
    ell(ctx, 0, -48, 34, 48)
    ink(ctx, hexc("#1B8A5A"), 2)
    ell(ctx, 0, -52, 22, 32)
    ink(ctx, hexc("#145EA8"), 2)
    ell(ctx, 0, -54, 12, 18)
    ink(ctx, hexc("#141936"), 1.5)
    circle(ctx, 3, -58, 4, hexc("#FFF2A8"))
    ctx.restore()


def bus_cabin_bg(ctx, t):
    """Inside bus cabin view facing the steering wheel and empty driver seat."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#10192E"), (0.55, "#1E2D4C"), (1.0, "#141824")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Large front windshield looking out at dawn village road
    rrect(ctx, 110, 210, 860, 460, 22)
    ink(ctx, hexc("#1B2840"), 8)
    dv.stars(ctx, t, n=25, a=0.4)
    glow(ctx, 540, 480, 320, GOLD_AURA, 0.35)

    # Dashboard
    rrect(ctx, 80, 670, 920, 120, 16)
    ink(ctx, hexc("#2A2E3B"), 4)

    # Empty driver seat
    rrect(ctx, 270, 620, 220, 260, 24)
    ink(ctx, hexc("#5B3A26"), 4)
    rrect(ctx, 250, 860, 260, 65, 16)
    ink(ctx, hexc("#442B1C"), 4)

    # Steering wheel
    ctx.save()
    ctx.translate(380, 690)
    circle(ctx, 0, 0, 108, hexc("#1E2028"), 0.0)
    rgba(ctx, hexc("#1E2028"))
    ctx.set_line_width(18)
    ctx.arc(0, 0, 98, 0, 2 * math.pi)
    ctx.stroke()
    line(ctx, [(-96, 0), (96, 0)], hexc("#2F3340"), 12)
    line(ctx, [(0, 0), (0, 96)], hexc("#2F3340"), 12)
    ctx.restore()

    # Bus floor
    ctx.rectangle(-80, GROUND - 35, W + 160, H - GROUND + 120)
    rgba(ctx, hexc("#1D212B"))
    ctx.fill()


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def beats(self, d):
        return {"chhoot": self.cue("CHHOOT", d * 0.7)}

    def events(self, d):
        b = getattr(self, "b", None) or self.beats(d)
        return [(0.15, "whoosh", 0.5), (b["chhoot"], "soft_thud", 0.5)]

    def draw(self, ctx, t, d):
        midnight_stop_bg(ctx, t, kanha_glow=0.45)
        # Bus speeds away into distance
        u = clamp(t / max(d, 0.1))
        bx = lerp(650, 960, u)
        by = lerp(FEET - 40, FEET - 150, u)
        bs = lerp(0.85, 0.36, u)
        departing_bus(ctx, bx, by, bs)
        # Boy in foreground left-center holding medicine
        young_man(ctx, 320, FEET, 0.74, t, pose="hold_med", mood="worried", look=(0.7, 0.0))


class Prayer(Cued):
    def beats(self, d):
        return {"kaha": self.cue("KANHA", d * 0.38)}

    def events(self, d):
        b = getattr(self, "b", None) or self.beats(d)
        return [(b["kaha"], "shimmer", 0.55)]

    def draw(self, ctx, t, d):
        b = getattr(self, "b", None) or self.beats(d)
        u = clamp((t - b["kaha"]) / 0.35)
        midnight_stop_bg(ctx, t, kanha_glow=lerp(0.45, 0.95, u))
        pose = "empty_pocket" if t < b["kaha"] else "namaste"
        mood = "worried" if t < b["kaha"] else "pray"
        look = (0.0, -0.6) if t >= b["kaha"] else (-0.2, 0.3)
        young_man(ctx, 500, FEET, 0.76, t, pose=pose, mood=mood, look=look)
        if t >= b["kaha"]:
            sparkle_burst(ctx, 540, 380, t - b["kaha"], n=10)


class BusArrives(Cued):
    def beats(self, d):
        return {"ruki": self.cue("RUKI", d * 0.25), "kaha": self.cue("KAHA", d * 0.55)}

    def events(self, d):
        b = getattr(self, "b", None) or self.beats(d)
        return [(0.1, "whoosh", 0.4), (b["kaha"], "ghanti", 0.5)]

    def draw(self, ctx, t, d):
        b = getattr(self, "b", None) or self.beats(d)
        midnight_stop_bg(ctx, t, kanha_glow=0.65)
        u = clamp(t / max(b["ruki"], 0.35))
        bus_x = lerp(1140, 560, 1 - (1 - u) ** 2)
        bus_front_side(ctx, bus_x, FEET, t, door_open=1.0 if t >= b["ruki"] else 0.0)
        if t >= b["ruki"]:
            kind_driver(ctx, bus_x - 36, FEET, 0.72, t, pose="wave", look=(-0.7, 0.0))
        young_man(ctx, 255, FEET, 0.73, t, pose="hold_med", mood="smile" if t >= b["kaha"] else "worried",
                  look=(0.7, -0.1))


class Payoff(Cued):
    def beats(self, d):
        return {"morpankh": self.cue("MORPANKH", d * 0.68)}

    def events(self, d):
        b = getattr(self, "b", None) or self.beats(d)
        return [(b["morpankh"], "shimmer", 0.7)]

    def draw(self, ctx, t, d):
        b = getattr(self, "b", None) or self.beats(d)
        bus_cabin_bg(ctx, t)
        morpankh_prop(ctx, 380, 680, 1.35, t, ang=-0.25)
        if t >= b["morpankh"]:
            sparkle_burst(ctx, 380, 640, t - b["morpankh"], n=14)
        young_man(ctx, 760, FEET, 0.74, t, pose="offer_pay", mood="worried", look=(-0.7, -0.2), flip=True)


class Darshan(Cued):
    def beats(self, d):
        return {"krishna": self.cue("KRISHNA", d * 0.6)}

    def events(self, d):
        return [(0.15, "ghanti", 0.6)]

    def draw(self, ctx, t, d):
        bus_cabin_bg(ctx, t)
        kanha_light(ctx, 410, 420, t, a=0.95)
        morpankh_prop(ctx, 380, 680, 1.4, t, ang=-0.25)
        dv.krishna(ctx, 350, FEET - 40, 0.70, t, pose="bless", look=(0.6, 0.1))
        young_man(ctx, 760, FEET, 0.73, t, pose="namaste", mood="smile", look=(-0.7, -0.2), flip=True)
        sparkle_burst(ctx, 360, 460, t, n=12)
        # Smooth loop into Hook first frame in last 0.45 s
        if t > d - 0.45 and d > 0.6:
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENES = [Hook, Prayer, BusArrives, Payoff, Darshan]
SCENE_CLASSES = {"hook": Hook, "prayer": Prayer, "bus": BusArrives, "payoff": Payoff, "darshan": Darshan}

UPLOAD = {
    "titles": [
        "Raat 12 Baje Aakhri Bus Chhoot Gayi... Phir Kanha Khud Driver Bankar Aaye! #shorts",
        "Maa Ki Dawa Aur Aakhri Bus... Steering Par Mila Morpankh! #shorts #krishna",
        "Jab Jeb Khali Thi Tab Kanha Ne Khud Bus Chalayi! #shorts #jaishrikrishna",
    ],
    "thumb_text": "KANHA DRIVER BANKE AAYE!",
    "queries": [
        "kanha ji chamatkar story hindi",
        "krishna bus driver story shorts",
        "divya rahasya kanha ji",
    ],
    "description": (
        "Kalpanik prerak katha: Raat ke 12 baje maa ki dawa haath mein liye jab ek ladke ki aakhri bus "
        "chhoot gayi aur jeb mein ek rupaya nahi tha, tab usne Kanha ko pukara — aur ek muskurate driver "
        "ne use ghar pahuncha kar steering par sirf ek morpankh chhoda.\n\n"
        "#Shorts #JaiShriKrishna #DivyaRahasya #KanhaJi #PrerakKatha"
    ),
    "tags": [
        "jai shri krishna", "kanha ji story", "krishna chamatkar", "divya rahasya",
        "hindi devotional shorts", "maa ki dawa story",
    ],
    "hashtags": ["#Shorts", "#JaiShriKrishna", "#DivyaRahasya"],
    "pinned_comment": (
        "Agar aapki bhi aakhri bus ya umeed kabhi chhooti hai aur Kanha ji ne raasta dikhaya hai, "
        "to comment mein JAI SHRI KRISHNA likho — hum sab milke aapki maa aur parivar ke liye prarthana karenge!"
    ),
}


def thumbnail(ctx):
    midnight_stop_bg(ctx, 0.5, kanha_glow=0.9)
    bus_front_side(ctx, 560, FEET, 0.5, door_open=1.0)
    dv.krishna(ctx, 760, FEET - 20, 0.74, 0.5, pose="bless", flip=True)
    young_man(ctx, 280, FEET, 0.75, 0.5, pose="namaste", mood="pray", look=(0.6, -0.2))
    text(ctx, "AAKHRI BUS?", 540, 175, 108, GOLD_AURA, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "DRIVER KHUD KANHA THE!", 540, 290, 58, (1.0, 1.0, 1.0), font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "DIVYA RAHASYA", 540, 1800, 40, GOLD_AURA, a=0.85)
