"""Toote Joote: Mahadev par bharosa aur apni mehnat se jeet (~22s, 5 scenes).

Kalpanik prerak katha (Karm Aur Kripa): a boy offers jal to Mahadev and walks into a job interview
wearing torn shoes. Rich candidates laugh at him outside. He applies Mahadev's bhasma on his forehead,
earns the job through his own answers, and bows at Mahadev's feet in gratitude.
Mahadev is present in every scene (shivling + aura, trishul/photo, bhasma light, wall photo, darshan).
"""

import math
import cairo

from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import ell, gem, hand, ink, limb, smooth, eye
from kathas.daadi_morpankh import boy, desk, relatives, GOLDEN, FEET
from kathas.ravan import mahadev, shivling
from kathas.bees_baar_reject import shiv_temple, mahadev_photo, interview_room, shiv_light

TOPIC = "TOOTE JOOTE MAHADEV BHAROSA NAUKRI"
OUTPUTS = {"edge": "toote_joote_short.mp4", "files": "toote_joote_short.mp4"}
MUSIC_STYLE = "pulse"
MUSIC_BPM = 92
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SHIV_BLUE = hexc("#9FD0FF")
WHITE = (1.0, 1.0, 1.0)
TEAR_C = hexc("#9EE6FF")

SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - no scripture or real-event claim; labelled in the description.",
    "Mahadev iconography (jata, crescent moon, trishul, shivling, bhasma tilak) follows common Shaiva tradition.",
]

