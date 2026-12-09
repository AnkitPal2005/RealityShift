"""28 Din, 28 Geeta Niyam - Day 6: bhatakte mann ko ekagrata mein laana (~28s, 6 scenes).

  1. din6   - Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna
  2. bhatak - Dim room: Ankit distracted with wandering thought spirals and ticking clock beside books, Krishna watching
  3. niyam  - Ankit turns toward warm home altar diya as golden Shri Krishna aura pulls scattered thoughts inward
  4. dhyan  - Meditative indigo-gold space: Ankit with eyes closed in namaste beside radiant Shri Krishna & open Gita
  5. ekagra - Terrace sunrise: calm smiling Ankit beside Shri Krishna as golden sun rises on 'poora'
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
from core.engine import ease_in_out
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
    ankit,
    dawn_wash,
    krishna_a,
    terrace_bg,
    tulsi_pot,
)
from kathas.geeta_niyam_02_chinta import ankit_day2, open_geeta_prop
from kathas.geeta_niyam_05_aalas import book_stack, wall_clock
from longform.mahabharat_3_shrap import adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 6 BHATAKTA MANN AUR FOCUS"
OUTPUTS = {"edge": "geeta_niyam_06_focus_short.mp4", "files": "geeta_niyam_06_focus_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 76
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 6.26 (yato yato nischarati manas chanchalam asthiram: gently bring the wandering mind back under self-control).",
    "Bhagavad Gita 6.35 (abhyasena tu kaunteya vairagyena cha grihyate: the restless mind is steadied through steady practice and detachment).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din6",
        "text": "",
        "visual": "Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna",
        "vo": [
            ("build", [("हर काम बीच में छोड़ने वालो,", "HAR KAAM BEECH MEIN CHHODNE WALO,"),
                       ("आज गीता का,", "AAJ GEETA KA,"),
                       ("छठा नियम सुनो।", "CHHATHA NIYAM SUNO.")], 0.04),
        ],
    },
    {
        "key": "bhatak",
        "text": "",
        "visual": "Dim room: Ankit distracted by wandering thought spirals and ticking clock beside books, Krishna watching",
        "vo": [
            ("tell", [("अंकित काम शुरू करता,", "ANKIT KAAM SHURU KARTA,"),
                      ("तो हर मिनट उसका मन,", "TO HAR MINUTE USKA MANN,"),
                      ("भटक जाता था।", "BHATAK JAATA THA.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Ankit stands near warm home altar diya as golden Shri Krishna aura pulls scattered thoughts inward",
        "vo": [
            ("tell", [("आज का गीता नियम,", "AAJ KA GEETA NIYAM,"),
                      ("है कि जब भी मन,", "HAI KI JAB BHI MANN,"),
                      ("कहीं और भटके,", "KAHIN AUR BHATKE,")], 0.04),
        ],
    },
    {
        "key": "dhyan",
        "text": "",
        "visual": "Meditative indigo-gold space: Ankit with eyes closed in namaste beside radiant Shri Krishna and open Gita",
        "vo": [
            ("awe", [("तो उसे बिना डांटे प्यार से,", "TO USE BINA DAANTE PYAAR SE,"),
                     ("वापस श्री कृष्ण के,", "WAAPAS SHRI KRISHNA KE,"),
                     ("ध्यान में लाएं।", "DHYAN MEIN LAAYEIN.")], 0.04),
        ],
    },
    {
        "key": "ekagra",
        "text": "",
        "visual": "Terrace sunrise: confident smiling Ankit beside Shri Krishna as golden sun rises",
        "vo": [
            ("awe", [("अंकित ने आज भटकते मन को,", "ANKIT NE AAJ BHATAKTE MANN KO,"),
                     ("संभाला तो कठिन काम भी,", "SAMBHALA TO KATHIN KAAM BHI,"),
                     ("पूरा हो गया।", "POORA HO GAYA.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan with Ankit in namaste; seamless loop",
        "vo": [
            ("punch", [("आप भी आज मन को,", "AAP BHI AAJ MANN KO,"),
                       ("एकाग्र करेंगे तो कमेंट में,", "EKAGRA KARENGE TO COMMENT MEIN,"),
                       ("राधे-राधे लिखकर हाजिरी लगाएं।", "RADHE-RADHE LIKHKAR HAAJIRI LAGAYEIN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "GEETA": GOLD_A, "NIYAM": GOLD_A, "CHHATHA": SAFF,
    "BHATAK": hexc("#FF8A80"), "BHATKE": hexc("#FF8A80"), "BHATAKTE": hexc("#FF8A80"),
    "AAJ": hexc("#69F0AE"), "PYAAR": GOLD_A, "DHYAN": GOLD_A,
    "KRISHNA": hexc("#82C4FF"), "POORA": hexc("#69F0AE"),
    "EKAGRA": hexc("#69F0AE"), "RADHE": GOLD_A,
})


def wandering_thoughts(ctx, cx, cy, t, pull=0.0):
    """Floating distraction orbs drifting around Ankit's head, pulling inward when pull > 0."""
    ctx.save()
    for i, (ang0, rad, col) in enumerate((
        (-2.4, 155, "#64B5F6"),
        (-1.6, 185, "#FF8A80"),
        (-0.8, 165, "#FFD54F"),
        (-0.2, 145, "#CE93D8"),
    )):
        ang = ang0 + 0.35 * math.sin(t * 2.1 + i * 1.4)
        r_now = lerp(rad, 24, pull)
        ox = cx + math.cos(ang) * r_now
        oy = cy + math.sin(ang) * r_now * 0.72 + math.sin(t * 2.8 + i) * 8 * (1.0 - pull)
        a = lerp(0.75, 0.0, pull)
        circle(ctx, ox, oy, 22 - i * 2, hexc(col), a * 0.28)
        circle(ctx, ox, oy, 11, hexc(col), a * 0.78)
        ctx.arc(ox, oy, 18, 0, math.pi * 1.4)
        rgba(ctx, hexc(col), a * 0.65)
        ctx.set_line_width(2.5)
        ctx.stroke()
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Din6(Cued):
    def beats(self, d):
        return {"k": self.cue("CHHATHA", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.10)
        home_altar(ctx, 175, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 430, 540, t, a=0.72)
        krishna_a(ctx, 375, MAN_Y - 120, 0.80, t, pose="bless", a=0.52)
        ankit_day2(ctx, 795, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        open_geeta_prop(ctx, 595, FEET - 175, t, s=1.02)


class Bhatak(Cued):
    def beats(self, d):
        return {"m": self.cue("MANN", d * 0.45), "b": self.cue("BHATAK", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.08, "tick"), (0.60, "tock"), (b["m"], "tick"), (b["b"], "soft_thud")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.75)
        home_altar(ctx, 165, FEET - 120, t, lit=0.50)
        wall_clock(ctx, 845, 420, t, speed=1.9, r=60)
        book_stack(ctx, 845, FEET - 10, s=1.05)
        krishna_a(ctx, 250, MAN_Y - 110, 0.76, t, pose="bless", a=0.36)
        ankit(ctx, 610, MAN_Y - 70, MAN_S, t, pose="phone", mood="sad")
        wandering_thoughts(ctx, 610, 620, t, pull=0.0)


class Niyam(Cued):
    def beats(self, d):
        return {"n": self.cue("NIYAM", d * 0.35)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["n"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["n"]) / 1.1)
        room_bg(ctx, t, night=lerp(0.62, 0.14, u))
        home_altar(ctx, 185, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 420, 540, t, a=lerp(0.35, 0.85, u))
        krishna_a(ctx, 370, MAN_Y - 100, 0.82, t, pose="bless", a=lerp(0.45, 0.85, u))
        ankit_day2(ctx, 760, MAN_Y - 70, MAN_S, t, pose="stand", mood="calm", flip=True)
        wandering_thoughts(ctx, 760, 620, t, pull=ease_in_out(u) * 0.85)
        sparkle_burst(ctx, 370, 580, u, n=12, r=220)


class Dhyan(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.65)}

    def events(self, d):
        return [(self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ku = clamp((t - b["k"]) / 0.8)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#101536"), (0.55, "#282256"), (1.0, "#4A3530")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        kanha_light(ctx, 350, 520, t, a=0.86)
        adult_krishna(ctx, 340, MAN_Y - 80, 0.84, t, pose="bless")
        ankit_day2(ctx, 740, MAN_Y - 60, MAN_S, t, pose="namaste", mood="calm", eyes_closed=True)
        open_geeta_prop(ctx, 540, FEET - 150, t, s=0.92)
        sparkle_burst(ctx, 340, 580, ku, n=14, r=250)


class Ekagra(Cued):
    def beats(self, d):
        return {"p": self.cue("POORA", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["p"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        terrace_bg(ctx, t, ease_in_out(clamp(t / max(0.6, b["p"]))))
        tulsi_pot(ctx, 145, FEET + 20, t)
        adult_krishna(ctx, 340, MAN_Y - 80, 0.80, t, pose="bless")
        ankit_day2(ctx, 730, MAN_Y - 80, MAN_S, t, pose="stand", mood="calm")
        su = clamp((t - b["p"]) / 0.8)
        dawn_wash(ctx, 1.0 - su if su > 0 else 0.0, GOLD_A, 0.22)
        sparkle_burst(ctx, 540, 620, su, n=16, r=280)


class Cta(Cued):
    def beats(self, d):
        return {"r": self.cue("RADHE", d * 0.55)}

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
            Din6().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din6, Bhatak, Niyam, Dhyan, Ekagra, Cta]
SCENE_CLASSES = {"din6": Din6, "bhatak": Bhatak, "niyam": Niyam, "dhyan": Dhyan, "ekagra": Ekagra, "cta": Cta}

UPLOAD = {
    "titles": [
        "Padhai Ya Kaam Mein Mann Kyun Bhatakta Hai? | 28 Din 28 Geeta Niyam Day 6 #shorts",
        "Day 6: Bhatakte Mann Ko Ekagra Kaise Karein? | Geeta Niyam #shorts",
        "Ek Kaam Par Dhyan Kyun Nahi Tikta? Ye Geeta Niyam Suno #shorts",
    ],
    "thumb_text": "DAY 6: FOCUS",
    "queries": ["focus kaise badhaye geeta gyan", "mann bhatakta hai kya kare", "krishna motivation shorts"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 6. Kya aapka mann bhi ek kaam par tikne ke bajay har do minute mein "
        "bhatak jaata hai? Aaj ka Geeta niyam: jab bhi mann bhatke, khud par gussa kiye bina use pyaar se "
        "waapas apne kaam aur Shri Krishna ke dhyan mein laayein.\n\n"
        "Bhagavad Gita (6.26) kehti hai - chanchal mann jahan bhi bhatke, use wahan se niyantrit karke "
        "waapas apni aatma aur kartavya mein sthir karo. Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #Focus #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "focus kaise badhaye", "mann ko kabu kaise kare",
        "krishna motivation", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 6 haajiri: aaj kaun sa ek kaam bina phone ya distraction ke poore focus se karoge? 🙏 "
        "Comment mein 'Radhe Radhe' likhkar sankalp lo!"
    ),
}


def thumbnail(ctx):
    room_bg(ctx, 0.5, night=0.45)
    glow(ctx, 300, 500, 380, PHONE_BLUE, 0.35)
    ankit(ctx, 310, MAN_Y, 0.88, 0.5, pose="phone", mood="sad")
    wandering_thoughts(ctx, 310, 520, 0.4, pull=0.0)
    wall_clock(ctx, 175, 480, 0.6, speed=1.8, r=58)
    book_stack(ctx, 470, FEET - 10, s=1.0)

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
    big("MANN BHATAKTA", 205, 110, (1.0, 1.0, 1.0), 15)
    big("HAI?", 350, 175, GOLD_A, 22)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 6", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)


if __name__ == "__main__":
    run(__file__)
