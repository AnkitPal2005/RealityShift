"""Kurukshetra Mystery: Gandhari's Vajra boon to Duryodhan & Shri Krishna's thigh sign (~27s, 6 scenes).

  1. hook     - Kurukshetra: Duryodhan glowing vajra-armored as Bheem's gada sparks off his chest
  2. gandhari - Palace corridor: blindfolded Gandhari awaits; Shri Krishna tricks Duryodhan into tying a waist-cloth
  3. vajra    - Golden eye-beam from Gandhari turns Duryodhan's upper body metallic vajra; thigh stays mortal
  4. yudh     - Kurukshetra: Bheem's gada bounces off; Shri Krishna stands beside and taps his own thigh
  5. patak    - Bheem swings gada onto Duryodhan's thigh; Duryodhan crashes down in dust & golden flash
  6. cta      - Radiant Shri Krishna Abhaya darshan with debate prompt, seamless loop into Scene 1
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back
import core.devta as dv
from core.devta import ell, gem, group, hill, sky, stars  # noqa: F401

from kathas.daadi_morpankh import kanha_light
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from longform.mahabharat_3_shrap import (
    _adult_head,
    _anat_arm,
    _anat_leg,
    _grad_poly,
    _poly_ink,
    adult_krishna,
    queen_char,
)


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "DURYODHAN KA SHARIR VAJRA KA HOKAR BHI KAISE TOOTA"
OUTPUTS = {"edge": "duryodhan_vajra_short.mp4", "files": "duryodhan_vajra_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 84
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Mahabharata, Shalya Parva (Gadayuddha Parva): Bheem breaks Duryodhan's thighs on Shri Krishna's sign.",
    "Puranic & folk Mahabharata tradition: Gandhari's glance made Duryodhan's body vajra except his covered thigh.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Kurukshetra battlefield: glowing vajra Duryodhan blocks Bheem's gada with sparks",
        "vo": [
            ("build", [("किस्मत को कोसने वालो,", "KISMAT KO KOSNE WALO,"),
                       ("वज्र जैसा दुर्योधन कैसे टूटा सुनो।", "VAJRA JAISA DURYODHAN KAISE TOOTA SUNO.")], 0.04),
        ],
    },
    {
        "key": "gandhari",
        "text": "",
        "visual": "Palace hall: blindfolded Gandhari awaits while Shri Krishna makes Duryodhan tie waist leaves",
        "vo": [
            ("tell", [("गांधारी ने उसे बिना कपड़ों बुलाया,", "GANDHARI NE USE BINA KAPDON BULAYA,"),
                      ("पर श्री कृष्ण ने पत्ता बंधवा दिया।", "PAR SHRI KRISHNA NE PATTA BANDHWA DIYA.")], 0.04),
        ],
    },
    {
        "key": "vajra",
        "text": "",
        "visual": "Golden beam from Gandhari turns Duryodhan's upper body to vajra; thigh stays unarmored",
        "vo": [
            ("awe", [("उनकी दृष्टि से ऊपर का शरीर वज्र बना,", "UNKI DRISHTI SE UPAR KA SHARIR VAJRA BANA,"),
                     ("बस जंघा कच्ची रह गई।", "BAS JANGHA KACHCHI REH GAYI.")], 0.04),
        ],
    },
    {
        "key": "yudh",
        "text": "",
        "visual": "Kurukshetra: Bheem's gada fails against Duryodhan; Shri Krishna taps his own thigh as a sign",
        "vo": [
            ("tell", [("युद्ध में भीम की गदा बेअसर रही,", "YUDH MEIN BHEEM KI GADA BEASAR RAHI,"),
                      ("तब कृष्ण ने जंघा पर इशारा किया।", "TAB KRISHNA NE JANGHA PAR ISHARA KIYA.")], 0.04),
        ],
    },
    {
        "key": "patak",
        "text": "",
        "visual": "Bheem strikes Duryodhan's thigh with gada; Duryodhan falls in dust burst",
        "vo": [
            ("punch", [("भीम ने वहीं वार किया,", "BHEEM NE WAHIN VAAR KIYA,"),
                       ("तो अजेय दुर्योधन धराशायी हो गया।", "TO AJEYA DURYODHAN DHARASHAYI HO GAYA.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan with debate prompt, seamless loop into hook",
        "vo": [
            ("punch", [("अधर्म संग पूरी ताकत बेकार है,", "ADHARM SANG POORI TAAKAT BEKAAR HAI,"),
                       ("अब बताओ,", "AB BATAO,"),
                       ("गलती दुर्योधन की थी", "GALTI DURYODHAN KI THI"),
                       ("या कृष्ण की नीति।", "YA KRISHNA KI NEETI.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KISMAT": hexc("#FF8A80"), "VAJRA": GOLD, "DURYODHAN": hexc("#FF8A80"), "TOOTA": hexc("#FF5252"),
    "GANDHARI": GOLD, "KRISHNA": hexc("#82C4FF"), "PATTA": hexc("#69F0AE"),
    "JANGHA": hexc("#FF8A80"), "KACHCHI": hexc("#FF8A80"),
    "BHEEM": hexc("#FF9800"), "GADA": GOLD, "ISHARA": GOLD,
    "VAAR": hexc("#FF5252"), "DHARASHAYI": hexc("#FF5252"), "ADHARM": hexc("#FF8A80"), "NEETI": GOLD,
})

GROUND_Y = 1170


def _gada(ctx, x, y, ang, L=240, col="#D4AF37"):
    """Draw a heavy war mace oriented at ang."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    line(ctx, [(0, 0), (L - 36, 0)], hexc("#8D6E63"), 10)
    circle(ctx, L - 18, 0, 28, hexc(col))
    circle(ctx, L - 24, -8, 10, hexc("#FFF8E1"), a=0.55)
    ctx.restore()


