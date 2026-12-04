"""28 Din, 28 Geeta Niyam - Day 4: doosron se tulna aur jalan chhodna (~26s, 6 scenes).

  1. din4   - Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna
  2. tulna  - Dim room: Ankit sad holding glowing phone with social-media success/car cards, Krishna watching softly
  3. niyam  - Ankit puts phone down, looks at warm home altar diya, golden Shri Krishna aura expands
  4. aabhar - Ankit in grateful namaste looking up at radiant Shri Krishna as golden sparkles burst
  5. sukoon - Terrace sunrise: confident smiling Ankit beside Shri Krishna, rising sun
  6. cta    - Radiant Shri Krishna Abhaya darshan with Ankit in namaste, seamless loop into Scene 1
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
from core.devta import ell, group  # noqa: F401

from kathas.daadi_morpankh import FEET, home_altar, kanha_light, room_bg
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import (
    GOLD_A,
    MAN_S,
    MAN_Y,
    PHONE_BLUE,
    SAFF,
    _closed_eyes,
    ankit,
    dawn_wash,
    krishna_a,
    terrace_bg,
    tulsi_pot,
)
from kathas.geeta_niyam_02_chinta import ankit_day2, open_geeta_prop
from longform.mahabharat_3_shrap import adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 4 DOOSRON SE TULNA NAHI"
OUTPUTS = {"edge": "geeta_niyam_04_tulna_short.mp4", "files": "geeta_niyam_04_tulna_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 66
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 12.13-12.14 (adveshta sarva-bhutanam, santushtah satatam: free from envy, ever content).",
    "Bhagavad Gita 3.35 (svadharme nidhanam shreyah: walk your own path rather than imitating others).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din4",
        "text": "",
        "visual": "Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna",
        "vo": [
            ("build", [("28 दिन 28 गीता नियम का", "28 DIN 28 GEETA NIYAM KA"),
                       ("आज चौथा दिन है।", "AAJ CHAUTHA DIN HAI.")], 0.04),
        ],
    },
    {
        "key": "tulna",
        "text": "",
        "visual": "Dim room: sad Ankit looking at phone with floating social-media car/vacation cards, Krishna watching",
        "vo": [
            ("tell", [("अंकित सोशल मीडिया पर दूसरों की कामयाबी देखकर,", "ANKIT SOCIAL MEDIA PAR DOOSRON KI KAMYABI DEKHKAR,"),
                      ("खुद को कमतर समझता है और दुखी रहता है।", "KHUD KO KAMTAR SAMAJHTA HAI AUR DUKHI REHTA HAI.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Ankit stands peacefully near warm home altar diya as golden Shri Krishna aura expands",
        "vo": [
            ("tell", [("आज का गीता नियम है कि,", "AAJ KA GEETA NIYAM HAI KI,"),
                      ("दूसरों से तुलना करना बंद करें,", "DOOSRON SE TULNA KARNA BAND KAREIN,")], 0.04),
        ],
    },
    {
        "key": "aabhar",
        "text": "",
        "visual": "Ankit in grateful namaste with eyes closed beside radiant Shri Krishna as golden sparkles burst",
        "vo": [
            ("awe", [("और जो कुछ आपके पास है,", "AUR JO KUCH AAPKE PAAS HAI,"),
                     ("उसके लिए श्री कृष्ण का आभार मानें।", "USKE LIYE SHRI KRISHNA KA AABHAR MANEIN.")], 0.04),
        ],
    },
    {
        "key": "sukoon",
        "text": "",
        "visual": "Terrace sunrise: confident smiling Ankit beside Shri Krishna, golden sun rises on 'sukoon'",
        "vo": [
            ("awe", [("अंकित ने आज अपनी तुलना दूसरों से करना छोड़ा,", "ANKIT NE AAJ APNI TULNA DOOSRON SE KARNA CHHODA,"),
                     ("तो उसे अपने जीवन में सुकून महसूस हुआ।", "TO USE APNE JEEVAN MEIN SUKOON MEHSOOS HUA.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan with Ankit in namaste; seamless loop",
        "vo": [
            ("punch", [("आप भी इस यात्रा में साथ हैं,", "AAP BHI IS YATRA MEIN SAATH HAIN,"),
                       ("तो कमेंट में राधे-राधे लिखकर", "TO COMMENT MEIN RADHE-RADHE LIKHKAR"),
                       ("हाजिरी लगाएं।", "HAAJIRI LAGAYEIN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "28": GOLD_A, "GEETA": GOLD_A, "NIYAM": GOLD_A, "CHAUTHA": SAFF,
    "SOCIAL": PHONE_BLUE, "MEDIA": PHONE_BLUE, "KAMYABI": GOLD_A, "DUKHI": hexc("#FF8A80"),
    "TULNA": hexc("#FF8A80"), "BAND": hexc("#FF8A80"), "KRISHNA": hexc("#82C4FF"),
    "AABHAR": GOLD_A, "SUKOON": hexc("#69F0AE"), "RADHE": GOLD_A,
})


def social_card(ctx, x, y, u, kind="car"):
    """Floating social media envy card (car / trophy / vacation)."""
    if u <= 0:
        return
    k = ease_out_back(clamp(u))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    rrect(ctx, -64, -40, 128, 80, 14)
    rgba(ctx, hexc("#F2F4F8"), 0.94)
    ctx.fill()
    if kind == "car":
        rrect(ctx, -36, -6, 72, 22, 6)
        rgba(ctx, hexc("#E53935"))
        ctx.fill()
        circle(ctx, -20, 18, 8, hexc("#222222"))
        circle(ctx, 20, 18, 8, hexc("#222222"))
    else:
        circle(ctx, 0, -6, 18, GOLD_A)
        line(ctx, [(-12, 16), (12, 16)], hexc("#C79A5B"), 6)
    circle(ctx, 54, -32, 12, hexc("#E53935"))
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Din4(Cued):
    def beats(self, d):
        return {"k": self.cue("CHAUTHA", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.10)
        home_altar(ctx, 175, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 430, 540, t, a=0.72)
        krishna_a(ctx, 410, MAN_Y - 120, 0.80, t, pose="bless", a=0.52)
        ankit_day2(ctx, 790, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        open_geeta_prop(ctx, 450, FEET - 210, t, s=1.08)


class Tulna(Cued):
    def beats(self, d):
        return {"s": self.cue("KAMYABI", d * 0.45)}

    def events(self, d):
        return [(0.05, "pop"), (self.beats(d)["s"], "soft_thud")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.78)
        home_altar(ctx, 165, FEET - 120, t, lit=0.55)
        krishna_a(ctx, 240, MAN_Y - 110, 0.76, t, pose="bless", a=0.35)
        ankit(ctx, 640, MAN_Y - 70, MAN_S, t, pose="phone", mood="sad")
        social_card(ctx, 440, 460, clamp(t / 0.5), kind="car")
        social_card(ctx, 840, 490, clamp((t - 0.35) / 0.5), kind="trophy")


class Niyam(Cued):
    def beats(self, d):
        return {"n": self.cue("NIYAM", d * 0.35)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["n"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["n"]) / 1.1)
        room_bg(ctx, t, night=lerp(0.60, 0.12, u))
        home_altar(ctx, 185, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 420, 540, t, a=lerp(0.35, 0.85, u))
        krishna_a(ctx, 370, MAN_Y - 100, 0.82, t, pose="bless", a=lerp(0.45, 0.85, u))
        ankit_day2(ctx, 760, MAN_Y - 70, MAN_S, t, pose="stand", mood="calm")
        sparkle_burst(ctx, 370, 580, u, n=12, r=220)


class Aabhar(Cued):
    def beats(self, d):
        return {"a": self.cue("AABHAR", d * 0.72)}

    def events(self, d):
        return [(self.beats(d)["a"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        au = clamp((t - b["a"]) / 0.8)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#121633"), (0.55, "#282654"), (1.0, "#4B3832")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        kanha_light(ctx, 360, 520, t, a=0.85)
        adult_krishna(ctx, 340, MAN_Y - 80, 0.84, t, pose="bless")
        ankit_day2(ctx, 740, MAN_Y - 60, MAN_S, t, pose="namaste", mood="calm", eyes_closed=True)
        sparkle_burst(ctx, 340, 580, au, n=14, r=250)


class Sukoon(Cued):
    def beats(self, d):
        return {"s": self.cue("SUKOON", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["s"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        terrace_bg(ctx, t, ease_in_out(clamp(t / max(0.6, b["s"]))))
        tulsi_pot(ctx, 145, FEET + 20, t)
        adult_krishna(ctx, 340, MAN_Y - 80, 0.80, t, pose="bless")
        ankit_day2(ctx, 730, MAN_Y - 80, MAN_S, t, pose="stand", mood="calm")
        su = clamp((t - b["s"]) / 0.8)
        dawn_wash(ctx, 1.0 - su if su > 0 else 0.0, GOLD_A, 0.22)
        sparkle_burst(ctx, 540, 620, su, n=16, r=280)


class Cta(Cued):
    def beats(self, d):
        return {"r": self.cue("RADHE", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["r"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        room_bg(ctx, t, night=0.0)
        kanha_light(ctx, 390, 520, t, a=0.92)
        adult_krishna(ctx, 380, MAN_Y - 80, 0.84, t, pose="bless")
        ankit_day2(ctx, 770, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        sparkle_burst(ctx, 380, 580, clamp((t - b["r"]) / 0.8), n=12, r=240)
        if t > d - 0.45:
            u = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Din4().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din4, Tulna, Niyam, Aabhar, Sukoon, Cta]
SCENE_CLASSES = {"din4": Din4, "tulna": Tulna, "niyam": Niyam, "aabhar": Aabhar, "sukoon": Sukoon, "cta": Cta}

UPLOAD = {
    "titles": [
        "Doosron Ki Tarakki Dekh Kar Dukh Hota Hai? Geeta Ka Chautha Niyam | 28 Din 28 Geeta Niyam Day 4 #shorts",
        "Day 4: Comparison Aur Jalan Kaise Chhodein | Shri Krishna Ka Geeta Niyam #shorts",
        "Social Media Dekh Kar Khud Ko Kamtar Samajhte Ho? Ye Geeta Niyam Suno #shorts",
    ],
    "thumb_text": "DAY 4: TULNA BAND",
    "queries": ["doosron se tulna kaise band kare", "geeta gyan comparison", "krishna motivation shorts"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 4. Ankit ki tarah kya aap bhi social media par doosron ki kamyabi "
        "dekh kar khud ko kamtar samajhte ho? Aaj ka Geeta niyam: doosron se tulna karna band karein, aur "
        "jo kuch aapke paas hai uske liye Shri Krishna ka aabhar manein.\n\n"
        "Bhagavad Gita (12.13) kehti hai - jo sabse prem karta hai aur jo mila usmein santusht rehta hai, wahi "
        "sukoon paata hai. Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #StopComparing #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "stop comparing yourself", "social media comparison hindi",
        "krishna motivation", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 4 haajiri: aaj se apni tulna kisi aur se nahi karenge, aur jo hai uske liye Kanha ji ka "
        "dhanyavad denge — kaun kaun saath hai? 'Radhe Radhe' likhkar haajiri lagao!"
    ),
}


def thumbnail(ctx):
    room_bg(ctx, 0.5, night=0.45)
    glow(ctx, 300, 500, 380, PHONE_BLUE, 0.35)
    ankit(ctx, 310, MAN_Y, 0.88, 0.5, pose="phone", mood="sad")
    social_card(ctx, 170, 520, 1.0, kind="car")
    social_card(ctx, 480, 490, 1.0, kind="trophy")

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
    big("DOOSRON SE", 205, 100, (1.0, 1.0, 1.0), 15)
    big("TULNA?", 350, 185, GOLD_A, 22)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 4", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)


if __name__ == "__main__":
    run(__file__)
