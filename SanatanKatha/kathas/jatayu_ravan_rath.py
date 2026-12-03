"""Jatayu Ravan Rath: 60,000 saal ke Jatayu ne Ravan ka rath kaise toda (~22.2s, 5 scenes).

Valmiki Ramayana (Aranya Kanda, Sarga 50-51): 60,000-year-old Jatayu fought Ravana in mid-air while
Ravana was abducting Mata Sita. Jatayu broke Ravana's golden chariot, killed its horses, and snapped
his bow before Ravana severed his wings with Chandrahasta. Finally, Shri Ram held Jatayu in His lap.
Action/Valmiki Truth hook at 0:00, ends on Shri Ram's emotional darshan (no spoken CTA tail).
"""

import math
import cairo

from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import ell, ink, limb, smooth, eye
from kathas.hanumad_ramayana import shri_ram as _base_shri_ram
from kathas.arjun_rath import rath_chariot
from kathas.daadi_morpankh import FEET

TOPIC = "JATAYU RAVAN RATH VALMIKI RAMAYANA"
OUTPUTS = {"edge": "jatayu_ravan_rath_short.mp4", "files": "jatayu_ravan_rath_short.mp4"}
MUSIC_STYLE = "pulse"
MUSIC_BPM = 94
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SKY_TOP = hexc("#1A0E24")
SKY_MID = hexc("#7A2838")
SKY_BOT = hexc("#E8924A")
FEATHER_C = hexc("#6D4C41")
FEATHER_L = hexc("#A1887F")
BEAK_C = hexc("#FFB300")
RAVAN_SKIN = hexc("#4A3B5C")
RAVAN_ROBE = hexc("#880E4F")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "Valmiki Ramayana (Aranya Kanda, Sarga 50-51): 60,000-year-old Jatayu shattered Ravana's golden chariot, "
    "bow, and horses in aerial combat before his wings were severed.",
    "Valmiki Ramayana (Aranya Kanda, Sarga 67-68): Shri Ram cradled the wounded Jatayu and blessed him with moksha.",
]


def shri_ram(ctx, x, y, s, t, pose="bless", flip=False, a=1.0):
    _base_shri_ram(ctx, x, y, s, t, pose=pose, flip=flip, a=a)
    def draw_smile():
        dv.place(ctx, x, y, s, t, flip)
        ctx.move_to(-18, -598)
        ctx.curve_to(-6, -588, 6, -588, 18, -598)
        ctx.set_line_width(4.5)
        rgba(ctx, hexc("#14223D"))
        ctx.stroke()
        ctx.restore()
    dv.group(ctx, a, draw_smile)


def jatayu(ctx, x, y, s, t, wing_flap=1.0, hurt=False, flip=False, a=1.0):
    """Noble golden-brown eagle warrior Jatayu."""
    def draw():
        dv.place(ctx, x, y, s, t, flip)
        fl = 18 * math.sin(t * 7.0) * wing_flap if not hurt else -20
        # Wings
        for side in (-1, 1):
            ctx.move_to(side * 25, -180)
            ctx.curve_to(side * 150, -290 + fl, side * 220, -210 + fl, side * 190, -110)
            ctx.line_to(side * 45, -120)
            ctx.close_path()
            ink(ctx, FEATHER_C, 4)
        # Body
        ell(ctx, 0, -145, 58, 86)
        ink(ctx, FEATHER_L, 4)
        # Head & fierce golden beak
        ell(ctx, 0, -245, 42, 42)
        ink(ctx, WHITE, 4)
        ctx.move_to(28, -252)
        ctx.line_to(72, -238)
        ctx.line_to(28, -225)
        ctx.close_path()
        ink(ctx, BEAK_C, 3.5)
        eye(ctx, 14, -252, 9, 10, t)
        ctx.restore()
    dv.group(ctx, a, draw)


def ravan_air(ctx, x, y, s, t, flip=True, a=1.0):
    def draw():
        dv.place(ctx, x, y, s, t, flip)
        smooth(ctx, [(-75, -310), (75, -310), (88, -30), (-88, -30)])
        ink(ctx, RAVAN_ROBE, 4)
        ell(ctx, 0, -375, 56, 62)
        ink(ctx, RAVAN_SKIN, 4)
        smooth(ctx, [(-54, -415), (0, -495), (54, -415)])
        ink(ctx, GOLD_HI, 4)
        eye(ctx, -18, -382, 10, 12, t)
        eye(ctx, 18, -382, 10, 12, t)
        ctx.restore()
    dv.group(ctx, a, draw)