def duryodhan_char(ctx, x, y, s, t, pose="stand", vajra=0.0, leaf_wrap=True, flip=False, rot=0.0):
    """7-head Duryodhan rig with optional vajra metallic sheen and waist-cloth."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        if rot:
            ctx.rotate(rot)
        ctx.scale(-s if flip else s, s)
        skin = hexc("#D89E72")
        metal_t = hexc("#FFD54F") if vajra > 0.5 else hexc("#8E1C22")
        metal_b = hexc("#B8860B") if vajra > 0.5 else hexc("#4A0B10")
        thigh_c = hexc("#D89E72")

        for sx in (-34, 34):
            _anat_leg(ctx, sx, -430, sx + (6 if sx > 0 else -6), -230, sx + (8 if sx > 0 else -8), -14, thigh_c)

        if leaf_wrap:
            _grad_poly(ctx, [(-64, -445), (64, -445), (72, -230), (-72, -230)],
                       hexc("#2E7D32"), hexc("#1B5E20"), 0, -445, 0, -230, k=0.1)
            line(ctx, [(-68, -440), (68, -440)], GOLD, 8)
        else:
            _grad_poly(ctx, [(-64, -445), (64, -445), (72, -160), (-72, -160)],
                       hexc("#7A1424"), hexc("#4A0B10"), 0, -445, 0, -160, k=0.1)

        if vajra > 0.2:
            glow(ctx, 0, -580, 170, GOLD, 0.35 * vajra)

        _grad_poly(ctx, [(-92, -700), (-38, -726), (38, -726), (92, -700), (62, -445), (-62, -445)],
                   metal_t, metal_b, -50, -720, 60, -445, k=0.1)
        line(ctx, [(-62, -445), (62, -445)], GOLD, 10)

        Ls, Rs = (-92, -688), (92, -688)
        if pose == "brace":
            _anat_arm(ctx, *Ls, -138, -610, -165, -520, skin)
            _anat_arm(ctx, *Rs, 138, -610, 165, -520, skin)
            _gada(ctx, 165, -520, -0.9, L=210)
        elif pose == "hit":
            _anat_arm(ctx, *Ls, -145, -740, -110, -820, skin)
            _anat_arm(ctx, *Rs, 145, -740, 110, -820, skin)
        else:
            _anat_arm(ctx, *Ls, -118, -565, -102, -455, skin)
            _anat_arm(ctx, *Rs, 118, -565, 102, -455, skin)

        _adult_head(ctx, t, skin, hexc("#1B1412"), mood="sad" if pose == "hit" else "angry", tilak=True, beard=True)
        _grad_poly(ctx, [(-44, -858), (-34, -924), (0, -958), (34, -924), (44, -858)], GOLD, hexc("#B8860B"), 0, -958, 0, -858, k=0.08)
        gem(ctx, 0, -906, 8, hexc("#FF5252"))
        ctx.restore()
    group(ctx, 1.0, draw)


def bheem_char(ctx, x, y, s, t, pose="stand", flip=False):
    """7-head Bheem rig with heavy war gada."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        skin = hexc("#CF8E60")
        for sx in (-36, 36):
            _anat_leg(ctx, sx, -430, sx + (6 if sx > 0 else -6), -230, sx + (8 if sx > 0 else -8), -14, skin)
        _grad_poly(ctx, [(-66, -445), (66, -445), (74, -145), (-74, -145)],
                   hexc("#E65100"), hexc("#BF360C"), 0, -445, 0, -145, k=0.1)
        _grad_poly(ctx, [(-96, -700), (-40, -726), (40, -726), (96, -700), (66, -445), (-66, -445)],
                   hexc("#FF8F00"), hexc("#E65100"), -50, -720, 60, -445, k=0.1)
        line(ctx, [(-66, -714), (60, -455)], GOLD, 12)

        Ls, Rs = (-96, -688), (96, -688)
        if pose == "swing":
            _anat_arm(ctx, *Ls, -110, -610, -40, -560, skin)
            _anat_arm(ctx, *Rs, 130, -630, 170, -540, skin)
            _gada(ctx, 170, -540, 0.35, L=240, col="#E0B040")
        else:
            _anat_arm(ctx, *Ls, -120, -565, -104, -455, skin)
            _anat_arm(ctx, *Rs, 120, -565, 104, -455, skin)
            _gada(ctx, 104, -455, -1.25, L=220, col="#E0B040")

        _adult_head(ctx, t, skin, hexc("#1B1412"), mood="angry", tilak=True, beard=True)
        _grad_poly(ctx, [(-44, -858), (-34, -922), (0, -956), (34, -922), (44, -858)], GOLD, hexc("#B8860B"), 0, -956, 0, -858, k=0.08)
        ctx.restore()
    group(ctx, 1.0, draw)


