"""Mahabharat Mein Shri Krishna Ne Shastra Kyun Nahi Uthaya? (~24s, 6 scenes, loop).

  1. hook   - Kurukshetra twilight: radiant unarmed Shri Krishna standing calmly before battle flags
  2. chunav - Duryodhan chooses Narayani Sena (army silhouettes) while Arjun chooses unarmed Krishna
  3. karm   - Indigo-gold divine space: Krishna guiding Arjun with Gandiva bow (win by own karma)
  4. pahiya - Dramatic red-gold dusk: Bhishma fires arrows, Krishna charges forward with a chariot wheel!
  5. bhakti - Bhishma in namaste bowing in devotion before radiant Shri Krishna
  6. loop   - Radiant Shri Krishna Abhaya darshan, cross-fading seamlessly into Scene 1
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

from kathas.arjun_rath import arjuna
from kathas.daadi_morpankh import FEET, kanha_light
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, MAN_Y, SAFF, dawn_wash
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from kathas.geeta_niyam_09_ahankar import _lotus_glow
from kathas.ghatotkach_akshauhini import duryodhan, kaurava_mob
from longform.bhishma_pratigya import bhishma_char
from longform.mahabharat_3_shrap import adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "MAHABHARAT MEIN SHRI KRISHNA NE SHASTRA KYUN NAHI UTHAYA"
OUTPUTS = {"edge": "krishna_shastra_pratigya_short.mp4", "files": "krishna_shastra_pratigya_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 104
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.22
MAX_GAP = 0.25
KIKI_PAUSE_MS = 150

SOURCES = [
    "Mahabharata Udyoga Parva 7 (Arjuna chooses unarmed Shri Krishna while Duryodhana chooses the Narayani Sena).",
    "Mahabharata Bhishma Parva 59 & 106 (Shri Krishna lifts a chariot wheel against Bhishma out of love for Arjuna).",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Kurukshetra twilight: radiant unarmed Shri Krishna standing calmly before distant banners",
        "vo": [
            ("build", [("महाभारत में श्री कृष्ण ने,", "MAHABHARAT MEIN SHRI KRISHNA NE,"),
                       ("शस्त्र न उठाने की प्रतिज्ञा क्यों ली थी।", "SHASTRA NA UTHANE KI PRATIGYA KYUN LI THI.")], 0.04),
        ],
    },
    {
        "key": "chunav",
        "text": "",
        "visual": "Duryodhan pointing to army silhouettes on left; Arjun standing beside unarmed Krishna on right",
        "vo": [
            ("tell", [("दुर्योधन ने नारायणी सेना चुनी,", "DURYODHAN NE NARAYANI SENA CHUNI,"),
                      ("पर अर्जुन ने निहत्थे कान्हा को चुना।", "PAR ARJUN NE NIHATTHE KANHA KO CHUNA.")], 0.04),
        ],
    },
    {
        "key": "karm",
        "text": "",
        "visual": "Indigo-gold divine space: Krishna guiding Arjun with Gandiva bow (own karma)",
        "vo": [
            ("awe", [("कान्हा चाहते थे,", "KANHA CHAHTE THE,"),
                     ("कि पांडव अपने कर्म से जीतें।", "KI PANDAV APNE KARM SE JEETEIN.")], 0.04),
        ],
    },
    {
        "key": "pahiya",
        "text": "",
        "visual": "Red-gold Kurukshetra dusk: Bhishma firing arrows, Krishna rushing forward with golden chariot wheel",
        "vo": [
            ("punch", [("पर जब भीष्म के बाण अर्जुन को लगे,", "PAR JAB BHISHMA KE BAAN ARJUN KO LAGE,"),
                       ("तो कान्हा पहिया लेकर दौड़े।", "TO KANHA PAHIYA LEKAR DAUDE.")], 0.04),
        ],
    },
    {
        "key": "bhakti",
        "text": "",
        "visual": "Bhishma bowing in namaste before radiant Shri Krishna",
        "vo": [
            ("awe", [("तब भीष्म समझ गए,", "TAB BHISHMA SAMAJH GAYE,"),
                     ("कि भक्त के लिए प्रभु प्रतिज्ञा भी तोड़ दें।", "KI BHAKT KE LIYE PRABHU PRATIGYA BHI TOD DEIN.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan, seamless loop into Scene 1",
        "vo": [
            ("punch", [("जो कान्हा का भक्त है,", "JO KANHA KA BHAKT HAI,"),
                       ("वो जय श्री कृष्ण लिखे,", "WO JAI SHRI KRISHNA LIKHE,"),
                       ("और जाने कि", "AUR JANE KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "SHASTRA": hexc("#FF8A80"),
    "PRATIGYA": GOLD_A, "DURYODHAN": hexc("#FF8A80"),
    "ARJUN": hexc("#69F0AE"), "KANHA": hexc("#82C4FF"),
    "KARM": GOLD_A, "BHISHMA": hexc("#E0E6F0"),
    "PAHIYA": GOLD_A, "BHAKT": hexc("#69F0AE"),
    "JAI": GOLD_A,
})


def _kurukshetra_bg(ctx, t, dusk=0.0):
    """Layered Kurukshetra battlefield sky, hills, banners and ground."""
    g = cairo.LinearGradient(0, 0, 0, H)
    top = hexc("#12172E") if dusk < 0.5 else hexc("#2A121C")
    mid = hexc("#3A2B4C") if dusk < 0.5 else hexc("#6B2428")
    low = hexc("#8C4B2C") if dusk < 0.5 else hexc("#B85028")
    g.add_color_stop_rgb(0.0, *top)
    g.add_color_stop_rgb(0.55, *mid)
    g.add_color_stop_rgb(1.0, *low)
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Distant sun / moon disc
    glow(ctx, 540, 420, 260, GOLD_A, 0.25)
    ctx.set_source_rgba(1.0, 0.86, 0.48, 0.85)
    ctx.arc(540, 420, 78, 0, math.tau)
    ctx.fill()

    # Distant hills
    for col, y0, amp in (("#1E182B", 920, 42), ("#2D2134", 1010, 32)):
        ctx.set_source_rgb(*hexc(col))
        ctx.move_to(-80, y0)
        for x in range(-80, W + 160, 120):
            ctx.line_to(x, y0 - amp * math.sin(x * 0.008))
        ctx.line_to(W + 160, H)
        ctx.line_to(-80, H)
        ctx.close_path()
        ctx.fill()

    # Battlefield ground
    ctx.set_source_rgb(*hexc("#2A1E19"))
    ctx.rectangle(-80, FEET - 25, W + 160, H - FEET + 100)
    ctx.fill()


def _rath_wheel(ctx, cx, cy, r, t, rot=0.0):
    """Spinning golden wooden chariot wheel raised by Shri Krishna."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(rot + t * 4.5)
    glow(ctx, 0, 0, r * 1.45, GOLD_A, 0.42)
    ctx.set_source_rgb(*hexc("#D4942A"))
    ctx.set_line_width(14)
    ctx.arc(0, 0, r, 0, math.tau)
    ctx.stroke()
    ctx.set_source_rgb(*GOLD_A)
    ctx.set_line_width(5)
    ctx.arc(0, 0, r * 0.86, 0, math.tau)
    ctx.stroke()
    for i in range(8):
        a = i * math.tau / 8
        ctx.move_to(0, 0)
        ctx.line_to(math.cos(a) * r * 0.86, math.sin(a) * r * 0.86)
        ctx.stroke()
    ctx.arc(0, 0, r * 0.18, 0, math.tau)
    ink(ctx, GOLD_A, 4)
    ctx.restore()