SPEC = [
    {
        "key": "hook",
        "text": "TOOTE JOOTE",
        "visual": "Morning temple: boy offers jal on shivling while wearing torn shoes; Mahadev's golden-blue aura behind",
        "vo": [
            ("punch", [("महादेव को जल चढ़ाकर", "MAHADEV KO JAL CHADHAKAR"),
                       ("वो लड़का टूटे जूते पहनकर", "WO LADKA TOOTE JOOTE PEHANKAR"),
                       ("नौकरी मांगने पहुंचा।", "NAUKRI MAANGNE PAHUCHA.")], 0.04),
        ],
    },
    {
        "key": "mock",
        "text": "LOG HANSE",
        "visual": "Outside interview room: rich candidates laugh at his worn shoes; Mahadev photo & divine glow stand by him",
        "vo": [
            ("build", [("बाहर खड़े अमीर लड़के", "BAHAR KHADE AMEER LADKE"),
                       ("उसके फटे जूते", "USKE FATE JOOTE"),
                       ("देखकर हंसने लगे।", "DEKHKAR HASNE LAGE.")], 0.04),
        ],
    },
    {
        "key": "bhasma",
        "text": "BHASMA KA TILAK",
        "visual": "Boy applies Mahadev's sacred bhasma tilak on his forehead; translucent Mahadev stands behind him",
        "vo": [
            ("awe", [("उसने जेब में रखी", "USNE JEB MEIN RAKHI"),
                     ("महादेव की भस्म", "MAHADEV KI BHASMA"),
                     ("माथे पर लगाई", "MATHE PAR LAGAI"),
                     ("और अंदर चला गया।", "AUR ANDAR CHALA GAYA.")], 0.04),
        ],
    },
    {
        "key": "win",
        "text": "MEHNAT KI JEET",
        "visual": "Inside interview room with Mahadev photo on wall: interviewer smiles warmly at the boy's answers",
        "vo": [
            ("low", [("अंदर साहब ने", "ANDAR SAHAB NE"),
                     ("उसके जवाब सुने तो", "USKE JAWAB SUNE TO"),
                     ("उसकी मेहनत पर खुश हो गए।", "USKI MEHNAT PAR KHUSH HO GAYE.")], 0.04),
        ],
    },
    {
        "key": "payoff",
        "text": "MAHADEV DARSHAN",
        "visual": "Back at temple: boy bows in namaste before shivling as Mahadev blesses him with golden-blue light; cross-fades to hook",
        "vo": [
            ("awe", [("नौकरी मिलते ही", "NAUKRI MILTE HI"),
                     ("वो सीधा मंदिर आया और", "WO SEEDHA MANDIR AAYA AUR"),
                     ("महादेव के चरणों में झुक गया।", "MAHADEV KE CHARNON MEIN JHUK GAYA.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "MAHADEV": SHIV_BLUE, "JAL": hexc("#82C4FF"), "TOOTE": hexc("#FF8A80"),
    "JOOTE": hexc("#FFD54F"), "NAUKRI": GOLD_HI, "AMEER": hexc("#CE93D8"),
    "FATE": hexc("#FF8A80"), "HASNE": hexc("#FF5555"), "BHASMA": WHITE,
    "MATHE": GOLD_HI, "MEHNAT": GOLD_HI, "KHUSH": hexc("#69F0AE"),
    "MANDIR": GOLD_HI, "CHARNON": GOLD_HI,
})


def torn_shoes_accent(ctx, x, y, s=0.72):
    """Subtle scuff & stitch mark on the boy's shoes so the visual matches 'toote joote'."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for fx in (-36, 36):
        line(ctx, [(fx - 18, -14), (fx + 14, -18)], hexc("#8D6E63"), 4)
        line(ctx, [(fx - 6, -20), (fx + 4, -10)], hexc("#3E2723"), 3)
    ctx.restore()


def interviewer(ctx, x, y, s, t, smile=1.0, flip=True, a=1.0):
    """Senior interviewer in crisp formal coat & glasses."""
    def draw():
        dv.place(ctx, x, y, s, t, flip)
        # Formal trousers & coat
        smooth(ctx, [(-95, -330), (95, -330), (105, -45), (20, -45), (0, -140), (-20, -45), (-105, -45)])
        ink(ctx, hexc("#263238"))
        smooth(ctx, [(-112, -500), (112, -500), (105, -325), (-105, -325)])
        ink(ctx, hexc("#37474F"))
        # White shirt & tie
        smooth(ctx, [(-28, -500), (28, -500), (0, -390)])
        rgba(ctx, WHITE, 0.95)
        ctx.fill()
        line(ctx, [(0, -490), (0, -370)], hexc("#C62828"), 10)

        # Head
        skin = hexc("#D6A074")
        rrect(ctx, -28, -565, 56, 54, 12)
        ink(ctx, skin)
        ell(ctx, 0, -632, 80, 86)
        ink(ctx, skin)
        # Silver-streaked hair
        smooth(ctx, [(-78, -650), (-60, -720), (0, -730), (60, -720), (78, -650), (40, -685), (-40, -685)])
        rgba(ctx, hexc("#455A64"), 0.96)
        ctx.fill()

        # Eyes + glasses
        for side in (-1, 1):
            eye(ctx, side * 28, -636, 17, 19, t, look=(-0.3, 0.0), iris=hexc("#2B1B12"), seed=4)
            ctx.arc(side * 28, -636, 24, 0, math.tau)
            ctx.set_line_width(3)
            rgba(ctx, GOLD, 0.85)
            ctx.stroke()

        # Warm smile
        ctx.move_to(-18, -578)
        ctx.curve_to(-6, -568 - 4 * smile, 6, -568 - 4 * smile, 18, -578)
        ctx.set_line_width(4)
        rgba(ctx, hexc("#6D3B2A"))
        ctx.stroke()

        # Arms resting on desk/file
        limb(ctx, [(-105, -485), (-150, -410), (-115, -340)], hexc("#37474F"), 32)
        hand(ctx, -115, -335, skin, 18)
        limb(ctx, [(105, -485), (145, -410), (110, -340)], hexc("#37474F"), 32)
        hand(ctx, 110, -335, skin, 18)

        ctx.restore()
    dv.group(ctx, a, draw)


# ============================================================ scenes

class Hook(Cued):
    def beats(self, d):
        return {"jal": self.cue("CHADHAKAR", d * 0.35)}

    def events(self, d):
        return [(0.1, "ghanti", 0.55)]

    def draw(self, ctx, t, d):
        shiv_temple(ctx, t, night=False, rain=0.0, light=0.75)
        shiv_light(ctx, 760, 0.72, t, 0.45)
        shivling(ctx, 640, GROUND - 10, 0.72, t)
        boy(ctx, 340, GROUND - 10, 0.72, t, pose="pray", mood="hope", flip=False)
        torn_shoes_accent(ctx, 340, GROUND - 10, 0.72)


class Mock(Cued):
    def beats(self, d):
        return {"laugh": self.cue("HASNE", d * 0.65)}

    def events(self, d):
        return [(0.08, "soft_thud", 0.45)]

    def draw(self, ctx, t, d):
        interview_room(ctx, t)
        mahadev_photo(ctx, 540, 520, t, s=0.95, lit=0.85)
        shiv_light(ctx, 290, 0.65, t, 0.28)
        # Boy on the left holding folder, sad but resolute
        boy(ctx, 290, GROUND - 10, 0.70, t, pose="stand", mood="sad", flip=False)
        torn_shoes_accent(ctx, 290, GROUND - 10, 0.70)
        # Mocking candidates on the right
        relatives(ctx, 790, GROUND - 10, 0.68, t)


class Bhasma(Cued):
    def beats(self, d):
        return {"tilak": self.cue("LAGAI", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["tilak"], "shimmer", 0.7)]

    def draw(self, ctx, t, d):
        interview_room(ctx, t)
        mahadev_photo(ctx, 260, 540, t, s=0.85, lit=0.85)
        # Translucent Mahadev right behind the boy giving strength
        glow(ctx, 650, GROUND - 280, 320, SHIV_BLUE, 0.42 + 0.1 * math.sin(t * 3))
        shiv_light(ctx, 680, 0.76, t, 0.55)

        u = clamp((t - 0.3) / 1.2)
        boy(ctx, 430, GROUND - 10, 0.74, t, pose="pray", mood="hope", flip=False)
        torn_shoes_accent(ctx, 430, GROUND - 10, 0.74)
        # Glowing white-gold bhasma tilak on his forehead
        if u > 0.15:
            by = GROUND - 485
            glow(ctx, 430, by, 38, WHITE, 0.65 * u)
            line(ctx, [(416, by - 5), (444, by - 5)], WHITE, 4, a=u)
            line(ctx, [(418, by + 3), (442, by + 3)], WHITE, 4, a=u)


class Win(Cued):
    def beats(self, d):
        return {"smile": self.cue("KHUSH", d * 0.65)}

    def events(self, d):
        return [(self.beats(d)["smile"], "shimmer", 0.55)]

    def draw(self, ctx, t, d):
        interview_room(ctx, t)
        mahadev_photo(ctx, 540, 500, t, s=0.95, lit=0.90)
        glow(ctx, 540, 500, 220, SHIV_BLUE, 0.25)

        boy(ctx, 275, GROUND - 10, 0.70, t, pose="stand", mood="smile", flip=False)
        torn_shoes_accent(ctx, 275, GROUND - 10, 0.70)
        interviewer(ctx, 790, GROUND - 10, 0.72, t, smile=1.0, flip=True)
        desk(ctx, 790, GROUND - 10, 0.72, lamp=True)


class Payoff(Cued):
    def beats(self, d):
        return {"bow": self.cue("JHUK", d * 0.50)}

    def events(self, d):
        return [(0.12, "ghanti", 0.65)]

    def draw(self, ctx, t, d):
        shiv_temple(ctx, t, night=False, rain=0.0, light=0.95)
        dv.petals(ctx, t, n=26, seed=11, a=0.75)

        glow(ctx, 760, GROUND - 290, 360, SHIV_BLUE, 0.55 + 0.12 * math.sin(t * 3))
        mahadev(ctx, 760, GROUND - 10, 0.75, t, pose="bless", flip=True)
        shivling(ctx, 520, GROUND - 10, 0.68, t)
        boy(ctx, 270, GROUND - 10, 0.72, t, pose="pray", mood="smile", flip=False)
        torn_shoes_accent(ctx, 270, GROUND - 10, 0.72)

        # Seamless cross-fade to Hook frame 0 in the last 0.45s
        x = clamp((t - (d - 0.45)) / 0.45)
        if x > 0:
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(x)


SCENE_CLASSES = {
    "hook": Hook,
    "mock": Mock,
    "bhasma": Bhasma,
    "win": Win,
    "payoff": Payoff,
}


# ============================================================ thumbnail + upload kit

def thumbnail(ctx):
    shiv_temple(ctx, 0.4, night=False, rain=0.0, light=0.9)
    glow(ctx, 740, GROUND - 290, 360, SHIV_BLUE, 0.55)
    mahadev(ctx, 740, GROUND - 10, 0.76, 0.4, pose="bless", flip=True)
    boy(ctx, 300, GROUND - 10, 0.76, 0.4, pose="pray", mood="hope", flip=False)
    torn_shoes_accent(ctx, 300, GROUND - 10, 0.76)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.9)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.rectangle(0, 0, W, 560)
    ctx.set_source(g)
    ctx.fill()

    text(ctx, "TOOTE JOOTE AUR", 540, 225, 108, SHIV_BLUE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=22)
    text(ctx, "MAHADEV KA SAATH", 540, 360, 114, GOLD_HI, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=24)
    text(ctx, "DIVYA RAHASYA", 540, 1820, 42, GOLD_HI, a=0.85)


UPLOAD = {
    "thumb_text": "TOOTE JOOTE AUR MAHADEV",
    "titles": [
        "Toote Joote Dekh Sab Hanse... Par Mahadev Ne Saath Nahi Chhoda #shorts",
        "Mahadev Ki Bhasma Lagakar Gaya Interview Dene... Phir Jo Hua #shorts",
        "Karm Aur Kripa: Garibi Mein Bhi Mahadev Ka Bharosa #shorts",
        "Sabne Mazak Udaya Par Mahadev Ne Jeet Dila Di #shorts",
    ],
    "queries": [
        "mahadev motivational story shorts",
        "karm aur kripa kahani",
        "garib ladka interview mahadev",
    ],
    "description": (
        "Kalpanik prerak katha (Karm Aur Kripa): Jab duniya aapke kapde aur joote dekh kar hanse, "
        "tab apni mehnat aur Mahadev par bharosa hi sabse badi taakat banta hai.\n\n"
        "Agar aapko bhi Mahadev par poora bharosa hai, to comment mein HAR HAR MAHADEV zaroor likhein!\n\n"
        "#Shorts #HarHarMahadev #KarmAurKripa #DivyaRahasya #Motivation"
    ),
    "tags": [
        "mahadev", "har har mahadev", "karm aur kripa", "motivational story hindi",
        "shiv ji story", "bholenath", "interview motivation", "divya rahasya", "sanatan katha",
    ],
    "hashtags": ["#Shorts", "#HarHarMahadev", "#DivyaRahasya"],
}