def battlefield_bg(ctx, t):
    sky(ctx, hexc("#1B1226"), hexc("#4A2038"), hexc("#7A3628"), mid_at=0.58)
    stars(ctx, t, n=40, a=0.45)
    hill(ctx, -80, 960, W + 160, 260, hexc("#281424"))
    hill(ctx, -80, 1030, W + 160, 200, hexc("#1A0D18"))
    g = cairo.LinearGradient(0, GROUND_Y - 20, 0, H + 80)
    for at, c in ((0.0, "#3E2318"), (1.0, "#1C0F0A")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, GROUND_Y - 20, W + 160, H - GROUND_Y + 100)
    ctx.fill()


def palace_bg(ctx, t):
    sky(ctx, hexc("#2C1810"), hexc("#5D3422"), hexc("#8C5432"), mid_at=0.52)
    for px in (110, 970):
        rrect(ctx, px - 42, 220, 84, 960, 8)
        rgba(ctx, hexc("#4A2B1D"))
        ctx.fill()
    g = cairo.LinearGradient(0, GROUND_Y - 20, 0, H + 80)
    for at, c in ((0.0, "#5C3A21"), (1.0, "#2E1B0E")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, GROUND_Y - 20, W + 160, H - GROUND_Y + 100)
    ctx.fill()


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def beats(self, d):
        return {"t": self.cue("TOOTA", d * 0.75)}

    def events(self, d):
        return [(0.08, "boom"), (self.beats(d)["t"], "zap")]

    def draw(self, ctx, t, d):
        battlefield_bg(ctx, t)
        bheem_char(ctx, 270, GROUND_Y, 0.76, t, pose="swing")
        duryodhan_char(ctx, 770, GROUND_Y, 0.78, t, pose="brace", vajra=1.0, flip=True)
        sparkle_burst(ctx, 560, 740, clamp(t / 0.6), n=14, r=210)


