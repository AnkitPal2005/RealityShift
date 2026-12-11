"""28 Din, 28 Geeta Niyam - Day 10: Jab Sab Saath Chhod Dein (~24s, 6 scenes, fresh outdoor/temple visual).

  1. din10  - Golden dawn temple courtyard: stone shikhar, saffron flag, open Gita, Ankit & Shri Krishna
  2. akela  - Rainy evening streetlamp: silhouettes walking away, Ankit standing alone in falling rain
  3. pukaar - Night temple steps in rain: glowing diya, Ankit praying in desperation, golden light emerging
  4. niyam  - Shimmering Yamuna ghat twilight: lotus glow, radiant Shri Krishna speaking the Gita promise
  5. himmat - Golden sunrise path: clouds parting, confident Ankit walking forward beside Shri Krishna
  6. loop   - Temple courtyard darshan: Ankit in namaste & Shri Krishna blessing, seamless loop into Scene 1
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

from kathas.daadi_morpankh import FEET, kanha_light
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, MAN_S, MAN_Y, PHONE_BLUE, SAFF, ankit, dawn_wash
from kathas.geeta_niyam_02_chinta import ankit_day2, open_geeta_prop
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from kathas.geeta_niyam_09_ahankar import _lotus_glow
from longform.mahabharat_3_shrap import adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 10 JAB SAB SAATH CHHOD DEIN"
OUTPUTS = {"edge": "geeta_niyam_10_akela_short.mp4", "files": "geeta_niyam_10_akela_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 86
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22
MAX_GAP = 0.25
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 9.22 (yogakshemam vahamy aham: I personally carry what My devotee lacks and preserve what they have).",
    "Bhagavad Gita 18.66 (aham tvam sarva-papebhyo mokshayishyami ma shuchah: do not despair, I am with you).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din10",
        "text": "",
        "visual": "Golden dawn temple courtyard: stone shikhar with saffron flag, open Gita, Ankit & Shri Krishna",
        "vo": [
            ("build", [("जब सब साथ छोड़ दें,", "JAB SAB SAATH CHHOD DEIN,"),
                       ("तो गीता का दसवां नियम सुनें।", "TO GEETA KA DASVAN NIYAM SUNEIN.")], 0.04),
        ],
    },
    {
        "key": "akela",
        "text": "",
        "visual": "Rainy evening streetlamp: silhouettes walking away while Ankit stands alone in rain",
        "vo": [
            ("tell", [("मुसीबत आई तो सब भाग गए,", "MUSIBAT AAYI TO SAB BHAAG GAYE,"),
                      ("और अंकित अकेला रह गया।", "AUR ANKIT AKELA REH GAYA.")], 0.04),
        ],
    },
    {
        "key": "pukaar",
        "text": "",
        "visual": "Night temple steps in rain: glowing diya at sanctum door, Ankit praying to Shri Krishna",
        "vo": [
            ("tell", [("थककर वो मंदिर पहुंचा,", "THAKKAR WO MANDIR PAHUCHA,"),
                      ("और कान्हा को पुकारा।", "AUR KANHA KO PUKARA.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Shimmering Yamuna ghat twilight: lotus glow, radiant Shri Krishna promising never to leave",
        "vo": [
            ("awe", [("तभी श्री कृष्ण बोले,", "TABHI SHRI KRISHNA BOLE,"),
                     ("जो भरोसा रखेगा,", "JO BHAROSA RAKHEGA,"),
                     ("मैं उसका साथ नहीं छोडूंगा।", "MAIN USKA SAATH NAHI CHHODUNGA.")], 0.04),
        ],
    },
    {
        "key": "himmat",
        "text": "",
        "visual": "Golden sunrise path: clouds parting, confident Ankit walking forward beside Shri Krishna",
        "vo": [
            ("awe", [("अंकित ने कदम बढ़ाया,", "ANKIT NE KADAM BADHAYA,"),
                     ("तो नई हिम्मत जाग उठी।", "TO NAYI HIMMAT JAAG UTHI.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Temple courtyard darshan: Ankit in namaste & Shri Krishna blessing; seamless loop into Scene 1",
        "vo": [
            ("punch", [("जो कान्हा पर भरोसा करता है,", "JO KANHA PAR BHAROSA KARTA HAI,"),
                       ("वो राधे राधे लिखे,", "WO RADHE RADHE LIKHE,"),
                       ("और याद रखे कि", "AUR YAAD RAKHE KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "SAATH": hexc("#69F0AE"), "CHHOD": hexc("#FF8A80"),
    "GEETA": GOLD_A, "DASVAN": SAFF, "NIYAM": GOLD_A,
    "AKELA": hexc("#FF8A80"), "MANDIR": GOLD_A, "KANHA": hexc("#82C4FF"),
    "KRISHNA": hexc("#82C4FF"), "BHAROSA": GOLD_A,
    "HIMMAT": hexc("#69F0AE"), "RADHE": GOLD_A,
})


def _temple_courtyard_bg(ctx, t):
    """Golden dawn sky + distant temple shikhar with saffron flag + stone courtyard."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#1A254B"), (0.38, "#6A4C72"), (0.72, "#E89954"), (1.0, "#3D2B24")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Rising sun glow
    glow(ctx, 540, 520, 340, GOLD_A, 0.35)
    ctx.set_source_rgba(1.0, 0.88, 0.55, 0.85)
    ctx.arc(540, 520, 72, 0, math.tau)
    ctx.fill()

    # Temple shikhar silhouette in background
    ctx.set_source_rgb(*hexc("#4A2E20"))
    smooth(ctx, [(110, 1020), (145, 760), (220, 560), (295, 760), (330, 1020)], k=0.1)
    ctx.fill()
    # Kalash & saffron flag
    ctx.set_source_rgb(*GOLD_A)
    ctx.arc(220, 545, 14, 0, math.tau)
    ctx.fill()
    ctx.set_line_width(4)
    ctx.move_to(220, 535)
    ctx.line_to(220, 470)
    ctx.stroke()
    wave = math.sin(t * 4.5) * 6
    ctx.set_source_rgb(*SAFF)
    ctx.move_to(220, 472)
    ctx.line_to(285, 488 + wave)
    ctx.line_to(220, 505)
    ctx.close_path()
    ctx.fill()

    # Stone courtyard floor
    ctx.set_source_rgb(*hexc("#5C4332"))
    ctx.rectangle(-80, FEET - 35, W + 160, H - FEET + 120)
    ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.18)
    ctx.set_line_width(3)
    for y in range(FEET - 5, H, 55):
        ctx.move_to(-80, y)
        ctx.line_to(W + 160, y)
    ctx.stroke()


