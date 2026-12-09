"""28 Din, 28 Geeta Niyam - Day 8: Mata-Pita ka samman aur meethi vaani (~24s, 5 scenes, seamless loop).

  1. din8    - Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, radiant Shri Krishna
  2. berukhi - Dim room: Ankit irritated on phone while Mata-Pita stand hurt behind him, Shri Krishna watching
  3. niyam   - Divine indigo-gold reveal: Shri Krishna (sundar) with spinning Sudarshan Chakra & glowing lotus aura
  4. samman  - Warm sunlit room: Ankit in namaste before smiling Mata-Pita beside home altar, Shri Krishna blessing
  5. loop    - Radiant Shri Krishna Abhaya darshan with Ankit in namaste, cross-fading seamlessly into Scene 1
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
from kathas.maa_kangan import maa
from longform.mahabharat_3_shrap import adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 8 MATA PITA KA SAMMAN"
OUTPUTS = {"edge": "geeta_niyam_08_samman_short.mp4", "files": "geeta_niyam_08_samman_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 86
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22
MAX_GAP = 0.25
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 17.14 (deva-dvija-guru-prajna-pujanam: reverence for the Divine, elders, and parents is bodily austerity).",
    "Bhagavad Gita 17.15 (anudvega-karam vakyam satyam priya-hitam cha yat: gentle, truthful, and soothing speech is austerity of speech).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din8",
        "text": "",
        "visual": "Golden dawn room: open Bhagavad Gita, Ankit in namaste, radiant Shri Krishna (sundar)",
        "vo": [
            ("build", [("माता पिता की बात टालने वालो,", "MATA PITA KI BAAT TAALNE WALO,"),
                       ("गीता का आठवां नियम सुनो।", "GEETA KA AATHVA NIYAM SUNO.")], 0.04),
        ],
    },
    {
        "key": "berukhi",
        "text": "",
        "visual": "Dim room: Ankit irritated on phone while Mata-Pita stand hurt behind him, Shri Krishna watching",
        "vo": [
            ("tell", [("अंकित बाहर सबसे हंसकर बात करता,", "ANKIT BAHAR SABSE HANSKAR BAAT KARTA,"),
                      ("पर घर में माता पिता से,", "PAR GHAR MEIN MATA PITA SE,"),
                      ("चिढ़कर बोलता था।", "CHIDHKAR BOLTA THA.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Indigo-gold divine space: Shri Krishna with spinning Sudarshan Chakra & glowing Dharma wheel",
        "vo": [
            ("awe", [("तभी श्री कृष्ण ने कहा कि,", "TABHI SHRI KRISHNA NE KAHA KI,"),
                     ("बड़ों का सम्मान और मीठी वाणी,", "BADON KA SAMMAN AUR MEETHI VAANI,"),
                     ("ही सच्ची पूजा है।", "HI SACHCHI POOJA HAI.")], 0.04),
        ],
    },
    {
        "key": "samman",
        "text": "",
        "visual": "Warm sunlit room: Ankit in namaste before smiling Mata-Pita beside home altar, Shri Krishna blessing",
        "vo": [
            ("awe", [("अंकित ने आज माता पिता के पास,", "ANKIT NE AAJ MATA PITA KE PAAS,"),
                     ("बैठकर बात की,", "BAITHKAR BAAT KI,"),
                     ("तो घर में फिर से शांति आ गई।", "TO GHAR MEIN PHIR SE SHANTI AA GAYI.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan with Ankit in namaste; seamless loop into Scene 1",
        "vo": [
            ("punch", [("जो आज माता पिता को सम्मान देगा,", "JO AAJ MATA PITA KO SAMMAN DEGA,"),
                       ("वो राधे राधे लिखे,", "WO RADHE RADHE LIKHE,"),
                       ("और याद रखे कि", "AUR YAAD RAKHE KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "MATA": GOLD_A, "PITA": GOLD_A,
    "GEETA": GOLD_A, "AATHVA": SAFF, "NIYAM": GOLD_A,
    "CHIDHKAR": hexc("#FF8A80"),
    "KRISHNA": hexc("#82C4FF"), "SAMMAN": hexc("#69F0AE"),
    "MEETHI": GOLD_A, "POOJA": GOLD_A,
    "SHANTI": hexc("#69F0AE"), "RADHE": GOLD_A,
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


# =============================================================================
# Scenes
# =============================================================================
class Din8(Cued):
    def beats(self, d):
        return {"a": self.cue("AATHVA", d * 0.60)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["a"], "ghanti")]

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


class Berukhi(Cued):
    def beats(self, d):
        return {"c": self.cue("CHIDHKAR", d * 0.68)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        room_bg(ctx, t, night=0.76)
        home_altar(ctx, 110, FEET - 120, t, lit=0.45)
        _rim_edge(ctx, 835, 760, 240, PHONE_BLUE, 0.25)
        _contact_shadow(ctx, 290, FEET, rx=80, a=0.35)
        _contact_shadow(ctx, 445, FEET, rx=80, a=0.35)
        _contact_shadow(ctx, 835, FEET, rx=95, a=0.45)
        krishna_a(ctx, 635, MAN_Y - 120, 0.72, t, pose="bless", a=0.34)
        papa(ctx, 290, FEET - 10, 0.72, t, pose="stand", mood="sad")
        maa(ctx, 445, FEET - 10, 0.70, t, pose="stand", mood="sad")
        ankit(ctx, 835, MAN_Y - 70, MAN_S, t, pose="phone", mood="sad", flip=True)
        glow(ctx, 785, 820, 120, hexc("#FF6E6E"), 0.18 + 0.14 * clamp((t - b["c"]) / 0.4))
        _film_grain(ctx, t)


class Niyam(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.30), "p": self.cue("POOJA", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["k"], "shimmer"), (b["p"], "ghanti")]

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


class Samman(Cued):
    def beats(self, d):
        return {"s": self.cue("SHANTI", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["s"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        su = clamp((t - b["s"]) / 0.75)
        room_bg(ctx, t, night=0.05)
        home_altar(ctx, 110, FEET - 120, t, lit=0.98)
        kanha_light(ctx, 625, 500, t, a=0.65)
        _rim_edge(ctx, 625, 720, 300, GOLD_A, 0.28)
        _contact_shadow(ctx, 290, FEET, rx=80, a=0.38)
        _contact_shadow(ctx, 445, FEET, rx=80, a=0.38)
        _contact_shadow(ctx, 825, FEET, rx=95, a=0.42)
        krishna_a(ctx, 630, MAN_Y - 120, 0.76, t, pose="bless", a=0.55)
        papa(ctx, 290, FEET - 10, 0.72, t, pose="bless", mood="happy")
        maa(ctx, 445, FEET - 10, 0.70, t, pose="bless", mood="happy")
        ankit_day2(ctx, 825, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm", flip=True)
        dawn_wash(ctx, 1.0 - su if su > 0 else 0.0, GOLD_A, 0.20)
        sparkle_burst(ctx, 625, 620, su, n=16, r=270)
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
            Din8().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din8, Berukhi, Niyam, Samman, Loop]
SCENE_CLASSES = {"din8": Din8, "berukhi": Berukhi, "niyam": Niyam, "samman": Samman, "loop": Loop}

UPLOAD = {
    "titles": [
        "Maa-Baap Ki Baat Taalne Walo... Ye Geeta Niyam Suno | 28 Din 28 Geeta Niyam Day 8 #shorts",
        "Day 8: Mata-Pita Ka Samman Kyun Zaroori Hai? | Geeta Niyam #shorts",
        "Ghar Mein Chidhkar Bolte Ho? Ye Geeta Niyam Badal Dega | Day 8 #shorts",
    ],
    "thumb_text": "DAY 8: SAMMAN",
    "queries": ["mata pita ka samman geeta", "parents respect krishna motivation", "28 din 28 geeta niyam"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 8. Kya aap bhi bahar sabse hanskar baat karte hain, par ghar mein mata-pita par "
        "chidh jaate hain? Bhagavad Gita (17.14-15) kehti hai ki badon ka samman aur meethi vaani hi sachchi pooja hai.\n\n"
        "Aaj ka niyam: apne mata-pita ke paas baithkar prem se baat karein. Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #MataPita #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "mata pita ka samman",
        "parents respect krishna", "krishna motivation", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 8 haajiri: aaj apne Mata-Pita ke paas baithkar unse prem se baat zaroor karna! 🙏 "
        "Comment mein 'Radhe Radhe' likhkar sankalp lo!"
    ),
}


def thumbnail(ctx):
    room_bg(ctx, 0.5, night=0.45)
    glow(ctx, 300, 520, 380, PHONE_BLUE, 0.28)
    _contact_shadow(ctx, 290, FEET, rx=100, a=0.45)
    _contact_shadow(ctx, 760, FEET, rx=110, a=0.40)
    ankit(ctx, 310, MAN_Y, 0.86, 0.5, pose="phone", mood="sad")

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
    big("MAA-BAAP SE", 205, 118, (1.0, 1.0, 1.0), 15)
    big("CHIDHTE HO?", 345, 132, GOLD_A, 20)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True, face="sundar")

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 8", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
