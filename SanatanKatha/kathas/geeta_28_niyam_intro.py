"""Geeta 28 Niyam Intro: 2027 se pehle khud ko badlein — 28 Din, 28 Geeta Niyam (~27s, 4 scenes).

Announcement Short for the December New Year Sanatan Reset series:
  1. hook   - Stressed man with phone at night; sudden golden light of Shri Krishna
  2. niyam  - Open Bhagavad Gita with glowing mor-pankh & bansuri
  3. habit  - Peaceful home altar with diya & calm man in namaste under Krishna's aura
  4. cta    - Radiant adult Shri Krishna Abhaya darshan ("Radhe Radhe" + Day 1 tomorrow)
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
from core.devta import ell, eye, gem, group, ink, limb, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET, kanha_light
from kathas.eklavya_krishna import sparkle_burst
from kathas.kanha_aakhri_bus import human_hand
from longform.mahabharat_3_shrap import _adult_head, _anat_arm, _anat_leg, _grad_poly, _poly_ink, adult_krishna

TOPIC = "2027 SE PEHLE KHUD KO BADLEIN 28 DIN 28 GEETA NIYAM"
OUTPUTS = {"edge": "geeta_28_niyam_intro_short.mp4", "files": "geeta_28_niyam_intro_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 72
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

GOLD_A = hexc("#FFD54F")
SAFF = hexc("#FF9933")
SKIN_M = hexc("#CE966C")
SHIRT_M = hexc("#355C8A")
SHIRT_D = hexc("#233E5E")
PANT_M = hexc("#242B3B")
PANT_D = hexc("#151924")
HAIR_M = hexc("#1B1412")

SOURCES = [
    "Bhagavad Gita (practical daily discipline, karma-yoga, and inner peace principles).",
    "Original series announcement for Divya Rahasya December 2026 28-Day Gita Reset.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Stressed adult man holding head/phone in dim room; golden divine aura of Shri Krishna shines behind him",
        "vo": [
            ("build", [("क्या आप चाहते हैं कि", "KYA AAP CHAHTE HAIN KI"),
                       ("दो हजार सत्ताईस आने से पहले", "2027 AANE SE PEHLE"),
                       ("आपके जीवन का तनाव खत्म हो", "AAPKE JEEVAN KA TANAV KHATAM HO"),
                       ("और मन में शांति आए।", "AUR MANN MEIN SHANTI AAYE.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Glowing open Bhagavad Gita with mor-pankh and bansuri resting in golden light under Krishna's aura",
        "vo": [
            ("tell", [("तो कल से इकतीस दिसंबर तक", "TO KAL SE 31 DECEMBER TAK"),
                      ("बस भगवान कृष्ण की गीता के", "BAS BHAGWAN KRISHNA KI GEETA KE"),
                      ("अट्ठाईस छोटे नियम फॉलो कीजिए।", "28 CHHOTE NIYAM FOLLOW KIJIYE.")], 0.04),
        ],
    },
    {
        "key": "habit",
        "text": "",
        "visual": "Calm man in folded hands beside glowing home diya & peaceful morning light with Shri Krishna's presence",
        "vo": [
            ("awe", [("यह कोई मुश्किल पूजा नहीं है", "YEH KOI MUSHKIL PUJA NAHI HAI"),
                     ("बस रोज की एक छोटी सी आदत होगी", "BAS ROZ KI EK CHHOTI SI AADAT HOGI"),
                     ("जो आपके घर और मन दोनों को बदल देगी।", "JO AAPKE GHAR AUR MANN DONO KO BADAL DEGI.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Radiant adult Shri Krishna gives smiling Abhaya darshan in golden light; seamless loop",
        "vo": [
            ("punch", [("अगर आप नए साल से पहले", "AGAR AAP NAYE SAAL SE PEHLE"),
                       ("खुद को बदलने के लिए तैयार हैं", "KHUD KO BADALNE KE LIYE TAIYAR HAIN"),
                       ("तो कमेंट में राधे राधे लिखिए।", "TO COMMENT MEIN RADHE RADHE LIKHIYE."),
                       ("कल सुबह मिलते हैं पहले नियम के साथ।", "KAL SUBAH MILTE HAIN PEHLE NIYAM KE SAATH.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "2027": GOLD_A, "TANAV": hexc("#FF8A80"), "SHANTI": hexc("#69F0AE"),
    "31": GOLD_A, "KRISHNA": hexc("#82C4FF"), "GEETA": GOLD_A, "28": GOLD_A,
    "NIYAM": GOLD_A, "AADAT": hexc("#69F0AE"), "GHAR": GOLD_A, "MANN": hexc("#82C4FF"),
    "RADHE": GOLD_A, "PEHLE": SAFF,
})


# =============================================================================
# Realistic 7-head modern man & scenes
# =============================================================================
def adult_man(ctx, x, y, s, t, pose="stressed", flip=False, a=1.0):
    """Realistic 7-head modern adult man with sculpted face, almond eyes, and anatomical limbs."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        for sx in (-32, 32):
            _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14, SKIN_M, PANT_M)
        _grad_poly(ctx, [(-86, -700), (-36, -724), (36, -724), (86, -700), (60, -435), (-60, -435)],
                   SHIRT_M, SHIRT_D, -50, -720, 60, -435, k=0.1)
        line(ctx, [(-22, -724), (0, -692), (22, -724)], hexc("#5B88BD"), 4)

        Ls, Rs = (-86, -688), (86, -688)
        if pose == "stressed":
            _anat_arm(ctx, *Ls, -124, -748, -54, -818, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 124, -748, 54, -818, SKIN_M, sleeve_col=SHIRT_M)
        elif pose == "namaste":
            _anat_arm(ctx, *Ls, -108, -580, -14, -645, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 108, -580, 14, -645, SKIN_M, sleeve_col=SHIRT_M)
        else:
            _anat_arm(ctx, *Ls, -114, -565, -98, -455, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 114, -565, 98, -455, SKIN_M, sleeve_col=SHIRT_M)

        _adult_head(ctx, t, SKIN_M, HAIR_M, mood="sad" if pose == "stressed" else "calm")
        ctx.restore()

    group(ctx, a, draw)