def _rainy_street_bg(ctx, t):
    """Moody rainy evening street with glowing streetlamp & wet reflections."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0A101E"), (0.55, "#18243D"), (1.0, "#0E131F")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Streetlamp on left
    ctx.set_source_rgb(*hexc("#263042"))
    ctx.rectangle(160, 460, 14, FEET - 460)
    ctx.fill()
    glow(ctx, 167, 455, 220, GOLD_A, 0.40)
    ctx.set_source_rgba(1.0, 0.90, 0.55, 0.95)
    ctx.arc(167, 455, 22, 0, math.tau)
    ctx.fill()

    # Wet street pavement
    ctx.set_source_rgb(*hexc("#131A29"))
    ctx.rectangle(-80, FEET - 30, W + 160, H - FEET + 110)
    ctx.fill()

    # Falling rain streaks
    ctx.set_source_rgba(0.68, 0.84, 1.0, 0.32)
    ctx.set_line_width(2.5)
    for i in range(42):
        rx = (i * 83 + t * 110) % (W + 120) - 40
        ry = (i * 127 + t * 760) % H
        ctx.move_to(rx, ry)
        ctx.line_to(rx - 10, ry + 36)
    ctx.stroke()


def _temple_steps_bg(ctx, t):
    """Night stone temple steps with glowing sanctum arch and diya."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0F1426"), (0.55, "#232544"), (1.0, "#1E1618")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Stone temple archway on right
    ctx.set_source_rgb(*hexc("#3B2B23"))
    ctx.rectangle(580, 460, 360, FEET - 460)
    ctx.fill()
    glow(ctx, 760, 680, 280, GOLD_A, 0.45)
    ctx.set_source_rgba(1.0, 0.82, 0.42, 0.28)
    ctx.arc(760, 720, 140, math.pi, 0)
    ctx.line_to(900, FEET - 20)
    ctx.line_to(620, FEET - 20)
    ctx.close_path()
    ctx.fill()

    # Stone steps at bottom
    for i in range(4):
        ctx.set_source_rgb(*hexc("#382D28" if i % 2 == 0 else "#2E2420"))
        ctx.rectangle(-80, FEET - 35 + i * 42, W + 160, 44)
        ctx.fill()

    # Gentle rain
    ctx.set_source_rgba(0.68, 0.84, 1.0, 0.24)
    ctx.set_line_width(2)
    for i in range(28):
        rx = (i * 97 + t * 90) % (W + 100) - 30
        ry = (i * 139 + t * 720) % H
        ctx.move_to(rx, ry)
        ctx.line_to(rx - 8, ry + 30)
    ctx.stroke()


