"""Yudhishthir Ka Rath: 4 ungal upar kyun chalta tha aur zameen par kyun gira (~22.6s, 5 scenes).

Mahabharata (Drona Parva): Yudhishthir's chariot floated four fingers above the earth due to his unwavering
truthfulness (satya). During the Kurukshetra war, Shri Krishna advised him to speak the half-truth
("Ashwatthama hatah... naro va kunjaro va") to disarm Guru Drona. The moment Yudhishthir uttered the
half-truth, his chariot wheels dropped onto the earth.
"""

import math
import cairo

from core.katha import *  # noqa: F401,F403
import core.devta as dv
from kathas.arjun_rath import rath_chariot
from kathas.yuyutsu import yudhishthir
from kathas.daadi_morpankh import kanha_light, FEET

TOPIC = "YUDHISHTHIR KA RATH HAWA SE ZAMEEN PAR KYUN GIRA"
OUTPUTS = {"edge": "yudhishthir_rath_short.mp4", "files": "yudhishthir_rath_short.mp4"}
MUSIC_STYLE = "pulse"
MUSIC_BPM = 96
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SKY_TOP = hexc("#2B1426")
SKY_MID = hexc("#8C3A32")
SKY_BOT = hexc("#EAA256")
DUST_C = hexc("#D8A866")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "Mahabharata (Drona Parva, Section 190-191): Yudhishthir's chariot hovered four fingers above the ground; "
    "after saying 'Ashwatthama is dead (man or elephant)' on Krishna's counsel, it touched the earth.",
    "K. M. Ganguli English Translation of the Mahabharata (Drona Parva) / Gita Press Gorakhpur Mahabharata: "
    "account of Yudhishthir's truthful chariot descending to the earth at Kurukshetra.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Kurukshetra dusk: Yudhishthir's golden chariot hovers above the battlefield while Shri Krishna watches",
        "vo": [
            ("punch", [("भगवान की रील छोड़कर भागने वालो", "BHAGWAN KI REEL CHHODKAR BHAAGNE WALO"),
                       ("क्या तुम्हें अपने ही धर्म का", "KYA TUMHEIN APNE HI DHARM KA"),
                       ("ये सच पता है।", "YE SACH PATA HAI.")], 0.04),
        ],
    },
    {
        "key": "hover",
        "text": "",
        "visual": "Chariot wheels floating four fingers above earth with golden dharma glow; Shri Krishna smiling calmly",
        "vo": [
            ("build", [("युधिष्ठिर का रथ धरती से", "YUDHISHTHIR KA RATH DHARTI SE"),
                       ("चार उंगल ऊपर", "CHAAR UNGAL UPAR"),
                       ("हवा में चलता था।", "HAWA MEIN CHALTA THA.")], 0.04),
        ],
    },
    {
        "key": "halftruth",
        "text": "",
        "visual": "Shri Krishna counsels Yudhishthir on Kurukshetra to speak the half-truth",
        "vo": [
            ("tell", [("तुम तो बात बात पर बहाने बनाते हो", "TUM TO BAAT BAAT PAR BAHANE BANATE HO"),
                      ("पर कृष्ण ने उनसे", "PAR KRISHNA NE UNSE"),
                      ("आधा सच बुलवाया।", "AADHA SACH BULWAYA.")], 0.04),
        ],
    },
    {
        "key": "drop",
        "text": "",
        "visual": "Chariot drops onto the dusty ground with shockwave; Shri Krishna stands serene",
        "vo": [
            ("awe", [("आधा सच बोलते ही", "AADHA SACH BOLTE HI"),
                     ("उनका रथ तुरंत", "UNKA RATH TURANT"),
                     ("धरती पर आ गिरा।", "DHARTI PAR AA GIRA.")], 0.04),
        ],
    },
    {
        "key": "debate",
        "text": "",
        "visual": "Shri Krishna smiling in Abhaya mudra beside Yudhishthir on Kurukshetra",
        "vo": [
            ("punch", [("अब बिना गूगल किए बताओ", "AB BINA GOOGLE KIYE BATAO"),
                       ("वहां कृष्ण सही थे", "WAHAN KRISHNA SAHI THE"),
                       ("या युधिष्ठिर।", "YA YUDHISHTHIR.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "REEL": hexc("#FF6B6B"), "DHARM": GOLD_HI, "SACH": GOLD_HI,
    "YUDHISHTHIR": hexc("#82C4FF"), "RATH": GOLD_HI, "CHAAR": GOLD_HI,
    "HAWA": hexc("#82C4FF"), "BAHANE": hexc("#FF8A80"), "KRISHNA": GOLD_HI,
    "AADHA": hexc("#FF8A80"), "DHARTI": hexc("#FF9E64"), "GIRA.": hexc("#FF5555"),
    "GOOGLE": hexc("#82C4FF"), "SAHI": hexc("#69F0AE"),
})


def kurukshetra_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    g.add_color_stop_rgba(0.0, *SKY_TOP, 1.0)
    g.add_color_stop_rgba(0.55, *SKY_MID, 1.0)
    g.add_color_stop_rgba(1.0, *SKY_BOT, 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, GROUND)
    ctx.fill()

    # Setting sun disc
    rgba(ctx, GOLD_HI, 0.25)
    ctx.arc(540, 640, 180, 0, math.tau)
    ctx.fill()
    rgba(ctx, hexc("#FFD54F"), 0.85)
    ctx.arc(540, 640, 95, 0, math.tau)
    ctx.fill()

    # Battlefield earth
    rgba(ctx, hexc("#3B2418"), 1.0)
    ctx.rectangle(0, GROUND - 20, W, H - GROUND + 20)
    ctx.fill()


class Hook:
    def beats(self, d):
        return {"float": d * 0.4}

    def events(self, d):
        return [(0.05, "boom", 0.55)]

    def draw(self, ctx, t, d):
        kurukshetra_bg(ctx, t)
        bob = -42 + 8 * math.sin(t * 2.5)
        rath_chariot(ctx, 430, FEET + bob, 0.72, t, burn=0.0)
        dv.krishna(ctx, 800, FEET, 0.74, t, pose="bless", smile=1.0, flip=True)


class Hover:
    def beats(self, d):
        return {"glow": d * 0.5}

    def events(self, d):
        return [(0.1, "shimmer", 0.5)]

    def draw(self, ctx, t, d):
        kurukshetra_bg(ctx, t)
        bob = -52 + 6 * math.sin(t * 3.0)
        # Golden levitation glow under wheels
        rgba(ctx, GOLD_HI, 0.32)
        ctx.arc(430, FEET - 10, 140, math.pi, 0)
        ctx.fill()
        rath_chariot(ctx, 430, FEET + bob, 0.78, t, burn=0.0)
        kanha_light(ctx, 810, 0.74, t, a=0.35, pose="bless")
        dv.krishna(ctx, 810, FEET, 0.72, t, pose="flute", smile=1.0, flip=True)


class HalfTruth:
    def beats(self, d):
        return {"speak": d * 0.45}

    def events(self, d):
        return [(0.1, "soft_thud", 0.45)]

    def draw(self, ctx, t, d):
        kurukshetra_bg(ctx, t)
        yudhishthir(ctx, 300, FEET, 0.74, t, pose="stand", speak=0.6, flip=False)
        dv.krishna(ctx, 770, FEET, 0.74, t, pose="bless", smile=1.0, flip=True)


class Drop:
    def beats(self, d):
        return {"hit": d * 0.35}

    def events(self, d):
        return [(0.35, "boom", 0.7)]

    def draw(self, ctx, t, d):
        kurukshetra_bg(ctx, t)
        u = min(1.0, t / max(d * 0.4, 0.1))
        bob = -48 * (1.0 - u)
        rath_chariot(ctx, 420, FEET + bob, 0.75, t, burn=0.0)
        if u > 0.7:
            rgba(ctx, DUST_C, 0.45 * (1.0 - (u - 0.7) / 0.3))
            ctx.arc(420, FEET, 110, math.pi, 0)
            ctx.fill()
        dv.krishna(ctx, 800, FEET, 0.74, t, pose="bless", smile=1.0, flip=True)


class Debate:
    def beats(self, d):
        return {"end": d * 0.6}

    def events(self, d):
        return [(0.1, "ghanti", 0.55)]

    def draw(self, ctx, t, d):
        kurukshetra_bg(ctx, t)
        yudhishthir(ctx, 290, FEET, 0.74, t, pose="stand", flip=False)
        dv.krishna(ctx, 780, FEET, 0.74, t, pose="bless", smile=1.0, flip=True)


SCENE_CLASSES = {"hook": Hook, "hover": Hover, "halftruth": HalfTruth, "drop": Drop, "debate": Debate}

UPLOAD = {
    "titles": [
        "Yudhishthir Ka Rath Hawa Se Zameen Par Kyun Gira? #shorts",
        "Mahabharat Ka Ye Sach Google Mat Karna: Krishna Ya Yudhishthir? #shorts",
        "Aadha Sach Bolte Hi Gir Gaya Rath... Shri Krishna Ki Leela! #shorts",
    ],
    "thumb_text": "KRISHNA YA YUDHISHTHIR?",
    "queries": [
        "yudhishthir chariot floating mahabharata",
        "ashwatthama hatah mahabharata krishna",
        "anjaana mahabharat divya rahasya",
    ],
    "description": (
        "Mahabharat (Drona Parva) ke anusaar Yudhishthir ka rath unke satya ke kaaran dharti se chaar ungal "
        "upar chalta tha. Kurukshetra mein Shri Krishna ke kehne par jab unhone aadha sach bola, to unka "
        "rath turant dharti par aa gira.\n\n"
        "#Shorts #Mahabharat #ShriKrishna #Yudhishthir #DivyaRahasya"
    ),
    "tags": [
        "yudhishthir ka rath", "mahabharat rahasya", "shri krishna leela", "ashwatthama hatah",
        "divya rahasya", "anjaana mahabharat", "hindu mythology shorts",
    ],
    "hashtags": ["#Shorts", "#Mahabharat", "#ShriKrishna", "#DivyaRahasya"],
    "pinned_comment": (
        "Bina Google kiye sach sach batana — Kurukshetra mein dharm bachane ke liye aadha sach bulwane wale "
        "Shri Krishna sahi the, ya Yudhishthir? 🙏 Apna jawab aur JAI SHRI KRISHNA comments mein likho!"
    ),
}


def thumbnail(ctx):
    rgba(ctx, hexc("#1A0D18"), 1.0)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    kurukshetra_bg(ctx, 0.5)
    g = cairo.LinearGradient(0, GROUND, 0, H)
    g.add_color_stop_rgba(0.0, *hexc("#3B2418"), 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#120A0E"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, GROUND - 20, W, H - GROUND + 20)
    ctx.fill()
    rath_chariot(ctx, 540, FEET - 45, 0.78, 0.5, burn=0.0)
    yudhishthir(ctx, 250, FEET, 0.74, 0.5, pose="stand", flip=False)
    dv.krishna(ctx, 830, FEET, 0.76, 0.5, pose="bless", smile=1.0, flip=True)
    text(ctx, "RATH KYUN GIRA?", 540, 210, 96, GOLD_HI, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "KRISHNA YA YUDHISHTHIR?", 540, 320, 62, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "DIVYA RAHASYA", 540, 1800, 40, GOLD_HI, a=0.85)