def room_night_bg(ctx, t, golden=0.4):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for at, c in ((0.0, "#0E1226"), (0.6, "#1E2240"), (1.0, "#2C2846")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, GROUND + 80)
    ctx.fill()
    ctx.rectangle(-80, GROUND - 35, W + 160, H - GROUND + 120)
    rgba(ctx, hexc("#261C18"))
    ctx.fill()
    if golden > 0:
        kanha_light(ctx, 540, 460, t, a=golden)


def gita_book_prop(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -30, 260, GOLD_A, 0.45 + 0.08 * math.sin(t * 3))
    # Open book pages
    _grad_poly(ctx, [(-170, -10), (-12, -32), (-12, -165), (-155, -135)], hexc("#FFF6DF"), hexc("#E6D4A8"), -170, -165, -12, -10, k=0.06)
    _grad_poly(ctx, [(12, -32), (170, -10), (155, -135), (12, -165)], hexc("#FFF6DF"), hexc("#E6D4A8"), 12, -165, 170, -10, k=0.06)
    line(ctx, [(0, -168), (0, -28)], hexc("#B5822E"), 6)
    # Bansuri across front
    line(ctx, [(-190, 45), (190, 25)], hexc("#D49A42"), 14)
    # Mor-pankh
    line(ctx, [(-60, -145), (40, -240)], hexc("#66BB6A"), 5)
    ell(ctx, 48, -248, 22, 34)
    ink(ctx, hexc("#1B8A5A"), 2)
    ell(ctx, 48, -250, 12, 20)
    ink(ctx, hexc("#145EA8"), 1.5)
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def beats(self, d):
        return {"shanti": self.cue("SHANTI", d * 0.72)}

    def events(self, d):
        b = getattr(self, "b", None) or self.beats(d)
        return [(0.15, "whoosh", 0.45), (b["shanti"], "shimmer", 0.6)]

    def draw(self, ctx, t, d):
        b = getattr(self, "b", None) or self.beats(d)
        u = clamp((t - b["shanti"]) / 0.45)
        room_night_bg(ctx, t, golden=lerp(0.25, 0.85, u))
        adult_krishna(ctx, 760, FEET + 90, 0.86, t, pose="bless", flip=True)
        adult_man(ctx, 320, FEET + 90, 0.86, t, pose="stressed" if t < b["shanti"] else "namaste")