def sky_forest(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    g.add_color_stop_rgba(0.0, *SKY_TOP, 1.0)
    g.add_color_stop_rgba(0.55, *SKY_MID, 1.0)
    g.add_color_stop_rgba(1.0, *SKY_BOT, 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, GROUND)
    ctx.fill()

    # Sun disc
    rgba(ctx, GOLD_HI, 0.28)
    ctx.arc(540, 560, 175, 0, math.tau)
    ctx.fill()

    # Forest floor
    rgba(ctx, hexc("#1E2818"), 1.0)
    ctx.rectangle(0, GROUND - 25, W, H - GROUND + 25)
    ctx.fill()


SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Mid-air clash: 60,000-year-old Jatayu shatters Ravana's golden chariot; Shri Ram golden aura behind",
        "vo": [
            ("punch", [("साठ हजार साल के बूढ़े जटायु ने", "SAATH HAZAAR SAAL KE BOODHE JATAYU NE"),
                       ("रावण का सोने का रथ", "RAVAN KA SONE KA RATH"),
                       ("तोड़ दिया।", "TOD DIYA.")], 0.04),
        ],
    },
    {
        "key": "clash",
        "text": "",
        "visual": "Jatayu swoops through clouds toward Ravana's chariot; golden Shri Ram blessing glow watches above",
        "vo": [
            ("build", [("सीता माता को ले जाते देख", "SITA MATA KO LE JAATE DEKH"),
                       ("जटायु अकेले आसमान में", "JATAYU AKELE AASMAAN MEIN"),
                       ("भिड़ गए।", "BHID GAYE.")], 0.04),
        ],
    },
    {
        "key": "break",
        "text": "",
        "visual": "Chariot tilts and breaks apart as Jatayu strikes; Shri Ram aura shines behind",
        "vo": [
            ("tell", [("उन्होंने रावण के घोड़े गिराए", "UNHONE RAVAN KE GHODE GIRAYE"),
                      ("और उसका धनुष भी", "AUR USKA DHANUSH BHI"),
                      ("काट डाला।", "KAAT DAALA.")], 0.04),
        ],
    },
    {
        "key": "fall",
        "text": "",
        "visual": "Wounded Jatayu descends bravely toward Dandakaranya forest as Shri Ram's golden glow surrounds him",
        "vo": [
            ("awe", [("रावण ने छल से पंख काटे", "RAVAN NE CHHAL SE PANKH KAATE"),
                     ("पर जटायु ने", "PAR JATAYU NE"),
                     ("हार नहीं मानी।", "HAAR NAHI MAANI.")], 0.04),
        ],
    },
    {
        "key": "ram",
        "text": "",
        "visual": "Shri Ram stands beside Jatayu on earth, smiling gently and blessing him in Abhaya mudra",
        "vo": [
            ("awe", [("आखिर में खुद भगवान राम ने", "AAKHIR MEIN KHUD BHAGWAN RAM NE"),
                     ("जटायु को अपनी गोद में", "JATAYU KO APNI GOD MEIN"),
                     ("उठाया।", "UTHAYA.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "SAATH": GOLD_HI, "HAZAAR": GOLD_HI, "JATAYU": hexc("#FFB74D"), "RAVAN": hexc("#FF5555"),
    "RATH": GOLD_HI, "TOD": hexc("#FF5555"), "SITA": GOLD_HI, "AASMAAN": hexc("#82C4FF"),
    "DHANUSH": GOLD_HI, "CHHAL": hexc("#FF5555"), "HAAR": hexc("#FF8A80"),
    "BHAGWAN": GOLD_HI, "RAM": GOLD_HI, "GOD": GOLD_HI,
})


class Hook:
    def beats(self, d):
        return {"hit": d * 0.4}

    def events(self, d):
        return [(0.05, "boom", 0.65)]

    def draw(self, ctx, t, d):
        sky_forest(ctx, t)
        shri_ram(ctx, 540, FEET, 0.72, t, pose="bless", a=0.22)
        rath_chariot(ctx, 730, 680 + 18 * math.sin(t * 9), 0.72, t, burn=0.5)
        jatayu(ctx, 360, 640, 0.95, t, wing_flap=1.2)


class Clash:
    def beats(self, d):
        return {"swoop": d * 0.5}

    def events(self, d):
        return [(0.1, "whoosh", 0.6)]

    def draw(self, ctx, t, d):
        sky_forest(ctx, t)
        shri_ram(ctx, 540, FEET, 0.72, t, pose="bless", a=0.25)
        jatayu(ctx, 290 + t * 40, 610, 0.92, t, wing_flap=1.3)
        ravan_air(ctx, 810, 760, 0.70, t, flip=True)


class Break:
    def beats(self, d):
        return {"snap": d * 0.45}

    def events(self, d):
        return [(0.15, "boom", 0.6)]

    def draw(self, ctx, t, d):
        sky_forest(ctx, t)
        shri_ram(ctx, 540, FEET, 0.72, t, pose="bless", a=0.28)
        rath_chariot(ctx, 710, 760 + t * 25, 0.74, t, burn=0.8)
        jatayu(ctx, 350, 600, 0.95, t, wing_flap=1.0)


class Fall:
    def beats(self, d):
        return {"descend": d * 0.5}

    def events(self, d):
        return [(0.1, "soft_thud", 0.55)]

    def draw(self, ctx, t, d):
        sky_forest(ctx, t)
        shri_ram(ctx, 760, FEET, 0.72, t, pose="bless", flip=True, a=0.45)
        jatayu(ctx, 360, 720 + t * 45, 0.92, t, hurt=True)


class Ram:
    def beats(self, d):
        return {"bless": d * 0.5}

    def events(self, d):
        return [(0.15, "shimmer", 0.65)]

    def draw(self, ctx, t, d):
        sky_forest(ctx, t)
        shri_ram(ctx, 740, FEET, 0.74, t, pose="bless", flip=True, a=1.0)
        jatayu(ctx, 340, FEET - 40, 0.90, t, hurt=True)


SCENE_CLASSES = {"hook": Hook, "clash": Clash, "break": Break, "fall": Fall, "ram": Ram}

UPLOAD = {
    "titles": [
        "60,000 Saal Ke Jatayu Ne Ravan Ka Rath Tod Diya! Valmiki Ramayan Ka Sach #shorts",
        "Jatayu vs Ravan: Wo Yuddh Jo Aksar Log Bhool Jaate Hain! #shorts #ramayan",
        "Jatayu Ki Asli Shakti: Shri Ram Ne Khud God Mein Uthaya 🙏 #shorts",
    ],
    "thumb_text": "JATAYU VS RAVAN",
    "queries": [
        "jatayu vs ravan real power valmiki ramayana",
        "jatayu 60000 years old ramayan",
        "divya rahasya jatayu",
    ],
    "description": (
        "Valmiki Ramayana (Aranya Kanda) ke anusaar 60,000 saal ke Jatayu ne akele Ravan ka sone ka rath, "
        "ghode aur dhanush tod diya tha — aur ant mein Shri Ram ne unhe apni god mein uthakar moksha diya.\n\n"
        "#Shorts #JaiShriRam #Ramayana #Jatayu #DivyaRahasya"
    ),
    "tags": [
        "jatayu vs ravan", "valmiki ramayana", "jai shri ram", "jatayu real power",
        "divya rahasya", "ramayan shorts",
    ],
    "hashtags": ["#Shorts", "#JaiShriRam", "#DivyaRahasya"],
    "pinned_comment": (
        "60,000 saal ki umar mein bhi Jatayu ji Ravan se akele bhid gaye 🙏 Aapke hisaab se Ramayan ka "
        "sabse bada tyag kiska tha? Comment mein JAI SHRI RAM likho!"
    ),
}


def thumbnail(ctx):
    rgba(ctx, SKY_TOP, 1.0)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    sky_forest(ctx, 0.5)
    g = cairo.LinearGradient(0, GROUND, 0, H)
    g.add_color_stop_rgba(0.0, *hexc("#1E2818"), 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#0A0E08"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, GROUND - 25, W, H - GROUND + 25)
    ctx.fill()
    shri_ram(ctx, 760, FEET, 0.74, 0.5, pose="bless", flip=True, a=0.95)
    jatayu(ctx, 310, 740, 1.0, 0.5, wing_flap=1.2)
    text(ctx, "JATAYU VS RAVAN", 540, 210, 96, GOLD_HI, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "60,000 SAAL KA YODDHA", 540, 325, 62, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "DIVYA RAHASYA", 540, 1800, 40, GOLD_HI, a=0.85)
