"""28 Din, 28 Geeta Niyam - Day 9: Ahankar se Vinamrata (~24s, 5 scenes, seamless loop).

  1. din9      - Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, radiant Shri Krishna
  2. ghuroor   - Dim room: Ankit boasting with a golden trophy while friend/elder stands hurt behind him, Krishna watching
  3. niyam     - Indigo-gold divine space: Shri Krishna with spinning Sudarshan Chakra & glowing lotus aura
  4. vinamrata - Warm sunlit room: Ankit in namaste apologizing beside home altar, elder smiling, Shri Krishna blessing
  5. loop      - Radiant Shri Krishna Abhaya darshan with Ankit in namaste, cross-fading seamlessly into Scene 1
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
from core.devta import ell, group, ink, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET, home_altar, kanha_light, papa, room_bg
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
)
from kathas.geeta_niyam_02_chinta import ankit_day2, open_geeta_prop
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge, karm_chakra_prop
from longform.mahabharat_3_shrap import adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 9 AHANKAR SE VINAMRATA"
OUTPUTS = {"edge": "geeta_niyam_09_ahankar_short.mp4", "files": "geeta_niyam_09_ahankar_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 92
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22
MAX_GAP = 0.25
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 16.4 (dambho darpo 'bhimanas cha: arrogance, pride, and harshness are traits to overcome).",
    "Bhagavad Gita 13.8 (amanitvam adambhitvam: humility and freedom from pride are true knowledge).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din9",
        "text": "",
        "visual": "Golden dawn room: open Bhagavad Gita, Ankit in namaste, radiant Shri Krishna",
        "vo": [
            ("build", [("घमंड में अंधे होने वालो,", "GHAMAND MEIN ANDHE HONE WALO,"),
                       ("गीता का नौवां नियम सुनो।", "GEETA KA NAUVAN NIYAM SUNO.")], 0.04),
        ],
    },
    {
        "key": "ghuroor",
        "text": "",
        "visual": "Dim room: Ankit boasting with a golden trophy while elder stands hurt behind him, Krishna watching",
        "vo": [
            ("tell", [("थोड़ी सी कामयाबी मिली,", "THODI SI KAMYABI MILI,"),
                      ("तो अंकित घमंड में आया,", "TO ANKIT GHAMAND MEIN AAYA,"),
                      ("और सबसे दूर हो गया।", "AUR SABSE DOOR HO GAYA.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Indigo-gold divine space: Shri Krishna with spinning Sudarshan Chakra and glowing lotus aura",
        "vo": [
            ("awe", [("तभी श्री कृष्ण ने कहा,", "TABHI SHRI KRISHNA NE KAHA,"),
                     ("अहंकार इंसान को गिराता है,", "AHANKAR INSAAN KO GIRATA HAI,"),
                     ("विनम्रता ही असली ताकत है।", "VINAMRATA HI ASLI TAAQAT HAI.")], 0.04),
        ],
    },
    {
        "key": "vinamrata",
        "text": "",
        "visual": "Warm sunlit room: Ankit in namaste beside home altar, elder smiling, Shri Krishna blessing",
        "vo": [
            ("awe", [("अंकित ने आज घमंड छोड़ा,", "ANKIT NE AAJ GHAMAND CHHODA,"),
                     ("और सबको गले लगाया,", "AUR SABKO GALE LAGAYA,"),
                     ("तो सब फिर जुड़ गए।", "TO SAB PHIR JUD GAYE.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan with Ankit in namaste; seamless loop into Scene 1",
        "vo": [
            ("punch", [("जो आज अहंकार छोड़ेगा,", "JO AAJ AHANKAR CHHODEGA,"),
                       ("वो कमेंट में राधे राधे लिखे,", "WO COMMENT MEIN RADHE RADHE LIKHE,"),
                       ("और याद रखे कि", "AUR YAAD RAKHE KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "GHAMAND": hexc("#FF8A80"), "AHANKAR": hexc("#FF8A80"),
    "GEETA": GOLD_A, "NAUVAN": SAFF, "NIYAM": GOLD_A,
    "KRISHNA": hexc("#82C4FF"), "VINAMRATA": hexc("#69F0AE"),
    "VINAMRA": hexc("#69F0AE"), "TAAQAT": GOLD_A,
    "RADHE": GOLD_A, "KAMYABI": GOLD_A,
})


def _lotus_glow(ctx, cx, cy, r, t, a=0.75):
    """Soft golden lotus petal halo behind sacred dialogue."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(math.sin(t * 0.6) * 0.05)
    for i in range(8):
        ctx.save()
        ctx.rotate(i * math.tau / 8)
        g = cairo.LinearGradient(0, -r * 0.2, 0, -r)
        g.add_color_stop_rgba(0, 1.0, 0.88, 0.45, a * 0.55)
        g.add_color_stop_rgba(1, 1.0, 0.72, 0.25, 0.0)
        ctx.set_source(g)
        ell(ctx, 0, -r * 0.55, r * 0.16, r * 0.42)
        ctx.fill()
        ctx.restore()
    ctx.restore()