class Niyam(Cued):
    def beats(self, d):
        return {"geeta": self.cue("GEETA", d * 0.55)}

    def events(self, d):
        return [(0.2, "ghanti", 0.55)]

    def draw(self, ctx, t, d):
        room_night_bg(ctx, t, golden=0.85)
        adult_krishna(ctx, 540, FEET + 40, 0.76, t, pose="bless")
        gita_book_prop(ctx, 540, 990, 1.35, t)
        sparkle_burst(ctx, 540, 860, t, n=10)


class Habit(Cued):
    def beats(self, d):
        return {"badal": self.cue("BADAL", d * 0.7)}

    def events(self, d):
        return [(0.15, "shimmer", 0.5)]

    def draw(self, ctx, t, d):
        g = cairo.LinearGradient(0, 0, 0, GROUND)
        for at, c in ((0.0, "#1A2B4C"), (0.55, "#426A94"), (1.0, "#F5B869")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, GROUND + 80)
        ctx.fill()
        ctx.rectangle(-80, GROUND - 35, W + 160, H - GROUND + 120)
        rgba(ctx, hexc("#3D2B1F"))
        ctx.fill()
        kanha_light(ctx, 750, 420, t, a=0.9)
        adult_krishna(ctx, 750, FEET + 90, 0.86, t, pose="flute", flip=True)
        adult_man(ctx, 330, FEET + 90, 0.86, t, pose="namaste")


class Cta(Cued):
    def beats(self, d):
        return {"radhe": self.cue("RADHE", d * 0.55)}

    def events(self, d):
        return [(0.15, "ghanti", 0.6)]

    def draw(self, ctx, t, d):
        room_night_bg(ctx, t, golden=0.95)
        adult_krishna(ctx, 540, FEET + 110, 0.94, t, pose="bless")
        sparkle_burst(ctx, 540, 520, t, n=14)
        if t > d - 0.45 and d > 0.6:
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENES = [Hook, Niyam, Habit, Cta]
SCENE_CLASSES = {"hook": Hook, "niyam": Niyam, "habit": Habit, "cta": Cta}

UPLOAD = {
    "titles": [
        "2027 Se Pehle Khud Ko Badlein | 28 Din, 28 Geeta Niyam #shorts",
        "Kya Aap 2027 Se Pehle Ye Sankalp Lene Ko Taiyar Hain? #shorts #radheradhe",
        "Aaj Se 31 December Tak Geeta Ke 28 Chhote Niyam! #shorts #geetagyan",
    ],
    "thumb_text": "28 DIN • 28 GEETA NIYAM",
    "queries": [
        "geeta gyan shorts hindi",
        "2027 new year krishna motivation",
        "divya rahasya radhe radhe",
    ],
    "description": (
        "2027 aane se pehle apne mann, aadat aur zindagi ko ek nayi disha dein. Aaj se 31 December tak roz "
        "subah Bhagwan Shri Krishna ki Geeta ka ek chhota aur asardar niyam.\n\n"
        "Kya aap is 28 din ke sankalp ke liye taiyar hain? Comment mein 'Radhe Radhe' zaroor likhein.\n\n"
        "#Shorts #GeetaGyan #KrishnaMotivation #SanatanDharma #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "geeta gyan", "krishna motivation", "28 din 28 geeta niyam", "2027 goals",
        "radhe radhe", "divya rahasya", "sanatan dharma shorts",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Kaun-kaun kal subah Day 1 ke pehle niyam ke liye taiyar hai? Apni haaziri lagane ke liye "
        "comment mein 'Radhe Radhe' likhein 🙏✨"
    ),
}


def thumbnail(ctx):
    room_night_bg(ctx, 0.5, golden=0.95)
    adult_krishna(ctx, 740, FEET + 110, 0.88, 0.5, pose="bless", flip=True)
    adult_man(ctx, 310, FEET + 110, 0.88, 0.5, pose="namaste")
    text(ctx, "28 DIN • 28 GEETA NIYAM", 540, 175, 76, GOLD_A, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "2027 SE PEHLE KHUD KO BADLEIN", 540, 275, 48, (1.0, 1.0, 1.0), font=CAPTION_FONT,
         stroke=(0, 0, 0), stroke_w=12)
    text(ctx, "DIVYA RAHASYA", 540, 1800, 40, GOLD_A, a=0.85)
