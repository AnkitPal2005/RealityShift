"""Kisan Fasal Mahadev: Gareeb kisan ne aakhri fasal Mahadev ko samarpit ki (~21.5s, 5 scenes).

Kalpanik prerak katha: a poor farmer's crops dry up completely. Instead of losing faith, he offers
his last remaining bundle of grain at Mahadev's shivling. Next morning, his field blooms lush green
and Mahadev's radiant trishul & darshan bless him.
Miracle-First hook at 0:00, ends on divine darshan (no spoken CTA tail), Mahadev in every scene.
"""

import math
import cairo

from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import ell, ink, limb, smooth, eye
from kathas.ravan import mahadev, shivling
from kathas.bees_baar_reject import shiv_temple, shiv_light
from kathas.daadi_morpankh import FEET

TOPIC = "KISAN FASAL MAHADEV CHAMATKAR"
OUTPUTS = {"edge": "kisan_fasal_mahadev_short.mp4", "files": "kisan_fasal_mahadev_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 84
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SHIV_BLUE = hexc("#9FD0FF")
SAFFRON = hexc("#FF9933")
DRY_C = hexc("#8D6E63")
GREEN_C = hexc("#2E8B57")
GREEN_L = hexc("#69F0AE")
SKIN_K = hexc("#B87D52")
DHOTI_C = hexc("#F3EDE2")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - emotional bhakti miracle; labelled in description.",
    "Mahadev iconography (jata, crescent moon, trishul, shivling) follows traditional Shaiva art.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Miracle-First: glowing rain & Mahadev's golden-blue aura pouring over a farmer's field",
        "vo": [
            ("punch", [("उस रात महादेव ने खुद", "US RAAT MAHADEV NE KHUD"),
                       ("गरीब किसान का", "GAREEB KISAN KA"),
                       ("सूखा खेत भर दिया।", "SOOKHA KHET BHAR DIYA.")], 0.04),
        ],
    },
    {
        "key": "dry",
        "text": "",
        "visual": "Farmer kneels weeping beside dry cracked field; faint Mahadev trishul glow shines in sky",
        "vo": [
            ("build", [("साल भर की सूखी फसल देखकर", "SAAL BHAR KI SOOKHI FASAL DEKHKAR"),
                       ("किसान की आंखों से", "KISAN KI AANKHON SE"),
                       ("आंसू निकल आए।", "AANSU NIKAL AAYE.")], 0.04),
        ],
    },
    {
        "key": "mandir",
        "text": "",
        "visual": "Inside temple: farmer offers his last golden grain bundle at shivling under Mahadev's aura",
        "vo": [
            ("tell", [("उसने अपनी आखिरी बची फसल भी", "USNE APNI AAKHRI BACHI FASAL BHI"),
                      ("मंदिर में शिव चरणों में", "MANDIR MEIN SHIV CHARNON MEIN"),
                      ("रख दी।", "RAKH DI.")], 0.04),
        ],
    },
    {
        "key": "green",
        "text": "",
        "visual": "Morning dawn: lush green crops swaying in the breeze with golden Mahadev light above",
        "vo": [
            ("awe", [("अगली सुबह खेत पहुंचा तो", "AGLI SUBAH KHET PAHUCHA TO"),
                     ("चारों तरफ हरियाली", "CHARON TARAF HARIYALI"),
                     ("लहरा रही थी।", "LEHRA RAHI THI.")], 0.04),
        ],
    },
    {
        "key": "darshan",
        "text": "",
        "visual": "Radiant Mahadev gives smiling Abhaya darshan in the green field as farmer folds hands",
        "vo": [
            ("awe", [("और मेड़ पर उसे", "AUR MED PAR USE"),
                     ("महादेव का चमकता त्रिशूल", "MAHADEV KA CHAMAKTA TRISHUL"),
                     ("दिखाई दिया।", "DIKHAI DIYA.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "MAHADEV": SHIV_BLUE, "GAREEB": GOLD_HI, "KISAN": GOLD_HI, "SOOKHA": hexc("#FF8A80"),
    "FASAL": GOLD_HI, "AANSU": hexc("#82C4FF"), "SHIV": SHIV_BLUE, "CHARNON": GOLD_HI,
    "HARIYALI": GREEN_L, "TRISHUL": GOLD_HI, "CHAMAKTA": GOLD_HI,
})


def field_bg(ctx, t, lush=False, rain=False):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    if lush:
        g.add_color_stop_rgba(0.0, *hexc("#1B3B6F"), 1.0)
        g.add_color_stop_rgba(0.6, *hexc("#5885AF"), 1.0)
        g.add_color_stop_rgba(1.0, *hexc("#F5C469"), 1.0)
    else:
        g.add_color_stop_rgba(0.0, *hexc("#1D192B"), 1.0)
        g.add_color_stop_rgba(1.0, *hexc("#5C4033"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, GROUND)
    ctx.fill()

    # Soil
    rgba(ctx, GREEN_C if lush else DRY_C, 1.0)
    ctx.rectangle(0, GROUND - 30, W, H - GROUND + 30)
    ctx.fill()

    # Crop stalks
    for i in range(18):
        cx = 55 + i * 58
        sway = 8 * math.sin(t * 2.5 + i) if lush else 0
        col = GREEN_L if lush else hexc("#A1887F")
        line(ctx, [(cx, GROUND - 15), (cx + sway, GROUND - (105 if lush else 45))], col, 6)

    if rain:
        rgba(ctx, SHIV_BLUE, 0.55)
        ctx.set_line_width(3)
        for i in range(24):
            rx = (i * 97 + int(t * 40)) % W
            ry = 220 + ((i * 157 + int(t * 480)) % 900)
            ctx.move_to(rx, ry)
            ctx.line_to(rx - 8, ry + 32)
            ctx.stroke()


def farmer(ctx, x, y, s, t, pose="stand", sad=False, flip=False, a=1.0):
    def draw():
        dv.place(ctx, x, y, s, t, flip)
        # Dhoti
        smooth(ctx, [(-68, -280), (68, -280), (78, -25), (-78, -25)])
        ink(ctx, DHOTI_C, 4)
        # Kurta
        smooth(ctx, [(-80, -475), (80, -475), (72, -275), (-72, -275)])
        ink(ctx, hexc("#E0D5C5"), 4)
        # Arms
        if pose == "namaste":
            limb(ctx, [(-72, -450), (-45, -365), (-12, -395)], hexc("#E0D5C5"), 28)
            limb(ctx, [(72, -450), (45, -365), (12, -395)], hexc("#E0D5C5"), 28)
            ell(ctx, 0, -400, 18, 22)
            ink(ctx, SKIN_K, 3.5)
        else:
            limb(ctx, [(-72, -450), (-95, -360), (-82, -280)], hexc("#E0D5C5"), 28)
            limb(ctx, [(72, -450), (95, -360), (82, -280)], hexc("#E0D5C5"), 28)
        # Head + Farmer Gamcha/Turban
        ell(ctx, 0, -555, 60, 68)
        ink(ctx, SKIN_K, 4)
        smooth(ctx, [(-64, -580), (0, -645), (64, -580), (54, -555), (-54, -555)])
        ink(ctx, SAFFRON, 4)
        eye(ctx, -20, -558, 11, 13, t)
        eye(ctx, 20, -558, 11, 13, t)
        # Smile or sad mouth
        ctx.move_to(-16, -518)
        if sad:
            ctx.curve_to(-6, -530, 6, -530, 16, -518)
        else:
            ctx.curve_to(-6, -506, 6, -506, 16, -518)
        rgba(ctx, hexc("#4A2218"), 0.95)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.restore()
    dv.group(ctx, a, draw)


class Hook:
    def beats(self, d):
        return {"rain": d * 0.4}

    def events(self, d):
        return [(0.05, "shimmer", 0.65)]

    def draw(self, ctx, t, d):
        field_bg(ctx, t, lush=True, rain=True)
        shiv_light(ctx, 540, 0.72, t, a=0.45)
        mahadev(ctx, 740, FEET, 0.72, t, pose="bless", flip=True, a=0.75)
        farmer(ctx, 300, FEET, 0.72, t, pose="namaste", sad=False, flip=False)


class Dry:
    def beats(self, d):
        return {"cry": d * 0.5}

    def events(self, d):
        return [(0.1, "soft_thud", 0.5)]

    def draw(self, ctx, t, d):
        field_bg(ctx, t, lush=False, rain=False)
        shiv_light(ctx, 740, 0.72, t, a=0.25)
        mahadev(ctx, 760, FEET, 0.70, t, pose="bless", flip=True, a=0.28)
        farmer(ctx, 310, FEET, 0.72, t, pose="stand", sad=True, flip=False)


class Mandir:
    def beats(self, d):
        return {"offer": d * 0.5}

    def events(self, d):
        return [(0.1, "ghanti", 0.6)]

    def draw(self, ctx, t, d):
        shiv_temple(ctx, t)
        shivling(ctx, 720, FEET, 0.76, t)
        mahadev(ctx, 730, FEET, 0.72, t, pose="bless", flip=True, a=0.38)
        farmer(ctx, 310, FEET, 0.72, t, pose="namaste", sad=False, flip=False)


class Green:
    def beats(self, d):
        return {"bloom": d * 0.4}

    def events(self, d):
        return [(0.1, "shimmer", 0.6)]

    def draw(self, ctx, t, d):
        field_bg(ctx, t, lush=True, rain=False)
        shiv_light(ctx, 740, 0.74, t, a=0.42)
        mahadev(ctx, 750, FEET, 0.72, t, pose="bless", flip=True, a=0.45)
        farmer(ctx, 300, FEET, 0.72, t, pose="namaste", sad=False, flip=False)


class Darshan:
    def beats(self, d):
        return {"bless": d * 0.5}

    def events(self, d):
        return [(0.15, "ghanti", 0.65)]

    def draw(self, ctx, t, d):
        field_bg(ctx, t, lush=True, rain=False)
        shiv_light(ctx, 740, 0.78, t, a=0.65)
        mahadev(ctx, 740, FEET, 0.74, t, pose="bless", flip=True, a=1.0)
        farmer(ctx, 300, FEET, 0.74, t, pose="namaste", sad=False, flip=False)


SCENE_CLASSES = {"hook": Hook, "dry": Dry, "mandir": Mandir, "green": Green, "darshan": Darshan}

UPLOAD = {
    "titles": [
        "Gareeb Kisan Ne Aakhri Fasal Shiv Charno Mein Rakhi... Phir Mahadev Ka Chamatkar! #shorts",
        "Mahadev Ne Ek Raat Mein Sookha Khet Hara Kar Diya! #shorts",
        "Kisan Ki Shraddha Aur Mahadev Ka Trishul #shorts #harharmahadev",
    ],
    "thumb_text": "MAHADEV KA CHAMATKAR",
    "queries": [
        "mahadev kisan story hindi",
        "har har mahadev emotional story",
        "divya rahasya mahadev chamatkar",
    ],
    "description": (
        "Kalpanik prerak katha: Jab saal bhar ki fasal sookh gayi, tab ek gareeb kisan ne apni aakhri bachi "
        "fasal bhi Mahadev ke charno mein samarpit kar di — aur agle din uska poora khet hara bhara ho gaya.\n\n"
        "#Shorts #HarHarMahadev #DivyaRahasya #ShivBhakti #PrerakKatha"
    ),
    "tags": [
        "har har mahadev", "mahadev story", "kisan bhakti story", "divya rahasya",
        "shiv ji chamatkar", "hindi devotional shorts",
    ],
    "hashtags": ["#Shorts", "#HarHarMahadev", "#DivyaRahasya"],
    "pinned_comment": (
        "Aapko bhi Mahadev par poora bharosa hai? 🙏 Comment mein HAR HAR MAHADEV likho, hum sab milke "
        "sabki khushhali ke liye prarthana karenge!"
    ),
}


def thumbnail(ctx):
    rgba(ctx, hexc("#131C34"), 1.0)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    field_bg(ctx, 0.5, lush=True, rain=True)
    g = cairo.LinearGradient(0, GROUND, 0, H)
    g.add_color_stop_rgba(0.0, *GREEN_C, 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#0E1D15"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, GROUND - 30, W, H - GROUND + 30)
    ctx.fill()
    shiv_light(ctx, 740, 0.78, 0.5, a=0.7)
    mahadev(ctx, 750, FEET, 0.76, 0.5, pose="bless", flip=True)
    farmer(ctx, 300, FEET, 0.76, 0.5, pose="namaste", sad=False, flip=False)
    text(ctx, "MAHADEV AAYE!", 540, 210, 102, GOLD_HI, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "SOOKHA KHET HARA HUA", 540, 325, 62, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "DIVYA RAHASYA", 540, 1800, 40, GOLD_HI, a=0.85)
