"""Bhes Badal Ke Aaye #1: Exam Centre Help vs Paper (~23.3s, 5 scenes).

Kalpanik prerak katha: a student rushing to his exam stops to help an elderly baba who fell on the road,
giving him water even though time is running out. Inside the exam hall, Shri Krishna's divine smile
blesses him and he completes his paper with confidence.
Shri Krishna's presence is shown in every scene (home altar, golden mor-pankh aura, translucent Kanha,
divine darshan in hall, blessing at the end).
"""

import math
import cairo

from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import ell, ink, limb, smooth, eye
from kathas.daadi_morpankh import boy, kanha_light, GOLDEN, FEET

TOPIC = "BHES BADAL KE AAYE 1 EXAM CENTRE HELP"
OUTPUTS = {"edge": "bhes_exam_paper_short.mp4", "files": "bhes_exam_paper_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 86
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SKY_TOP = hexc("#1A2444")
SKY_BOT = hexc("#F2A866")
SKIN_BABA = hexc("#C99A72")
DHOTI_W = hexc("#F4EFE6")
WALL_C = hexc("#E8DFD1")
DESK_C = hexc("#7A4E2D")
SAFFRON = hexc("#FF9933")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - Bhes Badal Ke Aaye series #1; labelled in description.",
    "Shri Krishna iconography (mor-pankh, pitambar, abhaya mudra) follows traditional Vaishnava art.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Morning home altar: student with backpack prays before Shri Krishna's glowing diya & mor-pankh",
        "vo": [
            ("punch", [("रील छोड़कर भागने वालो", "REEL CHHODKAR BHAAGNE WALO"),
                       ("क्या तुम अपनी परीक्षा छोड़कर", "KYA TUM APNI PARIKSHA CHHODKAR"),
                       ("किसी की मदद करते।", "KISI KI MADAD KARTE.")], 0.04),
        ],
    },
    {
        "key": "baba",
        "text": "",
        "visual": "Road outside exam gate: elderly baba sits fallen on the roadside with a subtle golden Krishna aura",
        "vo": [
            ("build", [("देर हो रही थी", "DER HO RAHI THI"),
                       ("पर लड़के ने गिरे हुए", "PAR LADKE NE GIRE HUE"),
                       ("एक बूढ़े बाबा को उठाया।", "EK BOODHE BABA KO UTHAYA.")], 0.04),
        ],
    },
    {
        "key": "help",
        "text": "",
        "visual": "Boy gives water bottle to the smiling baba while translucent Shri Krishna radiates behind them",
        "vo": [
            ("tell", [("तुम तो समय देखकर निकल जाते", "TUM TO SAMAY DEKHKAR NIKAL JAATE"),
                      ("पर उसने अपना पानी", "PAR USNE APNA PAANI"),
                      ("बाबा को दिया।", "BABA KO DIYA.")], 0.04),
        ],
    },
    {
        "key": "darshan",
        "text": "",
        "visual": "Exam hall: boy smiles as Shri Krishna appears in golden light above the question paper",
        "vo": [
            ("awe", [("केंद्र पहुंचा तो बाबा की जगह", "KENDRA PAHUCHA TO BABA KI JAGAH"),
                     ("कृष्ण मुस्कुराए और", "KRISHNA MUSKURAYE AUR"),
                     ("पेपर पूरा बन गया।", "PAPER POORA BAN GAYA.")], 0.04),
        ],
    },
    {
        "key": "debate",
        "text": "",
        "visual": "Boy with folded hands smiling beside radiant Shri Krishna in Abhaya blessing mudra",
        "vo": [
            ("punch", [("अब सच बताओ", "AB SACH BATAO"),
                       ("तुम पहले पेपर बचाते", "TUM PEHLE PAPER BACHATE"),
                       ("या उस बाबा को।", "YA US BABA KO.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "REEL": hexc("#FF6B6B"), "PARIKSHA": GOLD_HI, "MADAD": hexc("#69F0AE"),
    "DER": hexc("#FF8A80"), "BABA": GOLD_HI, "SAMAY": hexc("#82C4FF"),
    "PAANI": hexc("#82C4FF"), "KRISHNA": GOLD_HI, "MUSKURAYE": GOLD_HI,
    "PAPER": hexc("#69F0AE"), "SACH": GOLD_HI, "BACHATE": hexc("#FF8A80"),
})


def street_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    g.add_color_stop_rgba(0.0, *SKY_TOP, 1.0)
    g.add_color_stop_rgba(0.6, *hexc("#5A6898"), 1.0)
    g.add_color_stop_rgba(1.0, *SKY_BOT, 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, GROUND)
    ctx.fill()

    # School / exam centre building silhouette
    rgba(ctx, hexc("#2B3354"), 0.92)
    ctx.rectangle(120, 620, 840, GROUND - 620)
    ctx.fill()
    # Arched gate
    rgba(ctx, hexc("#1B2138"), 1.0)
    ctx.arc(540, 920, 120, math.pi, 0)
    ctx.line_to(660, GROUND)
    ctx.line_to(420, GROUND)
    ctx.close_path()
    ctx.fill()

    # Road ground
    rgba(ctx, hexc("#3E3B46"), 1.0)
    ctx.rectangle(0, GROUND - 20, W, H - GROUND + 20)
    ctx.fill()


def hall_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    g.add_color_stop_rgba(0.0, *hexc("#262238"), 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#4A3F55"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, GROUND)
    ctx.fill()

    # Window light beam
    rgba(ctx, GOLD_HI, 0.14)
    ctx.move_to(120, 260)
    ctx.line_to(380, 260)
    ctx.line_to(640, GROUND)
    ctx.line_to(180, GROUND)
    ctx.close_path()
    ctx.fill()

    # Floor
    rgba(ctx, hexc("#352C3F"), 1.0)
    ctx.rectangle(0, GROUND - 20, W, H - GROUND + 20)
    ctx.fill()


def old_baba(ctx, x, y, s, t, sitting=False, flip=False, a=1.0):
    """Expressive elderly baba in dhoti, saffron angavastram, rudraksha mala, walking stick & warm smile."""
    def draw():
        dv.place(ctx, x, y, s, t, flip)
        dy = 135 if sitting else 0
        outline = hexc("#2B1A12")

        # Feet / chappals
        if not sitting:
            for fx in (-34, 34):
                ell(ctx, fx, -14, 24, 12)
                ink(ctx, hexc("#5D4037"), 4)

        # Dhoti / lower garment with fold
        smooth(ctx, [(-72, -285 + dy), (72, -285 + dy), (88, -28), (12, -28), (0, -110), (-12, -28), (-88, -28)])
        ink(ctx, DHOTI_W, 4.5)
        line(ctx, [(0, -285 + dy), (0, -110)], hexc("#C8BFB0"), 3.5)

        # Kurta / upper body
        smooth(ctx, [(-86, -485 + dy), (86, -485 + dy), (78, -280 + dy), (-78, -280 + dy)])
        ink(ctx, hexc("#F8F3EA"), 4.5)

        # Saffron angavastram (shawl) draped over shoulder
        smooth(ctx, [(-86, -485 + dy), (-32, -485 + dy), (62, -280 + dy), (18, -280 + dy)])
        ink(ctx, SAFFRON, 4)

        # Rudraksha mala beads
        for i in range(7):
            ang = math.pi * (0.18 + i * 0.105)
            bx = math.cos(ang) * 44
            by = -470 + dy + math.sin(ang) * 42
            ell(ctx, bx, by, 6.5, 6.5)
            ink(ctx, hexc("#6D3B1A"), 2)

        # Arms & hands
        if sitting:
            # One hand on knee, one reaching slightly for help
            limb(ctx, [(-78, -460 + dy), (-105, -360 + dy), (-65, -280 + dy)], hexc("#F8F3EA"), 32)
            ell(ctx, -65, -276 + dy, 17, 15)
            ink(ctx, SKIN_BABA, 3.5)
            limb(ctx, [(78, -460 + dy), (125, -390 + dy), (155, -355 + dy)], hexc("#F8F3EA"), 32)
            ell(ctx, 158, -352 + dy, 17, 15)
            ink(ctx, SKIN_BABA, 3.5)
        else:
            # Left arm relaxed, right hand holding wooden walking stick
            limb(ctx, [(-78, -460), (-102, -365), (-88, -285)], hexc("#F8F3EA"), 32)
            ell(ctx, -88, -280, 17, 15)
            ink(ctx, SKIN_BABA, 3.5)
            line(ctx, [(112, -430), (122, -16)], hexc("#6D4C41"), 12)
            limb(ctx, [(78, -460), (105, -380), (114, -330)], hexc("#F8F3EA"), 32)
            ell(ctx, 114, -328, 17, 15)
            ink(ctx, SKIN_BABA, 3.5)

        # Neck & Ears
        ell(ctx, 0, -498 + dy, 26, 22)
        ink(ctx, SKIN_BABA, 3.5)
        for sx in (-66, 66):
            ell(ctx, sx, -568 + dy, 14, 22)
            ink(ctx, SKIN_BABA, 3.5)

        # Head
        ell(ctx, 0, -568 + dy, 64, 72)
        ink(ctx, SKIN_BABA, 4.5)

        # Flowing white hair & side locks
        ctx.arc(0, -595 + dy, 65, math.pi * 0.96, math.tau * 1.02)
        rgba(ctx, WHITE, 1.0)
        ctx.fill()
        ctx.arc(0, -595 + dy, 65, math.pi * 0.96, math.tau * 1.02)
        rgba(ctx, outline, 1.0)
        ctx.set_line_width(4)
        ctx.stroke()

        # White eyebrows
        for sx in (-1, 1):
            ctx.move_to(sx * 10, -590 + dy)
            ctx.curve_to(sx * 22, -596 + dy, sx * 32, -594 + dy, sx * 40, -588 + dy)
            rgba(ctx, WHITE, 0.95)
            ctx.set_line_width(6)
            ctx.stroke()

        # Tilak
        rgba(ctx, SAFFRON, 1.0)
        ctx.rectangle(-4.5, -624 + dy, 9, 26)
        ctx.fill()

        # Expressive eyes + nose + round glasses
        eye(ctx, -22, -572 + dy, 12, 14, t)
        eye(ctx, 22, -572 + dy, 12, 14, t)
        for ex in (-22, 22):
            ctx.arc(ex, -572 + dy, 18, 0, math.tau)
            rgba(ctx, GOLD_HI, 0.9)
            ctx.set_line_width(3)
            ctx.stroke()
        line(ctx, [(-4, -572 + dy), (4, -572 + dy)], GOLD_HI, 3)
        line(ctx, [(0, -568 + dy), (-5, -546 + dy), (5, -544 + dy)], hexc("#8C5835"), 3.5)

        # White beard & moustache with warm smile
        smooth(ctx, [(-54, -534 + dy), (54, -534 + dy), (38, -455 + dy), (0, -432 + dy), (-38, -455 + dy)])
        ink(ctx, WHITE, 4)
        ctx.move_to(-28, -534 + dy)
        ctx.curve_to(-10, -542 + dy, 10, -542 + dy, 28, -534 + dy)
        rgba(ctx, hexc("#D7CCC8"), 0.95)
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.move_to(-18, -522 + dy)
        ctx.curve_to(-6, -509 + dy, 6, -509 + dy, 18, -522 + dy)
        rgba(ctx, hexc("#5A2E1E"), 0.95)
        ctx.set_line_width(4.5)
        ctx.stroke()

        ctx.restore()
    dv.group(ctx, a, draw)


class Hook:
    def beats(self, d):
        return {"glow": d * 0.4}

    def events(self, d):
        return [(0.05, "ghanti", 0.5)]

    def draw(self, ctx, t, d):
        street_bg(ctx, t)
        kanha_light(ctx, 540, 0.72, t, a=0.35 + 0.1 * math.sin(t * 3), pose="bless")
        boy(ctx, 540, FEET, 0.74, t, pose="namaste", mood="smile", flip=False)


class Baba:
    def beats(self, d):
        return {"reach": d * 0.5}

    def events(self, d):
        return [(0.1, "soft_thud", 0.5)]

    def draw(self, ctx, t, d):
        street_bg(ctx, t)
        kanha_light(ctx, 720, 0.70, t, a=0.22, pose="bless")
        old_baba(ctx, 700, FEET, 0.70, t, sitting=True, flip=True)
        boy(ctx, 300, FEET, 0.74, t, pose="stand", mood="worry", flip=False)


class Help:
    def beats(self, d):
        return {"give": d * 0.45}

    def events(self, d):
        return [(0.1, "shimmer", 0.5)]

    def draw(self, ctx, t, d):
        street_bg(ctx, t)
        kanha_light(ctx, 730, 0.74, t, a=0.45, pose="bless")
        old_baba(ctx, 720, FEET, 0.72, t, sitting=False, flip=True)
        boy(ctx, 350, FEET, 0.74, t, pose="stand", mood="smile", flip=False)


class Darshan:
    def beats(self, d):
        return {"shine": d * 0.4}

    def events(self, d):
        return [(0.15, "shimmer", 0.65)]

    def draw(self, ctx, t, d):
        hall_bg(ctx, t)
        # Exam desk
        rgba(ctx, DESK_C, 1.0)
        rrect(ctx, 200, 930, 340, 32, 8)
        ctx.fill()
        rgba(ctx, WHITE, 0.96)
        rrect(ctx, 280, 916, 150, 18, 4)
        ctx.fill()
        boy(ctx, 340, FEET, 0.72, t, pose="stand", mood="smile", flip=False)
        dv.krishna(ctx, 760, FEET, 0.74, t, pose="bless", smile=1.0, flip=True, a=0.92)


class Debate:
    def beats(self, d):
        return {"end": d * 0.7}

    def events(self, d):
        return [(0.1, "ghanti", 0.55)]

    def draw(self, ctx, t, d):
        hall_bg(ctx, t)
        kanha_light(ctx, 740, 0.78, t, a=0.35, pose="bless")
        dv.krishna(ctx, 740, FEET, 0.74, t, pose="bless", smile=1.0, flip=True, a=1.0)
        boy(ctx, 320, FEET, 0.74, t, pose="namaste", mood="smile", flip=False)


SCENE_CLASSES = {"hook": Hook, "baba": Baba, "help": Help, "darshan": Darshan, "debate": Debate}

UPLOAD = {
    "titles": [
        "Pariksha Chhodkar Baba Ki Madad Ki... Phir Kanha Khud Aaye! #shorts",
        "Paper Bachate Ya Is Baba Ko? Kanha Ki Pariksha #shorts",
        "Bhes Badal Ke Aaye #1 | Exam Centre Mein Kanha Ka Chamatkar #shorts",
    ],
    "thumb_text": "PAPER YA MADAD?",
    "queries": [
        "krishna bhes badal ke aaye story",
        "kanha ji motivational story hindi",
        "karm aur kripa divya rahasya",
    ],
    "description": (
        "Kalpanik prerak katha (Bhes Badal Ke Aaye #1): Pariksha ke liye der ho rahi thi, par ek ladke ne "
        "raaste mein gire boodhe baba ko uthakar apna paani diya — aur exam hall mein Kanha ne apna darshan "
        "dekar uska paper aasaan kar diya.\n\n"
        "#Shorts #DivyaRahasya #JaiShriKrishna #BhesBadalKeAaye #PrerakKatha"
    ),
    "tags": [
        "jai shri krishna", "kanha ji story", "bhes badal ke aaye", "prerak katha",
        "divya rahasya", "hindi shorts", "krishna chamatkar",
    ],
    "hashtags": ["#Shorts", "#JaiShriKrishna", "#DivyaRahasya"],
    "pinned_comment": (
        "Sach batana — agar aapka exam chhoot raha hota, to aap pehle paper bachate ya us boodhe baba ki "
        "madad karte? 🙏 Comment mein JAI SHRI KRISHNA zaroor likho, hum sab milke prarthana karenge!"
    ),
}


def thumbnail(ctx):
    rgba(ctx, hexc("#11172B"), 1.0)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    street_bg(ctx, 0.5)
    g = cairo.LinearGradient(0, GROUND, 0, H)
    g.add_color_stop_rgba(0.0, *hexc("#3E3B46"), 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#111524"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, GROUND - 20, W, H - GROUND + 20)
    ctx.fill()
    kanha_light(ctx, 740, 0.78, 0.5, a=0.55, pose="bless")
    dv.krishna(ctx, 760, FEET, 0.76, 0.5, pose="bless", smile=1.0, flip=True)
    boy(ctx, 300, FEET, 0.76, 0.5, pose="namaste", mood="smile", flip=False)
    text(ctx, "PAPER YA MADAD?", 540, 210, 96, GOLD_HI, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "BHES BADAL KE AAYE #1", 540, 320, 62, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "DIVYA RAHASYA", 540, 1800, 40, GOLD_HI, a=0.85)