class Gandhari(Cued):
    def beats(self, d):
        return {"p": self.cue("PATTA", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["p"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        pu = clamp((t - b["p"]) / 0.5)
        palace_bg(ctx, t)
        queen_char(ctx, 220, GROUND_Y, 0.74, t, blindfold=True, pose="stand")
        adult_krishna(ctx, 530, GROUND_Y, 0.76, t, pose="bless")
        duryodhan_char(ctx, 830, GROUND_Y, 0.74, t, pose="stand", vajra=0.0, leaf_wrap=pu > 0.2, flip=True)


class Vajra(Cued):
    def beats(self, d):
        return {"v": self.cue("VAJRA", d * 0.45), "k": self.cue("KACHCHI", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(b["v"], "shimmer"), (b["k"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        vu = clamp((t - b["v"]) / 0.7)
        palace_bg(ctx, t)
        queen_char(ctx, 260, GROUND_Y, 0.76, t, blindfold=True, pose="stand")
        duryodhan_char(ctx, 780, GROUND_Y, 0.78, t, pose="stand", vajra=vu, leaf_wrap=True, flip=True)
        if vu > 0.05:
            line(ctx, [(310, 560), (740, 680)], GOLD, 18, 0.55 * vu)
            sparkle_burst(ctx, 780, 680, vu, n=12, r=200)


class Yudh(Cued):
    def beats(self, d):
        return {"i": self.cue("ISHARA", d * 0.72)}

    def events(self, d):
        return [(0.08, "thud"), (self.beats(d)["i"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        iu = clamp((t - b["i"]) / 0.6)
        battlefield_bg(ctx, t)
        bheem_char(ctx, 230, GROUND_Y, 0.72, t, pose="stand")
        adult_krishna(ctx, 520, GROUND_Y, 0.76, t, pose="bless")
        duryodhan_char(ctx, 830, GROUND_Y, 0.74, t, pose="brace", vajra=1.0, flip=True)
        if iu > 0:
            glow(ctx, 520, GROUND_Y - 260, 95, GOLD, 0.75 * iu)


class Patak(Cued):
    def beats(self, d):
        return {"v": self.cue("VAAR", d * 0.35), "d": self.cue("DHARASHAYI", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(b["v"], "whoosh"), (b["d"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        du = clamp((t - b["d"]) / 0.55)
        sx = math.sin(t * 45) * 14 * math.exp(-max(0.0, t - b["d"]) * 4) if t >= b["d"] else 0.0
        ctx.save()
        ctx.translate(sx, 0)
        battlefield_bg(ctx, t)
        adult_krishna(ctx, 210, GROUND_Y, 0.74, t, pose="bless")
        bheem_char(ctx, 490, GROUND_Y, 0.76, t, pose="swing")
        duryodhan_char(ctx, 840, GROUND_Y - 20 * ease_in_out(du), 0.76, t,
                       pose="hit" if du > 0.1 else "brace",
                       vajra=1.0, flip=True, rot=lerp(0.0, -1.42, ease_in_out(du)))
        if du > 0.05:
            sparkle_burst(ctx, 740, GROUND_Y - 120, du, n=14, r=240)
        ctx.restore()


class Cta(Cued):
    def beats(self, d):
        return {"n": self.cue("NEETI", d * 0.75)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["n"], "ghanti")]

    def draw(self, ctx, t, d):
        battlefield_bg(ctx, t)
        kanha_light(ctx, 540, 560, t, a=0.90)
        adult_krishna(ctx, 540, GROUND_Y, 0.84, t, pose="bless")
        sparkle_burst(ctx, 540, 620, clamp(t / 0.8), n=14, r=260)
        if t > d - 0.45:
            u = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Hook, Gandhari, Vajra, Yudh, Patak, Cta]
SCENE_CLASSES = {"hook": Hook, "gandhari": Gandhari, "vajra": Vajra, "yudh": Yudh, "patak": Patak, "cta": Cta}

UPLOAD = {
    "titles": [
        "Duryodhan Ka Sharir Vajra Ka Hokar Bhi Kaise Toota? Shri Krishna Ki Neeti #shorts",
        "Gandhari Ke Vardan Ke Baad Bhi Duryodhan Kyun Haara? Mahabharat Rahasya #shorts",
        "Shri Krishna Ne Apni Jangha Par Ishara Kyun Kiya? #shorts",
    ],
    "thumb_text": "VAJRA KAISE TOOTA?",
    "queries": ["duryodhan vajra sharir kahani", "gandhari duryodhan mahabharat", "krishna neeti shorts"],
    "description": (
        "Mata Gandhari ki drishti se Duryodhan ka poora sharir vajra ka ho gaya tha, par Shri Krishna ki "
        "ek chalaki ne uski jangha ko kachcha rakh diya. Yudh mein jab Bheem ki gada beasar rahi, tab "
        "Krishna ne apni jangha par ishara kiya.\n\n"
        "Kuch sanskaranon aur lok-parampara mein patte bandhne ki ye katha prasiddh hai.\n\n"
        "Aapko kya lagta hai — Duryodhan ki haar uski galti thi ya Shri Krishna ki neeti? Comment mein batao!\n\n"
        "#Shorts #Mahabharat #ShriKrishna #DivyaRahasya"
    ),
    "tags": [
        "duryodhan vajra body", "gandhari duryodhan story", "mahabharat rahasya",
        "shri krishna neeti", "bheem duryodhan yudh", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#Mahabharat", "#DivyaRahasya"],
    "pinned_comment": (
        "Duryodhan ki haar ki asli wajah kya thi — uska apna ahankar, ya Shri Krishna ki neeti? "
        "Apna jawab comment mein likho! 🙏"
    ),
}


def thumbnail(ctx):
    battlefield_bg(ctx, 0.5)
    duryodhan_char(ctx, 310, GROUND_Y + 150, 0.82, 0.5, pose="brace", vajra=1.0, flip=True)
    adult_krishna(ctx, 770, GROUND_Y + 150, 0.82, 0.5, pose="bless", flip=True)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.78)
    g.add_color_stop_rgba(0.75, 0, 0, 0, 0.55)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("VAJRA SHARIR", 205, 110, (1.0, 1.0, 1.0), 15)
    big("KAISE TOOTA?", 350, 165, GOLD, 22)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD, a=0.85)


if __name__ == "__main__":
    run(__file__)