def _trophy_prop(ctx, x, y, t, s=1.0):
    """Golden trophy cup symbolizing pride in achievement."""
    ctx.save()
    ctx.translate(x, y + math.sin(t * 2.5) * 4)
    ctx.scale(s, s)
    glow(ctx, 0, -40, 85, GOLD_A, 0.35)
    # Pedestal
    rrect(ctx, -32, 16, 64, 22, 6)
    ink(ctx, hexc("#4E342E"))
    rrect(ctx, -20, 0, 40, 18, 4)
    ink(ctx, GOLD_A)
    # Cup body
    smooth(ctx, [(-44, -70), (44, -70), (26, -6), (-26, -6)])
    ink(ctx, GOLD_A)
    # Handles
    for side in (-1, 1):
        ctx.move_to(side * 42, -62)
        ctx.curve_to(side * 68, -62, side * 68, -24, side * 32, -24)
        ctx.set_line_width(6)
        rgba(ctx, GOLD_A)
        ctx.stroke()
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Din9(Cued):
    def beats(self, d):
        return {"n": self.cue("NAUVAN", d * 0.60)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["n"], "ghanti")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.10)
        home_altar(ctx, 145, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 420, 520, t, a=0.78)
        _rim_edge(ctx, 395, 740, 290, GOLD_A, 0.30)
        _contact_shadow(ctx, 395, FEET, rx=105, a=0.38)
        _contact_shadow(ctx, 795, FEET, rx=90, a=0.42)
        adult_krishna(ctx, 395, MAN_Y - 80, 0.80, t, pose="bless", face="sundar")
        ankit_day2(ctx, 795, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        open_geeta_prop(ctx, 585, FEET - 170, t, s=1.02)
        _film_grain(ctx, t)


class Ghuroor(Cued):
    def beats(self, d):
        return {"g": self.cue("GHAMAND", d * 0.45), "d": self.cue("DOOR", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "tick"), (b["g"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["d"]) / 0.6)
        room_bg(ctx, t, night=0.74)
        home_altar(ctx, 110, FEET - 120, t, lit=0.45)
        _rim_edge(ctx, 790, 740, 250, hexc("#FF8A80"), 0.24)
        _contact_shadow(ctx, 310 - 35 * u, FEET, rx=80, a=0.35)
        _contact_shadow(ctx, 790, FEET, rx=95, a=0.45)
        krishna_a(ctx, 540, MAN_Y - 120, 0.72, t, pose="bless", a=0.34)
        papa(ctx, 310 - 35 * u, FEET - 10, 0.72, t, pose="stand", mood="sad")
        ankit_day2(ctx, 790, MAN_Y - 75, MAN_S, t, pose="stand", mood="happy", flip=True)
        _trophy_prop(ctx, 645, FEET - 230, t, s=0.95)
        glow(ctx, 780, 790, 130, hexc("#FF6E6E"), 0.16 + 0.16 * clamp((t - b["g"]) / 0.4))
        _film_grain(ctx, t)


class Niyam(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.28), "v": self.cue("VINAMRATA", d * 0.74)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["k"], "shimmer"), (b["v"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["k"]) / 0.85)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#0E1434"), (0.55, "#252054"), (1.0, "#46322E")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        karm_chakra_prop(ctx, 360, 560, 250, t, a=lerp(0.35, 0.90, u))
        _lotus_glow(ctx, 360, 620, 260, t, a=lerp(0.25, 0.75, u))
        kanha_light(ctx, 360, 520, t, a=0.88)
        _rim_edge(ctx, 360, 740, 310, hexc("#82C4FF"), 0.32)
        _contact_shadow(ctx, 360, FEET, rx=105, a=0.42)
        _contact_shadow(ctx, 760, FEET, rx=90, a=0.42)
        adult_krishna(ctx, 360, MAN_Y - 80, 0.82, t, pose="bless", face="sundar")
        ankit_day2(ctx, 760, MAN_Y - 75, MAN_S, t, pose="namaste", mood="calm")
        sparkle_burst(ctx, 360, 560, u, n=14, r=240)
        _film_grain(ctx, t)


class Vinamrata(Cued):
    def beats(self, d):
        return {"j": self.cue("JUD", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["j"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        su = clamp((t - b["j"]) / 0.75)
        room_bg(ctx, t, night=0.05)
        home_altar(ctx, 110, FEET - 120, t, lit=0.98)
        kanha_light(ctx, 560, 500, t, a=0.68)
        _rim_edge(ctx, 560, 720, 300, GOLD_A, 0.28)
        _contact_shadow(ctx, 320, FEET, rx=85, a=0.38)
        _contact_shadow(ctx, 790, FEET, rx=95, a=0.42)
        krishna_a(ctx, 560, MAN_Y - 120, 0.76, t, pose="bless", a=0.58)
        papa(ctx, 320, FEET - 10, 0.72, t, pose="bless", mood="happy")
        ankit_day2(ctx, 790, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm", flip=True)
        dawn_wash(ctx, 1.0 - su if su > 0 else 0.0, GOLD_A, 0.20)
        sparkle_burst(ctx, 560, 620, su, n=16, r=270)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"r": self.cue("RADHE", d * 0.48)}

    def events(self, d):
        return [(self.beats(d)["r"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        room_bg(ctx, t, night=0.0)
        home_altar(ctx, 145, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 420, 520, t, a=0.92)
        _rim_edge(ctx, 395, 740, 300, GOLD_A, 0.34)
        _contact_shadow(ctx, 395, FEET, rx=105, a=0.40)
        _contact_shadow(ctx, 795, FEET, rx=90, a=0.42)
        adult_krishna(ctx, 395, MAN_Y - 80, 0.80, t, pose="bless", face="sundar")
        ankit_day2(ctx, 795, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        open_geeta_prop(ctx, 595, FEET - 170, t, s=1.02)
        sparkle_burst(ctx, 395, 560, clamp((t - b["r"]) / 0.7), n=12, r=240)
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Din9().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din9, Ghuroor, Niyam, Vinamrata, Loop]
SCENE_CLASSES = {"din9": Din9, "ghuroor": Ghuroor, "niyam": Niyam, "vinamrata": Vinamrata, "loop": Loop}

UPLOAD = {
    "titles": [
        "Ghamand Mein Andhe Hone Walo... Ye Geeta Niyam Suno | 28 Din 28 Geeta Niyam Day 9 #shorts",
        "Day 9: Ahankar Insaan Ko Kaise Girata Hai? | Geeta Niyam #shorts",
        "Kamyabi Ke Baad Ghamand Aa Gaya? Ye Geeta Niyam Badal Dega | Day 9 #shorts",
    ],
    "thumb_text": "DAY 9: VINAMRATA",
    "queries": ["ahankar geeta gyan", "ghamand kaise chhode krishna", "28 din 28 geeta niyam"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 9. Jab thodi si kamyabi milti hai, to insaan ahankar mein aa jaata hai "
        "aur apnon ko neeche dikhane lagta hai. Bhagavad Gita (13.8, 16.4) kehti hai ki ahankar insaan ko girata hai, "
        "aur vinamrata hi asli taaqat hai.\n\n"
        "Aaj ka niyam: apne kaam ya jeet par ghamand na karein aur sabse prem se milein. Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #Ahankar #Vinamrata #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "ahankar kaise chhode",
        "vinamrata krishna", "krishna motivation", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 9 haajiri: aaj kisi par ghamand nahi, balki sabse vinamrata se baat karni hai! 🙏 "
        "Comment mein 'Radhe Radhe' likhkar sankalp lo!"
    ),
}


def thumbnail(ctx):
    room_bg(ctx, 0.5, night=0.45)
    glow(ctx, 300, 520, 380, PHONE_BLUE, 0.28)
    _contact_shadow(ctx, 310, FEET, rx=100, a=0.45)
    _contact_shadow(ctx, 760, FEET, rx=110, a=0.40)
    ankit_day2(ctx, 310, MAN_Y, 0.86, 0.5, pose="stand", mood="happy")
    _trophy_prop(ctx, 470, FEET - 250, 0.5, s=1.05)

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
    big("AHANKAR KYUN", 205, 118, (1.0, 1.0, 1.0), 15)
    big("GIRATA HAI?", 345, 132, GOLD_A, 20)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True, face="sundar")

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 9", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
