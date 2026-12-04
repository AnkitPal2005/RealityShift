"""Jab Bhagwan Bhes Badal Ke Aaye - Mandir Ke Bahar Bhookha Bacha & Mahadev (~28s, 6 scenes).

  1. bhookha  - Cold night: hungry child sitting on Shiv temple steps crying, Mahadev aura above
  2. kapat    - Temple gate locked tight, silent cold night, Shivling glowing inside
  3. pukar    - Child looks through gate bars at glowing Shivling and prays to Bholenath
  4. sadhu    - Kind sadhu drapes warm blanket over child and gives hot food bowl
  5. trishul  - Child turns to thank, sadhu vanished; only a glowing Trishul planted in ground
  6. cta      - Child bows in namaste before glowing Trishul & Mahadev aura, seamless loop into Scene 1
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
from core.devta import ell, group  # noqa: F401

from kathas.daadi_morpankh import FEET, kanha_light
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, HAIR_M, SAFF, SKIN_M, _closed_eyes
from kathas.hasanamba_mandir import prasad_bowl


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "MANDIR KE BAHAR BHOOKHA BACHA MAHADEV NE BHEJA PRASAD"
OUTPUTS = {"edge": "mandir_seedhi_mahadev_short.mp4", "files": "mandir_seedhi_mahadev_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 88
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

ICE_BLUE = hexc("#9AD0FF")
STONE_D = hexc("#3D3244")
STONE_L = hexc("#5E4E68")

SOURCES = [
    "Original devotional short story (Kalpanik Prerak Katha) for Divya Rahasya 5:30 PM slot.",
    "Shiva Purana / traditional bhakti motif (Bholenath Karunavatar — Shiva answers the sincere call of the helpless).",
]

SPEC = [
    {
        "key": "bhookha",
        "text": "",
        "visual": "Cold night: hungry little boy crying on Shiv temple steps under Mahadev's golden aura",
        "vo": [
            ("build", [("दो दिन से भूखा एक छोटा बच्चा", "DO DIN SE BHOOKHA EK CHHOTA BACHA"),
                       ("शिव मंदिर की सीढ़ियों पर बैठा रो रहा था।", "SHIV MANDIR KI SEEDHIYON PAR BAITHA RO RAHA THA.")], 0.04),
        ],
    },
    {
        "key": "kapat",
        "text": "",
        "visual": "Locked temple gate in freezing night silence; glowing Shivling visible behind gate",
        "vo": [
            ("tell", [("मंदिर के कपाट बंद हो चुके थे", "MANDIR KE KAPAT BAND HO CHUKE THE"),
                      ("और तेज ठंड में उसे पूछने वाला कोई नहीं था।", "AUR TEZ THAND MEIN USE POOCHHNE WALA KOI NAHI THA.")], 0.04),
        ],
    },
    {
        "key": "pukar",
        "text": "",
        "visual": "Child looks through gate bars at glowing Shivling with tears and prays to Bholenath",
        "vo": [
            ("awe", [("बच्चे ने शिवलिंग की ओर देखकर कहा,", "BACHE NE SHIVLING KI OR DEKHKAR KAHA,"),
                     ("भोलेनाथ, क्या आज भी मुझे भूखा ही सोना पड़ेगा।", "BHOLENATH, KYA AAJ BHI MUJHE BHOOKHA HI SONA PADEGA.")], 0.04),
        ],
    },
    {
        "key": "sadhu",
        "text": "",
        "visual": "Kind sadhu covers child with warm saffron blanket and serves hot steaming food bowl",
        "vo": [
            ("tell", [("तभी एक साधु वहां आए,", "TABHI EK SADHU WAHAN AAYE,"),
                      ("बच्चे को गरम कंबल ओढ़ाया", "BACHE KO GARAM KAMBAL ODHAYA"),
                      ("और भरपेट गरम भोजन खिलाया।", "AUR BHARPET GARAM BHOJAN KHILAYA.")], 0.04),
        ],
    },
    {
        "key": "trishul",
        "text": "",
        "visual": "Child turns to thank; sadhu vanished, glowing Trishul stands planted beside steps",
        "vo": [
            ("awe", [("जब बच्चे ने सिर उठाकर धन्यवाद कहना चाहा,", "JAB BACHE NE SIR UTHAKAR DHANYAVAD KEHNA CHAHA,"),
                     ("तो वहां सिर्फ एक चमकता हुआ त्रिशूल गड़ा था।", "TO WAHAN SIRF EK CHAMAKTA HUA TRISHUL GADA THA.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Child bows in namaste before glowing Trishul and Mahadev aura; seamless loop",
        "vo": [
            ("punch", [("महादेव के सच्चे भक्त हैं,", "MAHADEV KE SACHHE BHAKT HAIN,"),
                       ("तो कमेंट में हर हर महादेव लिखना न भूलें।", "TO COMMENT MEIN HAR HAR MAHADEV LIKHNA NA BHOOLEN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "BHOOKHA": hexc("#FF8A80"), "SHIV": GOLD_A, "MANDIR": GOLD_A, "BAND": hexc("#FF8A80"),
    "THAND": ICE_BLUE, "SHIVLING": GOLD_A, "BHOLENATH": GOLD_A,
    "SADHU": SAFF, "KAMBAL": SAFF, "BHOJAN": hexc("#69F0AE"),
    "TRISHUL": GOLD_A, "MAHADEV": GOLD_A, "HAR": SAFF,
})


def shivling(ctx, x, y, s=1.0, glow_a=0.7):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -45, 130, GOLD_A, glow_a)
    rrect(ctx, -68, 0, 136, 26, 8)
    rgba(ctx, hexc("#2E2634"))
    ctx.fill()
    rrect(ctx, -32, -88, 64, 90, 30)
    rgba(ctx, hexc("#1F1824"))
    ctx.fill()
    for dy in (-62, -52, -42):
        line(ctx, [(-16, dy), (16, dy)], hexc("#EAEAEA"), 3)
    circle(ctx, 0, -52, 5, hexc("#E53935"))
    ctx.restore()


def temple_steps_bg(ctx, t, night=0.8, locked=True):
    dv.sky(ctx, hexc("#0B0D1D"), hexc("#1B213A"), hexc("#2D2B42"), 0.6)
    dv.stars(ctx, t, n=55, a=night * 0.85)
    # Stone temple facade & steps
    rrect(ctx, 180, 340, 720, GROUND - 340, 12)
    rgba(ctx, STONE_D)
    ctx.fill()
    # Gate opening with Shivling inside
    rrect(ctx, 370, 480, 340, 420, 14)
    rgba(ctx, hexc("#120E18"))
    ctx.fill()
    shivling(ctx, 540, 880, s=1.05, glow_a=0.75)
    if locked:
        for gx in range(410, 680, 44):
            line(ctx, [(gx, 485), (gx, 900)], hexc("#5B6472"), 6)
        rrect(ctx, 518, 670, 44, 48, 8)
        rgba(ctx, GOLD_A)
        ctx.fill()
    # 3 stone steps at bottom
    for i in range(3):
        rrect(ctx, 120 - i * 35, 900 + i * 65, 840 + i * 70, 65, 6)
        rgba(ctx, STONE_L if i % 2 == 0 else STONE_D)
        ctx.fill()
    ctx.rectangle(-80, GROUND - 20, W + 160, H - GROUND + 120)
    rgba(ctx, hexc("#221E29"))
    ctx.fill()


def child_boy(ctx, x, y, s, t, pose="shiver", blanket=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    shiver = 3 * math.sin(t * 16) if pose == "shiver" else 0
    # Legs
    for sx in (-16, 16):
        rrect(ctx, sx - 8, -110, 16, 105, 6)
        rgba(ctx, hexc("#283044"))
        ctx.fill()
    # Torso
    col = SAFF if blanket else hexc("#5A687A")
    rrect(ctx, -38 + shiver, -240, 76, 135, 16)
    rgba(ctx, col)
    ctx.fill()
    if pose == "namaste":
        line(ctx, [(-34, -210), (-8, -165)], SKIN_M, 14)
        line(ctx, [(34, -210), (8, -165)], SKIN_M, 14)
    # Head
    circle(ctx, shiver, -280, 38, SKIN_M)
    ctx.arc(shiver, -292, 38, math.pi, 0)
    rgba(ctx, HAIR_M)
    ctx.fill()
    for ex in (-12, 12):
        circle(ctx, ex + shiver, -280, 4, hexc("#1A1A1A"))
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Bhookha(Cued):
    def beats(self, d):
        return {"r": self.cue("RO", d * 0.72)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["r"], "soft_thud")]

    def draw(self, ctx, t, d):
        temple_steps_bg(ctx, t, night=0.88, locked=True)
        kanha_light(ctx, 540, 560, t, a=0.45)
        child_boy(ctx, 540, FEET - 30, 1.05, t, pose="shiver", blanket=False)


class Kapat(Cued):
    def beats(self, d):
        return {"t": self.cue("THAND", d * 0.55)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["t"], "soft_thud")]

    def draw(self, ctx, t, d):
        temple_steps_bg(ctx, t, night=0.95, locked=True)
        child_boy(ctx, 320, FEET - 30, 1.0, t, pose="shiver", blanket=False)
        dv.trishul(ctx, 830, FEET - 30, 0.75, t, a=0.45)


class Pukar(Cued):
    def beats(self, d):
        return {"b": self.cue("BHOLENATH", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["b"]) / 1.0)
        temple_steps_bg(ctx, t, night=lerp(0.85, 0.45, u), locked=True)
        kanha_light(ctx, 540, 680, t, a=lerp(0.4, 0.9, u))
        child_boy(ctx, 330, FEET - 30, 1.05, t, pose="namaste", blanket=False)
        sparkle_burst(ctx, 540, 760, u, n=12, r=200)


class Sadhu(Cued):
    def beats(self, d):
        return {"s": self.cue("SADHU", d * 0.35), "f": self.cue("BHOJAN", d * 0.78)}

    def events(self, d):
        return [(self.beats(d)["s"], "shimmer"), (self.beats(d)["f"], "ghanti")]

    def draw(self, ctx, t, d):
        temple_steps_bg(ctx, t, night=0.45, locked=True)
        kanha_light(ctx, 420, 600, t, a=0.72)
        dv.brahmin(ctx, 340, FEET - 20, 0.76, t, pose="bless", mood="smile")
        child_boy(ctx, 710, FEET - 30, 1.05, t, pose="namaste", blanket=True)
        prasad_bowl(ctx, 540, FEET - 30, t)


class Trishul(Cued):
    def beats(self, d):
        return {"t": self.cue("TRISHUL", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["t"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tu = clamp((t - b["t"]) / 0.7)
        temple_steps_bg(ctx, t, night=0.25, locked=False)
        kanha_light(ctx, 400, 620, t, a=0.92)
        dv.trishul(ctx, 380, FEET - 20, 1.05, t, a=1.0)
        child_boy(ctx, 730, FEET - 30, 1.05, t, pose="namaste", blanket=True)
        sparkle_burst(ctx, 380, 660, tu, n=16, r=240)


class Cta(Cued):
    def beats(self, d):
        return {"m": self.cue("MAHADEV", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["m"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        temple_steps_bg(ctx, t, night=0.2, locked=False)
        kanha_light(ctx, 400, 600, t, a=0.95)
        dv.trishul(ctx, 380, FEET - 20, 1.08, t, a=1.0)
        child_boy(ctx, 730, FEET - 30, 1.05, t, pose="namaste", blanket=True)
        sparkle_burst(ctx, 380, 660, clamp((t - b["m"]) / 0.8), n=14, r=240)
        if t > d - 0.45:
            u = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Bhookha().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Bhookha, Kapat, Pukar, Sadhu, Trishul, Cta]
SCENE_CLASSES = {
    "bhookha": Bhookha, "kapat": Kapat, "pukar": Pukar,
    "sadhu": Sadhu, "trishul": Trishul, "cta": Cta,
}

UPLOAD = {
    "titles": [
        "Mandir Ke Bahar Bhookha Baitha Tha Bacha... Phir Mahadev Ne Khud Bheja Prasad! #shorts",
        "Band Shiv Mandir Ke Bahar Roya Bacha... Aur Bholenath Sadhu Bankar Aaye! #shorts",
        "Thand Mein Bhookha Bacha... Phir Zameen Par Mila Chamakta Trishul! #shorts #harharmahadev",
    ],
    "thumb_text": "MANDIR KE BAHAR BHOOKHA BACHA!",
    "queries": ["mahadev chamatkar kahani", "har har mahadev shorts", "shiv ji bhakti story"],
    "description": (
        "Do din se bhookha ek chhota bacha Shiv mandir ki seedhiyon par baitha ro raha tha. Mandir ke "
        "kapat band the aur tez thand thi. Tabhi ek sadhu aaye, garam kambal odhaya aur bharpet bhojan "
        "khilaya — par jab bache ne sir uthaya, wahan sirf ek chamakta hua trishul gada tha.\n\n"
        "Yeh ek kalpanik prerak katha hai. Mahadev ke sachhe bhakt hain to comment mein 'Har Har Mahadev' "
        "likhna na bhoolen!\n\n"
        "#Shorts #HarHarMahadev #Mahadev #DivyaRahasya"
    ),
    "tags": [
        "har har mahadev", "mahadev chamatkar", "shiv bhakti shorts", "bholenath story",
        "emotional bhakti kahani", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#HarHarMahadev", "#DivyaRahasya"],
    "pinned_comment": (
        "Mahadev hamesha apne bhakton ki pukar sunte hain 🙏 Agar aap bhi Bholenath par bharosa rakhte "
        "hain to comment mein 'Har Har Mahadev' zaroor likhein!"
    ),
}


def thumbnail(ctx):
    temple_steps_bg(ctx, 0.5, night=0.65, locked=False)
    kanha_light(ctx, 740, 620, 0.5, a=0.90)
    child_boy(ctx, 320, FEET - 30, 1.15, 0.5, pose="namaste", blanket=True)
    dv.trishul(ctx, 760, FEET - 20, 1.15, 0.5, a=1.0)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 540)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.80)
    g.add_color_stop_rgba(0.75, 0, 0, 0, 0.55)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 540)
    ctx.fill()
    big("BHOOKHA THA BACHA...", 195, 92, (1.0, 1.0, 1.0), 15)
    big("MAHADEV AA GAYE!", 340, 122, GOLD_A, 20)
    text(ctx, "DIVYA RAHASYA", 540, 1780, 42, GOLD_A, a=0.85)


if __name__ == "__main__":
    run(__file__)