def _arrow(ctx, x1, y1, x2, y2):
    ang = math.atan2(y2 - y1, x2 - x1)
    ctx.save()
    ctx.translate(x1, y1)
    ctx.rotate(ang)
    L = math.hypot(x2 - x1, y2 - y1)
    ctx.set_source_rgb(*GOLD_A)
    ctx.set_line_width(5)
    ctx.move_to(0, 0)
    ctx.line_to(L, 0)
    ctx.stroke()
    ctx.move_to(L, 0)
    ctx.line_to(L - 18, -8)
    ctx.line_to(L - 18, 8)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


class Hook(Cued):
    def beats(self, d):
        return {"p": self.cue("PRATIGYA", d * 0.60)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["p"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _kurukshetra_bg(ctx, t, dusk=0.2)
        kanha_light(ctx, 540, 520, t, a=0.88)
        _rim_edge(ctx, 540, 740, 310, GOLD_A, 0.34)
        _contact_shadow(ctx, 540, FEET, rx=115, a=0.42)
        adult_krishna(ctx, 540, MAN_Y - 75, 0.80, t, pose="bless", face="sundar")
        sparkle_burst(ctx, 540, 560, clamp((t - b["p"]) / 0.7), n=14, r=240)
        _film_grain(ctx, t)


class Chunav(Cued):
    def beats(self, d):
        return {"a": self.cue("ARJUN", d * 0.55)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["a"], "shimmer")]

    def draw(self, ctx, t, d):
        _kurukshetra_bg(ctx, t, dusk=0.1)
        kaurava_mob(ctx, 80, 420, FEET - 12, 5, t, s=0.35)
        _contact_shadow(ctx, 240, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 640, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 845, FEET, rx=95, a=0.40)
        duryodhan(ctx, 240, FEET - 10, 0.68, t, pose="point")
        arjuna(ctx, 640, FEET - 10, 0.68, t, pose="stand", flip=True)
        adult_krishna(ctx, 845, MAN_Y - 85, 0.72, t, pose="bless", flip=True, face="sundar")
        _film_grain(ctx, t)


class Karm(Cued):
    def beats(self, d):
        return {"k": self.cue("KARM", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["k"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#0E1434"), (0.55, "#252054"), (1.0, "#46322E")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        _lotus_glow(ctx, 360, 620, 260, t, a=0.68)
        kanha_light(ctx, 360, 520, t, a=0.88)
        _contact_shadow(ctx, 360, FEET, rx=105, a=0.42)
        _contact_shadow(ctx, 760, FEET, rx=105, a=0.42)
        adult_krishna(ctx, 360, MAN_Y - 80, 0.78, t, pose="bless", face="sundar")
        arjuna(ctx, 760, FEET - 10, 0.70, t, pose="bow", flip=True)
        sparkle_burst(ctx, 560, 580, clamp((t - b["k"]) / 0.7), n=12, r=220)
        _film_grain(ctx, t)


class Pahiya(Cued):
    def beats(self, d):
        return {"p": self.cue("PAHIYA", d * 0.58)}

    def events(self, d):
        b = self.beats(d)
        return [(0.15, "arrow"), (b["p"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["p"]) / 0.55)
        shake = math.sin(t * 42) * 8 * math.exp(-max(0.0, t - b["p"]) * 4.0) if t >= b["p"] else 0.0
        ctx.save()
        ctx.translate(shake, 0)
        _kurukshetra_bg(ctx, t, dusk=0.9)
        _contact_shadow(ctx, 250, FEET, rx=105, a=0.45)
        _contact_shadow(ctx, 790 - u * 90, FEET, rx=105, a=0.42)
        bhishma_char(ctx, 250, FEET - 10, 0.72, t, pose="bow", flip=True)
        # Arrows flying from Bhishma toward Krishna/Arjun
        ax = 340 + (t * 520) % 420
        _arrow(ctx, ax, 820, ax + 110, 825)
        _arrow(ctx, ax - 140, 870, ax - 30, 875)
        kx = 790 - u * 90
        adult_krishna(ctx, kx, MAN_Y - 80, 0.78, t, pose="bless", flip=True, face="sundar")
        # Raised spinning chariot wheel!
        _rath_wheel(ctx, kx - 85, 620 - u * 35, 76, t)
        sparkle_burst(ctx, kx - 85, 620 - u * 35, u, n=16, r=240)
        ctx.restore()
        _film_grain(ctx, t)


class Bhakti(Cued):
    def beats(self, d):
        return {"b": self.cue("BHAKT", d * 0.50)}

    def events(self, d):
        return [(self.beats(d)["b"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _kurukshetra_bg(ctx, t, dusk=0.15)
        dawn_wash(ctx, 0.75, GOLD_A, 0.16)
        kanha_light(ctx, 740, 520, t, a=0.92)
        _contact_shadow(ctx, 290, FEET, rx=100, a=0.42)
        _contact_shadow(ctx, 740, FEET, rx=105, a=0.40)
        bhishma_char(ctx, 290, FEET - 10, 0.72, t, pose="namaste", flip=True)
        adult_krishna(ctx, 740, MAN_Y - 80, 0.78, t, pose="bless", flip=True, face="sundar")
        sparkle_burst(ctx, 520, 600, clamp((t - b["b"]) / 0.7), n=14, r=240)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"j": self.cue("JAI", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["j"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _kurukshetra_bg(ctx, t, dusk=0.2)
        kanha_light(ctx, 540, 520, t, a=0.92)
        _rim_edge(ctx, 540, 740, 310, GOLD_A, 0.36)
        _contact_shadow(ctx, 540, FEET, rx=115, a=0.42)
        adult_krishna(ctx, 540, MAN_Y - 75, 0.80, t, pose="bless", face="sundar")
        sparkle_burst(ctx, 540, 560, clamp((t - b["j"]) / 0.7), n=14, r=240)
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Hook, Chunav, Karm, Pahiya, Bhakti, Loop]
SCENE_CLASSES = {"hook": Hook, "chunav": Chunav, "karm": Karm, "pahiya": Pahiya, "bhakti": Bhakti, "loop": Loop}

UPLOAD = {
    "titles": [
        "Mahabharat Mein Shri Krishna Ne Shastra Kyun Nahi Uthaya? #shorts",
        "Bhishma Ke Liye Kanha Ne Pratigya Kyun Todi? | Mahabharat Rahasya #shorts",
        "Arjun Ne Nihatthe Krishna Ko Kyun Chuna? | Divya Rahasya #shorts",
    ],
    "thumb_text": "SHASTRA KYUN NAHI?",
    "queries": ["krishna ne shastra kyun nahi uthaya", "mahabharat krishna pratigya", "bhishma krishna rath pahiya"],
    "description": (
        "Mahabharat yudh se pehle Shri Krishna ne shastra na uthane ki pratigya kyun li thi? "
        "Kanha chahte the ki Pandav apne dharm aur karm se jeetein. Par jab Bhishma Pitamah ke baanon se "
        "Arjun ghayal hue, tab bhakt ki raksha ke liye Prabhu ne rath ka pahiya utha liya!\n\n"
        "Comment mein 'Jai Shri Krishna' zaroor likhein!\n\n"
        "#Shorts #Mahabharat #ShriKrishna #DivyaRahasya #JaiShriKrishna"
    ),
    "tags": [
        "krishna ne shastra kyun nahi uthaya", "mahabharat rahasya", "bhishma krishna",
        "krishna rath pahiya", "divya rahasya", "jai shri krishna",
    ],
    "hashtags": ["#Shorts", "#Mahabharat", "#DivyaRahasya"],
    "pinned_comment": (
        "Aapko kya lagta hai: Krishna ki sabse badi shakti unka Sudarshan Chakra tha, "
        "ya bhakton ke liye unka prem? 🙏 Comment mein 'Jai Shri Krishna' likho!"
    ),
}


def thumbnail(ctx):
    _kurukshetra_bg(ctx, 0.5, dusk=0.85)
    kanha_light(ctx, 730, 520, 0.5, a=0.90)
    _contact_shadow(ctx, 270, FEET, rx=100, a=0.45)
    _contact_shadow(ctx, 730, FEET, rx=110, a=0.42)
    bhishma_char(ctx, 270, FEET - 10, 0.72, 0.5, pose="bow", flip=True)
    adult_krishna(ctx, 730, MAN_Y - 75, 0.80, 0.5, pose="bless", flip=True, face="sundar")
    _rath_wheel(ctx, 620, 600, 80, 0.5)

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
    big("KRISHNA NE SHASTRA", 205, 118, (1.0, 1.0, 1.0), 15)
    big("KYUN NAHI UTHAYA?", 345, 128, GOLD_A, 20)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
