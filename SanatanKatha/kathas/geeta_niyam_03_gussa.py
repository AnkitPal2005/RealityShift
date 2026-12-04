"""28 Din, 28 Geeta Niyam - Day 3: gusse aur chidchidepan par kaabu (~26s, 6 scenes).

  1. din3  - Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna
  2. gussa - Dim room: angry Ankit arguing with friend/colleague with red anger sparks, Krishna watching
  3. niyam - Spiritual navy-gold aura: Ankit stops, closes eyes, takes a deep breath as red sparks fade
  4. dhyan - Ankit in calm namaste meditating on Shri Krishna's golden form for 10 seconds
  5. shant - Warm bright room: calm smiling Ankit talking peacefully with friend, Krishna blessing behind
  6. cta   - Radiant Shri Krishna Abhaya darshan with Ankit in namaste, seamless loop into Scene 1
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
    HAIR_M,
    MAN_S,
    MAN_Y,
    PANT_M,
    SAFF,
    SHIRT_D,
    SHIRT_M,
    SKIN_M,
    _closed_eyes,
    dawn_wash,
    krishna_a,
    terrace_bg,
    tulsi_pot,
)
from kathas.geeta_niyam_02_chinta import open_geeta_prop
from longform.mahabharat_3_shrap import _adult_head, _anat_arm, _anat_leg, _grad_poly, adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 3 GUSSE PAR KAABU"
OUTPUTS = {"edge": "geeta_niyam_03_gussa_short.mp4", "files": "geeta_niyam_03_gussa_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 78
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

RED_ANGER = hexc("#FF5252")
FRIEND_SHIRT = hexc("#5B6C7D")
FRIEND_SHIRT_D = hexc("#3D4B59")

SOURCES = [
    "Bhagavad Gita 2.62-2.63 (krodhad bhavati sammohah: anger clouds judgment; pause and steady the mind).",
    "Bhagavad Gita 16.2 (akrodhah, shanti: freedom from anger and inner peace).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din3",
        "text": "",
        "visual": "Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna",
        "vo": [
            ("build", [("28 दिन 28 गीता नियम का", "28 DIN 28 GEETA NIYAM KA"),
                       ("आज तीसरा दिन है।", "AAJ TEESRA DIN HAI.")], 0.04),
        ],
    },
    {
        "key": "gussa",
        "text": "",
        "visual": "Dim room: angry Ankit arguing with colleague, red anger sparks around head, Krishna watching softly",
        "vo": [
            ("tell", [("अंकित को छोटी-छोटी बातों पर बहुत गुस्सा आता है,", "ANKIT KO CHHOTI-CHHOTI BAATON PAR BAHUT GUSSA AATA HAI,"),
                      ("जिससे उसके रिश्ते खराब हो रहे हैं।", "JISSE USKE RISHTE KHARAB HO RAHE HAIN.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Deep spiritual aura: Ankit stops, closes eyes and takes a deep breath as red anger sparks fade",
        "vo": [
            ("tell", [("आज का गीता नियम है कि,", "AAJ KA GEETA NIYAM HAI KI,"),
                      ("जब भी गुस्सा आए,", "JAB BHI GUSSA AAYE,")], 0.04),
        ],
    },
    {
        "key": "dhyan",
        "text": "",
        "visual": "Ankit in calm namaste with eyes closed meditating on golden Shri Krishna for 10 seconds",
        "vo": [
            ("tell", [("तुरंत जवाब देने की बजाय दस सेकंड चुप रहें,", "TURANT JAWAB DENE KI BAJAY 10 SECOND CHUP RAHEIN,"),
                      ("और मन में श्री कृष्ण का ध्यान करें।", "AUR MANN MEIN SHRI KRISHNA KA DHYAN KAREIN.")], 0.04),
        ],
    },
    {
        "key": "shant",
        "text": "",
        "visual": "Bright warm room: calm smiling Ankit talking peacefully with colleague while Shri Krishna blesses",
        "vo": [
            ("awe", [("अंकित ने आज यही किया,", "ANKIT NE AAJ YAHI KIYA,"),
                     ("तो एक बड़ा झगड़ा होने से बच गया।", "TO EK BADA JHAGDA HONE SE BACH GAYA.")], 0.04),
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
    "28": GOLD_A, "GEETA": GOLD_A, "NIYAM": GOLD_A, "TEESRA": SAFF,
    "GUSSA": RED_ANGER, "RISHTE": RED_ANGER, "KHARAB": RED_ANGER,
    "10": GOLD_A, "SECOND": GOLD_A, "CHUP": hexc("#69F0AE"),
    "KRISHNA": hexc("#82C4FF"), "DHYAN": hexc("#69F0AE"),
    "JHAGDA": RED_ANGER, "BACH": hexc("#69F0AE"), "RADHE": GOLD_A,
})


def man_rig(ctx, x, y, s, t, pose="stand", mood="calm", eyes_closed=False, flip=False, a=1.0,
            shirt_c=SHIRT_M, shirt_d=SHIRT_D):
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        breathe = 3 * math.sin(t * 2.2)
        for sx in (-32, 32):
            _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14,
                      SKIN_M, PANT_M)
        _grad_poly(ctx, [(-86, -700 + breathe), (-36, -724 + breathe), (36, -724 + breathe),
                         (86, -700 + breathe), (60, -435), (-60, -435)],
                   shirt_c, shirt_d, -50, -720, 60, -435, k=0.1)
        line(ctx, [(-22, -724), (0, -692), (22, -724)], hexc("#5B88BD"), 4)
        Ls, Rs = (-86, -688), (86, -688)
        if pose == "argue":
            shake = 8 * math.sin(t * 14.0)
            _anat_arm(ctx, *Ls, -120, -610, -70, -540, SKIN_M, sleeve_col=shirt_c)
            _anat_arm(ctx, *Rs, 130, -650, 210 + shake, -700 + shake, SKIN_M, sleeve_col=shirt_c)
        elif pose == "namaste":
            _anat_arm(ctx, *Ls, -108, -580, -14, -645, SKIN_M, sleeve_col=shirt_c)
            _anat_arm(ctx, *Rs, 108, -580, 14, -645, SKIN_M, sleeve_col=shirt_c)
        elif pose == "defend":
            _anat_arm(ctx, *Ls, -120, -610, -150, -660, SKIN_M, sleeve_col=shirt_c)
            _anat_arm(ctx, *Rs, 110, -565, 95, -455, SKIN_M, sleeve_col=shirt_c)
        else:
            _anat_arm(ctx, *Ls, -114, -565, -98, -455, SKIN_M, sleeve_col=shirt_c)
            _anat_arm(ctx, *Rs, 114, -565, 98, -455, SKIN_M, sleeve_col=shirt_c)
        _adult_head(ctx, t, SKIN_M, HAIR_M, mood=mood)
        if eyes_closed:
            _closed_eyes(ctx)
        ctx.restore()

    group(ctx, a, draw)


def anger_sparks(ctx, x, y, t, a=1.0):
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    for i, ang in enumerate((-0.8, -0.3, 0.3, 0.8)):
        r = 120 + 18 * math.sin(t * 9 + i)
        px, py = r * math.sin(ang), -r * math.cos(ang)
        line(ctx, [(px - 14, py - 10), (px, py - 24), (px + 12, py - 8)], RED_ANGER, 5, a=a)
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Din3(Cued):
    def beats(self, d):
        return {"k": self.cue("TEESRA", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.10)
        home_altar(ctx, 175, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 430, 540, t, a=0.72)
        krishna_a(ctx, 410, MAN_Y - 120, 0.80, t, pose="bless", a=0.52)
        man_rig(ctx, 790, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        open_geeta_prop(ctx, 450, FEET - 210, t, s=1.08)


class Gussa(Cued):
    def beats(self, d):
        return {"g": self.cue("GUSSA", d * 0.45)}

    def events(self, d):
        return [(0.05, "zap"), (self.beats(d)["g"], "thud")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.72)
        home_altar(ctx, 165, FEET - 120, t, lit=0.55)
        krishna_a(ctx, 210, MAN_Y - 110, 0.74, t, pose="bless", a=0.36)
        man_rig(ctx, 470, MAN_Y - 70, MAN_S, t, pose="argue", mood="angry")
        man_rig(ctx, 820, MAN_Y - 70, MAN_S, t, pose="defend", mood="sad", flip=True,
                shirt_c=FRIEND_SHIRT, shirt_d=FRIEND_SHIRT_D)
        anger_sparks(ctx, 470, 510, t, a=0.95)


class Niyam(Cued):
    def beats(self, d):
        return {"n": self.cue("NIYAM", d * 0.4)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["n"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["n"]) / 1.1)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#121633"), (0.55, "#282654"), (1.0, "#4B3832")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        kanha_light(ctx, 340, 540, t, a=lerp(0.35, 0.90, u))
        krishna_a(ctx, 330, MAN_Y - 80, 0.84, t, pose="bless", a=lerp(0.42, 0.84, u))
        man_rig(ctx, 730, MAN_Y - 60, MAN_S, t, pose="namaste", mood="calm", eyes_closed=True)
        anger_sparks(ctx, 730, 510, t, a=1.0 - ease_in_out(u))


class Dhyan(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.72)}

    def events(self, d):
        return [(self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ku = clamp((t - b["k"]) / 0.8)
        room_bg(ctx, t, night=0.18)
        home_altar(ctx, 165, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 380, 520, t, a=0.75 + 0.2 * ku)
        adult_krishna(ctx, 360, MAN_Y - 80, 0.82, t, pose="bless")
        man_rig(ctx, 740, MAN_Y - 70, MAN_S, t, pose="namaste", mood="calm", eyes_closed=True)
        sparkle_burst(ctx, 360, 580, ku, n=14, r=240)


class Shant(Cued):
    def beats(self, d):
        return {"b": self.cue("BACH", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["b"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        terrace_bg(ctx, t, ease_in_out(clamp(t / max(0.6, b["b"]))))
        tulsi_pot(ctx, 145, FEET + 20, t)
        krishna_a(ctx, 250, MAN_Y - 90, 0.76, t, pose="bless", a=0.72)
        man_rig(ctx, 560, MAN_Y - 70, MAN_S, t, pose="namaste", mood="calm")
        man_rig(ctx, 840, MAN_Y - 70, MAN_S, t, pose="stand", mood="calm", flip=True,
                shirt_c=FRIEND_SHIRT, shirt_d=FRIEND_SHIRT_D)
        su = clamp((t - b["b"]) / 0.8)
        dawn_wash(ctx, 1.0 - su if su > 0 else 0.0, GOLD_A, 0.2)
        sparkle_burst(ctx, 560, 560, su, n=14, r=240)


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
        man_rig(ctx, 770, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        sparkle_burst(ctx, 380, 580, clamp((t - b["r"]) / 0.8), n=12, r=240)
        if t > d - 0.45:
            u = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Din3().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din3, Gussa, Niyam, Dhyan, Shant, Cta]
SCENE_CLASSES = {"din3": Din3, "gussa": Gussa, "niyam": Niyam, "dhyan": Dhyan, "shant": Shant, "cta": Cta}

UPLOAD = {
    "titles": [
        "Baat-Baat Par Gussa Aata Hai? Geeta Ka Teesra Niyam | 28 Din 28 Geeta Niyam Day 3 #shorts",
        "Day 3: Gusse Par Kaabu Kaise Payein | 10 Second Geeta Niyam #shorts",
        "Gussa Aane Par Turant Kya Karein? Shri Krishna Ka Geeta Niyam #shorts",
    ],
    "thumb_text": "DAY 3: GUSSA CONTROL",
    "queries": ["gussa control kaise kare", "geeta gyan anger management", "krishna motivation shorts"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 3. Ankit ki tarah kya aapko bhi chhoti-chhoti baaton par gussa aata hai? "
        "Aaj ka Geeta niyam: jab bhi gussa aaye, turant jawab dene ki bajay 10 second chup rahein aur mann mein "
        "Shri Krishna ka dhyan karein.\n\n"
        "Bhagavad Gita (2.63) kehti hai - krodh se buddhi bhrasht hoti hai. Ankit ek kalpanik kirdaar hai, "
        "niyam aap aaj se shuru kar sakte ho.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein. Kal milte hain Day 4 ke saath.\n\n"
        "#Shorts #GeetaGyan #AngerManagement #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "gussa control kaise kare", "anger management hindi",
        "krishna motivation", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 3 haajiri: aaj se jab bhi gussa aaye, 10 second chup rehkar Kanha ji ko yaad karenge — kaun kaun "
        "saath hai? 'Radhe Radhe' likhkar haajiri lagao!"
    ),
}


def thumbnail(ctx):
    room_bg(ctx, 0.5, night=0.45)
    glow(ctx, 300, 500, 380, hexc("#FF8A80"), 0.35)
    man_rig(ctx, 310, MAN_Y, 0.88, 0.5, pose="argue", mood="angry")
    anger_sparks(ctx, 310, 480, 0.5, a=0.95)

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
    big("BAAT-BAAT PAR", 205, 100, (1.0, 1.0, 1.0), 15)
    big("GUSSA?", 350, 185, GOLD_A, 22)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 3", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)


if __name__ == "__main__":
    run(__file__)