def _yamuna_ghat_bg(ctx, t):
    """Indigo-gold Yamuna riverfront with shimmering water reflections."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0C1538"), (0.50, "#232B63"), (0.75, "#3E427A"), (1.0, "#101B3B")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Shimmering Yamuna water band
    ctx.set_source_rgb(*hexc("#152A54"))
    ctx.rectangle(-80, 950, W + 160, 210)
    ctx.fill()
    for i in range(12):
        wx = 90 + (i * 92 + math.sin(t * 2 + i) * 18)
        wy = 985 + (i % 4) * 32
        ctx.set_source_rgba(1.0, 0.88, 0.55, 0.32)
        ctx.rectangle(wx, wy, 56, 4)
        ctx.fill()

    # Stone ghat floor
    ctx.set_source_rgb(*hexc("#332C38"))
    ctx.rectangle(-80, FEET - 35, W + 160, H - FEET + 120)
    ctx.fill()


def _sunrise_path_bg(ctx, t):
    """Bright golden sunrise over open path & distant hills."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#1D3B6E"), (0.40, "#E07A48"), (0.75, "#FFD17A"), (1.0, "#5A3D28")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    glow(ctx, 540, 640, 360, GOLD_A, 0.45)
    ctx.set_source_rgb(*hexc("#4D3524"))
    ctx.rectangle(-80, FEET - 35, W + 160, H - FEET + 120)
    ctx.fill()


def _silhouette_walk(ctx, x, y, s, a=0.40):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rgba(ctx, hexc("#0B101C"), a)
    ctx.arc(0, -165, 24, 0, math.tau)
    ctx.fill()
    rrect(ctx, -28, -135, 56, 92, 16)
    ctx.fill()
    rrect(ctx, -24, -48, 18, 52, 7)
    ctx.fill()
    rrect(ctx, 6, -48, 18, 52, 7)
    ctx.fill()
    ctx.restore()


