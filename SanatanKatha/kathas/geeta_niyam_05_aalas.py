"""28 Din, 28 Geeta Niyam - Day 5: kaam ko kal par taalna band karna (~25s, 6 scenes).

  1. din5   - Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna
  2. aalas  - Dim room: wall clock ticking fast, Ankit slumped on phone avoiding stacked desk books, Krishna watching
  3. niyam  - Ankit puts phone down near warm home altar diya, golden Shri Krishna aura expands
  4. kadam  - Ankit opens his book at the desk with focused determination as radiant Shri Krishna blesses him
  5. shakti - Terrace sunrise: energetic smiling Ankit beside Shri Krishna, golden sun rises on 'aasani'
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


TOPIC = "28 DIN 28 GEETA NIYAM DAY 5 AALAS AUR KAL PAR TAALNA BAND"
OUTPUTS = {"edge": "geeta_niyam_05_aalas_short.mp4", "files": "geeta_niyam_05_aalas_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 70
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 3.8 (niyatam kuru karma tvam karma jyayo hy akarmanah: perform your duty, action is better than inaction).",
    "Bhagavad Gita 18.28 (dirgha-sutri: procrastination is a tamasic obstacle to duty and growth).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din5",
        "text": "",
        "visual": "Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna",
        "vo": [
            ("build", [("हर काम कल पर टालने वालो,", "HAR KAAM KAL PAR TAALNE WALO,"),
                       ("आज गीता का पांचवां नियम सुनो।", "AAJ GEETA KA PAANCHVAN NIYAM SUNO.")], 0.04),
        ],
    },
    {
        "key": "aalas",
        "text": "",
        "visual": "Dim room: wall clock ticking fast, slumped Ankit scrolling phone beside stacked books, Krishna watching",
        "vo": [
            ("tell", [("अंकित हर जरूरी काम कल पर टालता रहा,", "ANKIT HAR ZAROORI KAAM KAL PAR TAALTA RAHA,"),
                      ("तो पूरा दिन बिना कुछ किए निकल गया।", "TO POORA DIN BINA KUCH KIYE NIKAL GAYA.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Ankit stands near warm home altar diya as golden Shri Krishna aura expands",
        "vo": [
            ("tell", [("आज का गीता नियम है कि,", "AAJ KA GEETA NIYAM HAI KI,"),
                      ("कल का इंतजार छोड़कर आज ही,", "KAL KA INTEZAAR CHHODKAR AAJ HI,")], 0.04),
        ],
    },
    {
        "key": "kadam",
        "text": "",
        "visual": "Ankit holds open book with calm focus beside radiant Shri Krishna as golden sparkles burst",
        "vo": [
            ("awe", [("अपने काम का पहला छोटा कदम,", "APNE KAAM KA PEHLA CHHOTA KADAM,"),
                     ("श्री कृष्ण को समर्पित करके उठाएं।", "SHRI KRISHNA KO SAMARPIT KARKE UTHAYEIN.")], 0.04),
        ],
    },
    {
        "key": "shakti",
        "text": "",
        "visual": "Terrace sunrise: confident smiling Ankit beside Shri Krishna, golden sun rises",
        "vo": [
            ("awe", [("अंकित ने आज आलस छोड़ पहला कदम उठाया,", "ANKIT NE AAJ AALAS CHHOD PEHLA KADAM UTHAYA,"),
                     ("तो कठिन काम भी आसानी से पूरा हो गया।", "TO KATHIN KAAM BHI AASAANI SE POORA HO GAYA.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan with Ankit in namaste; seamless loop",
        "vo": [
            ("punch", [("आप भी आज काम टालना छोड़ रहे हैं,", "AAP BHI AAJ KAAM TAALNA CHHOD RAHE HAIN,"),
                       ("तो कमेंट में राधे-राधे लिखकर", "TO COMMENT MEIN RADHE-RADHE LIKHKAR"),
                       ("हाजिरी लगाएं।", "HAAJIRI LAGAYEIN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "28": GOLD_A, "GEETA": GOLD_A, "NIYAM": GOLD_A, "PAANCHVAN": SAFF,
    "KAL": hexc("#FF8A80"), "TAALTA": hexc("#FF8A80"), "NIKAL": hexc("#FF8A80"),
    "AAJ": hexc("#69F0AE"), "PEHLA": GOLD_A, "KADAM": GOLD_A,
    "KRISHNA": hexc("#82C4FF"), "AALAS": hexc("#FF8A80"), "AASAANI": hexc("#69F0AE"),
    "RADHE": GOLD_A,
})


def wall_clock(ctx, x, y, t, speed=1.0, r=58):
    """Animated wall clock showing time slipping away."""
    ctx.save()
    ctx.translate(x, y)
    circle(ctx, 0, 0, r + 6, hexc("#5D4037"))
    circle(ctx, 0, 0, r, hexc("#FFFDF7"))
    rgba(ctx, hexc("#8D6E63"), 0.55)
    ctx.set_line_width(2)
    for i in range(12):
        ang = i * math.pi / 6
        ctx.move_to(math.cos(ang) * (r - 10), math.sin(ang) * (r - 10))
        ctx.line_to(math.cos(ang) * (r - 3), math.sin(ang) * (r - 3))
    ctx.stroke()
    # Minute hand
    ma = -math.pi / 2 + t * 2.6 * speed
    line(ctx, [(0, 0), (math.cos(ma) * (r - 14), math.sin(ma) * (r - 14))], hexc("#D32F2F"), 4)
    # Hour hand
    ha = -math.pi / 2 + t * 0.45 * speed
    line(ctx, [(0, 0), (math.cos(ha) * (r - 26), math.sin(ha) * (r - 26))], hexc("#263238"), 5)
    circle(ctx, 0, 0, 5, hexc("#263238"))
    ctx.restore()


def book_stack(ctx, x, y, s=1.0):
    """Stack of unread work/study books on the floor/desk."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for dy, w, col in ((0, 128, "#C62828"), (-24, 114, "#1565C0"), (-46, 102, "#EF6C00")):
        rrect(ctx, -w / 2, dy - 22, w, 22, 5)
        rgba(ctx, hexc(col))
        ctx.fill()
        rrect(ctx, -w / 2 + 8, dy - 18, w - 16, 4, 2)
        rgba(ctx, hexc("#FFF8E1"), 0.55)
        ctx.fill()
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Din5(Cued):
    def beats(self, d):
        return {"k": self.cue("PAANCHVAN", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.10)
        home_altar(ctx, 175, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 430, 540, t, a=0.72)
        krishna_a(ctx, 410, MAN_Y - 120, 0.80, t, pose="bless", a=0.52)
        ankit_day2(ctx, 790, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        open_geeta_prop(ctx, 450, FEET - 210, t, s=1.08)


class Aalas(Cued):
    def beats(self, d):
        return {"t": self.cue("TAALTA", d * 0.42), "n": self.cue("NIKAL", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        return [(0.08, "tick"), (0.55, "tock"), (b["t"], "tick"), (b["n"], "soft_thud")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.78)
        home_altar(ctx, 165, FEET - 120, t, lit=0.50)
        wall_clock(ctx, 840, 420, t, speed=1.8, r=60)
        book_stack(ctx, 840, FEET - 10, s=1.05)
        krishna_a(ctx, 250, MAN_Y - 110, 0.76, t, pose="bless", a=0.35)
        ankit(ctx, 610, MAN_Y - 70, MAN_S, t, pose="phone", mood="sad")


class Niyam(Cued):
    def beats(self, d):
        return {"n": self.cue("NIYAM", d * 0.35)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["n"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["n"]) / 1.1)
        room_bg(ctx, t, night=lerp(0.62, 0.12, u))
        home_altar(ctx, 185, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 420, 540, t, a=lerp(0.35, 0.85, u))
        krishna_a(ctx, 370, MAN_Y - 100, 0.82, t, pose="bless", a=lerp(0.45, 0.85, u))
        ankit_day2(ctx, 760, MAN_Y - 70, MAN_S, t, pose="stand", mood="calm")
        sparkle_burst(ctx, 370, 580, u, n=12, r=220)


class Kadam(Cued):
    def beats(self, d):
        return {"k": self.cue("SAMARPIT", d * 0.70)}

    def events(self, d):
        return [(self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ku = clamp((t - b["k"]) / 0.8)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#121633"), (0.55, "#282654"), (1.0, "#4B3832")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        kanha_light(ctx, 350, 520, t, a=0.85)
        adult_krishna(ctx, 340, MAN_Y - 80, 0.84, t, pose="bless")
        ankit_day2(ctx, 740, MAN_Y - 60, MAN_S, t, pose="namaste", mood="calm", eyes_closed=True)
        open_geeta_prop(ctx, 540, FEET - 150, t, s=0.92)
        sparkle_burst(ctx, 340, 580, ku, n=14, r=250)


class Shakti(Cued):
    def beats(self, d):
        return {"s": self.cue("AASAANI", d * 0.70)}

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
            Din5().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din5, Aalas, Niyam, Kadam, Shakti, Cta]
SCENE_CLASSES = {"din5": Din5, "aalas": Aalas, "niyam": Niyam, "kadam": Kadam, "shakti": Shakti, "cta": Cta}

UPLOAD = {
    "titles": [
        "Kaam Kal Par Taalne Ki Aadat Kaise Chhodein? | 28 Din 28 Geeta Niyam Day 5 #shorts",
        "Day 5: Aalas Aur Procrastination Kaise Chhodein? | Geeta Niyam #shorts",
        "Kal Se Pakka Karte Din Nikal Jaata Hai? Ye Geeta Niyam Suno #shorts",
    ],
    "thumb_text": "DAY 5: AALAS BAND",
    "queries": ["procrastination kaise dur kare", "aalas kaise chhode geeta gyan", "krishna motivation shorts"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 5. Ankit ki tarah kya aap bhi har zaroori kaam 'kal se karunga' keh kar "
        "taalte rehte ho? Aaj ka Geeta niyam: kal ka intezaar chhodkar aaj hi apne kaam ka pehla chhota kadam "
        "Shri Krishna ko samarpit karke uthayein.\n\n"
        "Bhagavad Gita (3.8) kehti hai - niyamit karm karo, kyunki kuch na karne se karm karna hamesha shreshth "
        "hai. Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #StopProcrastinating #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "stop procrastination hindi", "aalas kaise chhode",
        "krishna motivation", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 5 haajiri: aaj kaun sa ek adhoora kaam bina kal par taale shuru karoge? 🙏 "
        "Comment mein 'Radhe Radhe' likhkar sankalp lo!"
    ),
}


def thumbnail(ctx):
    room_bg(ctx, 0.5, night=0.45)
    glow(ctx, 300, 500, 380, PHONE_BLUE, 0.35)
    ankit(ctx, 310, MAN_Y, 0.88, 0.5, pose="phone", mood="sad")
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
    big("KAL PAR", 205, 110, (1.0, 1.0, 1.0), 15)
    big("TAALNA?", 350, 175, GOLD_A, 22)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 5", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)


if __name__ == "__main__":
    run(__file__)