class Din10(Cued):
    def beats(self, d):
        return {"g": self.cue("GEETA", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["g"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _temple_courtyard_bg(ctx, t)
        kanha_light(ctx, 730, 520, t, a=0.88)
        _rim_edge(ctx, 730, 740, 290, GOLD_A, 0.30)
        _contact_shadow(ctx, 320, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 730, FEET, rx=105, a=0.38)
        ankit_day2(ctx, 320, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        adult_krishna(ctx, 730, MAN_Y - 80, 0.78, t, pose="bless", flip=True, face="sundar")
        open_geeta_prop(ctx, 520, FEET - 170, t, s=1.02)
        sparkle_burst(ctx, 520, FEET - 210, clamp((t - b["g"]) / 0.65), n=12, r=210)
        _film_grain(ctx, t)


class Akela(Cued):
    def beats(self, d):
        return {"a": self.cue("AKELA", d * 0.60)}

    def events(self, d):
        return [(0.05, "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _rainy_street_bg(ctx, t)
        walk = clamp(t / max(d, 0.1))
        _silhouette_walk(ctx, 680 + walk * 110, FEET - 5, 0.78, a=0.55 * (1.0 - 0.35 * walk))
        _silhouette_walk(ctx, 790 + walk * 130, FEET - 12, 0.72, a=0.45 * (1.0 - 0.35 * walk))
        _contact_shadow(ctx, 360, FEET, rx=100, a=0.48)
        ankit(ctx, 360, MAN_Y - 75, MAN_S, t, pose="head_down", mood="sad")
        # Gentle distant golden presence watching over Ankit
        kanha_light(ctx, 860, 520, t, a=0.45)
        ctx.save()
        dv.group(ctx, 0.50 + 0.12 * math.sin(t * 2.5), lambda: adult_krishna(
            ctx, 860, MAN_Y - 95, 0.66, t, pose="bless", flip=True, face="sundar"
        ))
        ctx.restore()
        dawn_wash(ctx, clamp((t - b["a"]) / 0.8), PHONE_BLUE, 0.08)
        _film_grain(ctx, t)


class Pukaar(Cued):
    def beats(self, d):
        return {"k": self.cue("KANHA", d * 0.58)}

    def events(self, d):
        return [(self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _temple_steps_bg(ctx, t)
        kanha_light(ctx, 760, 520, t, a=0.85)
        _contact_shadow(ctx, 330, FEET, rx=95, a=0.45)
        _contact_shadow(ctx, 760, FEET, rx=105, a=0.40)
        ankit_day2(ctx, 330, MAN_Y - 80, MAN_S, t, pose="namaste", mood="sad")
        adult_krishna(ctx, 760, MAN_Y - 80, 0.78, t, pose="bless", flip=True, face="sundar")
        sparkle_burst(ctx, 760, 560, clamp((t - b["k"]) / 0.7), n=14, r=240)
        _film_grain(ctx, t)


class Niyam(Cued):
    def beats(self, d):
        return {"b": self.cue("BHAROSA", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _yamuna_ghat_bg(ctx, t)
        _lotus_glow(ctx, 540, 660, 320, t, a=0.72)
        kanha_light(ctx, 540, 520, t, a=0.90)
        _rim_edge(ctx, 540, 730, 320, GOLD_A, 0.38)
        _contact_shadow(ctx, 540, FEET, rx=115, a=0.40)
        adult_krishna(ctx, 540, MAN_Y - 75, 0.82, t, pose="bless", face="sundar")
        sparkle_burst(ctx, 540, 560, clamp((t - b["b"]) / 0.75), n=16, r=270)
        _film_grain(ctx, t)


class Himmat(Cued):
    def beats(self, d):
        return {"h": self.cue("HIMMAT", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["h"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        su = clamp((t - b["h"]) / 0.75)
        _sunrise_path_bg(ctx, t)
        kanha_light(ctx, 740, 520, t, a=0.90)
        _rim_edge(ctx, 740, 740, 290, GOLD_A, 0.34)
        _contact_shadow(ctx, 340, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 740, FEET, rx=105, a=0.40)
        ankit_day2(ctx, 340, MAN_Y - 80, MAN_S, t, pose="stand", mood="happy")
        adult_krishna(ctx, 740, MAN_Y - 80, 0.80, t, pose="bless", flip=True, face="sundar")
        sparkle_burst(ctx, 540, 620, su, n=16, r=260)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"r": self.cue("RADHE", d * 0.48)}

    def events(self, d):
        return [(self.beats(d)["r"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _temple_courtyard_bg(ctx, t)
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
            Din10().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din10, Akela, Pukaar, Niyam, Himmat, Loop]
SCENE_CLASSES = {
    "din10": Din10, "akela": Akela, "pukaar": Pukaar,
    "niyam": Niyam, "himmat": Himmat, "loop": Loop,
}

UPLOAD = {
    "titles": [
        "Jab Sab Saath Chhod Dein To Ye Geeta Niyam Suno | 28 Din 28 Geeta Niyam Day 10 #shorts",
        "Day 10: Akele Pad Jao To Shri Krishna Kya Kehte Hain? | Geeta Niyam #shorts",
        "Musibat Mein Sab Bhaag Gaye? Ye Geeta Niyam Himmat Dega | Day 10 #shorts",
    ],
    "thumb_text": "DAY 10: BHAROSA",
    "queries": ["jab sab saath chhod dein krishna", "geeta gyan akela", "28 din 28 geeta niyam"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 10. Jab musibat aati hai aur sab saath chhod dete hain, tab insaan khud ko "
        "akela samajhta hai. Bhagavad Gita (9.22, 18.66) kehti hai ki jo Shri Krishna par bharosa rakhta hai, "
        "Kanha uska haath kabhi nahi chhodte.\n\n"
        "Aaj ka niyam: nirash na hon, apna karm karein aur Kanha par bharosa rakhein. Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #Krishna #Bharosa #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "jab sab saath chhod dein",
        "krishna bharosa", "krishna motivation", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 10 haajiri: chahe duniya saath chhod de, Kanha humesha saath hain! 🙏 "
        "Comment mein 'Radhe Radhe' likhkar sankalp lo!"
    ),
}


def thumbnail(ctx):
    _rainy_street_bg(ctx, 0.5)
    glow(ctx, 760, 520, 380, GOLD_A, 0.35)
    _contact_shadow(ctx, 310, FEET, rx=100, a=0.45)
    _contact_shadow(ctx, 760, FEET, rx=110, a=0.40)
    ankit(ctx, 310, MAN_Y, 0.86, 0.5, pose="head_down", mood="sad")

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
    big("JAB SAB SAATH", 205, 118, (1.0, 1.0, 1.0), 15)
    big("CHHOD DEIN?", 345, 132, GOLD_A, 20)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True, face="sundar")

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 10", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
