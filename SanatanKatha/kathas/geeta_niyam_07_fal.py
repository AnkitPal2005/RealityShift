"""28 Din, 28 Geeta Niyam - Day 7: Fal ki chinta chhodkar aaj ke karm par dhyan (~17s, 5 scenes, seamless loop).

  1. din7   - Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, radiant Shri Krishna
  2. chinta - Dim room: Ankit stressed over glowing result scroll & ticking clock, Shri Krishna watching quietly
  3. niyam  - Divine indigo-gold reveal: Shri Krishna (sundar) with spinning Sudarshan Chakra & Karm Chakra wheel
  4. karm   - Terrace sunrise: calm focused Ankit beside Shri Krishna, golden light & blooming lotus aura
  5. loop   - Radiant Shri Krishna Abhaya darshan with Ankit in namaste, cross-fading seamlessly into Scene 1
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


TOPIC = "28 DIN 28 GEETA NIYAM DAY 7 FAL KI CHINTA CHHODO"
OUTPUTS = {"edge": "geeta_niyam_07_fal_short.mp4", "files": "geeta_niyam_07_fal_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 80
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22
MAX_GAP = 0.25
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 2.47 (karmanye vadhikaraste ma phaleshu kadachana: your right is to action alone, never to its fruits).",
    "Bhagavad Gita 2.48 (yogah karmasu kaushalam: even-mindedness in action is true Yoga).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din7",
        "text": "",
        "visual": "Golden dawn room: open Bhagavad Gita, Ankit in namaste, radiant Shri Krishna (sundar)",
        "vo": [
            ("build", [("रिजल्ट से डरने वालो,", "RESULT SE DARNE WALO,"),
                       ("गीता का सातवां नियम सुनो।", "GEETA KA SAATVA NIYAM SUNO.")], 0.04),
        ],
    },
    {
        "key": "chinta",
        "text": "",
        "visual": "Dim room: stressed Ankit beside result scroll & fast ticking clock, Shri Krishna watching",
        "vo": [
            ("tell", [("अंकित फल की चिंता में,", "ANKIT FAL KI CHINTA MEIN,"),
                      ("आज का काम बिगाड़ लेता था।", "AAJ KA KAAM BIGAAD LETA THA.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Indigo-gold divine space: Shri Krishna with spinning Sudarshan Chakra & Karm Chakra wheel",
        "vo": [
            ("awe", [("तभी श्री कृष्ण बोले कि,", "TABHI SHRI KRISHNA BOLE KI,"),
                     ("हक सिर्फ आज के कर्म पर है।", "HAQ SIRF AAJ KE KARM PAR HAI.")], 0.04),
        ],
    },
    {
        "key": "karm",
        "text": "",
        "visual": "Terrace sunrise: confident Ankit beside Shri Krishna, golden sunrise & rising aura",
        "vo": [
            ("awe", [("अंकित ने फल की चिंता छोड़ी,", "ANKIT NE FAL KI CHINTA CHHODI,"),
                     ("तो रास्ता खुद खुल गया।", "TO RAASTA KHUD KHUL GAYA.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan with Ankit in namaste; seamless loop into Scene 1",
        "vo": [
            ("punch", [("जो आज कर्म करेगा वो राधे राधे लिखे,", "JO AAJ KARM KAREGA WO RADHE RADHE LIKHE,"),
                       ("और याद रखे कि", "AUR YAAD RAKHE KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "RESULT": hexc("#FF8A80"), "DARNE": hexc("#FF8A80"),
    "GEETA": GOLD_A, "SAATVA": SAFF, "NIYAM": GOLD_A,
    "FAL": hexc("#FF8A80"), "CHINTA": hexc("#FF8A80"),
    "KRISHNA": hexc("#82C4FF"), "KARM": hexc("#69F0AE"), "AAJ": hexc("#69F0AE"),
    "KHUL": GOLD_A, "RADHE": GOLD_A,
})


# =============================================================================
# Realism helpers: contact shadows, rim lighting, film grain, bespoke props
# =============================================================================
def _contact_shadow(ctx, x, y=FEET, rx=95, ry=18, a=0.42):
    """Grounded elliptical contact shadow under character feet."""
    ctx.save()
    g = cairo.RadialGradient(x, y, 4, x, y, rx)
    g.add_color_stop_rgba(0, 0.04, 0.03, 0.05, a)
    g.add_color_stop_rgba(0.6, 0.04, 0.03, 0.05, a * 0.45)
    g.add_color_stop_rgba(1, 0.04, 0.03, 0.05, 0.0)
    ctx.translate(x, y)
    ctx.scale(1.0, ry / max(1.0, rx))
    ctx.arc(0, 0, rx, 0, math.tau)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()


def _rim_edge(ctx, x, y, r, col, a=0.28):
    """Subtle atmospheric rim-light halo behind a character silhouette."""
    ctx.save()
    g = cairo.RadialGradient(x, y, r * 0.25, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a)
    g.add_color_stop_rgba(0.65, col[0], col[1], col[2], a * 0.35)
    g.add_color_stop_rgba(1, col[0], col[1], col[2], 0.0)
    ctx.arc(x, y, r, 0, math.tau)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()


def _film_grain(ctx, t, step=12, alpha=0.035):
    """Fast deterministic film-grain pass to eliminate flat vector smoothness."""
    ctx.save()
    seed = int(t * 30) & 0xFFFF
    for gy in range(0, H, step * 2):
        for gx in range(0, W, step * 2):
            h = ((gx * 73856093) ^ (gy * 19349663) ^ (seed * 83492791)) & 255
            if h > 195:
                ctx.rectangle(gx, gy, 3, 3)
                rgba(ctx, (1.0, 0.98, 0.94), alpha)
                ctx.fill()
            elif h < 50:
                ctx.rectangle(gx, gy, 3, 3)
                rgba(ctx, (0.04, 0.03, 0.05), alpha)
                ctx.fill()
    ctx.restore()


def karm_chakra_prop(ctx, cx, cy, r, t, a=0.85):
    """Golden Dharma/Karm wheel with rotating spokes and specular rim."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(t * 0.7)
    g = cairo.RadialGradient(0, 0, r * 0.15, 0, 0, r)
    g.add_color_stop_rgba(0, 1.0, 0.92, 0.55, a * 0.45)
    g.add_color_stop_rgba(0.8, 0.95, 0.72, 0.22, a * 0.25)
    g.add_color_stop_rgba(1, 0.95, 0.72, 0.22, 0.0)
    ctx.arc(0, 0, r, 0, math.tau)
    ctx.set_source(g)
    ctx.fill()

    rgba(ctx, GOLD_A, a * 0.9)
    ctx.set_line_width(5)
    ctx.arc(0, 0, r * 0.78, 0, math.tau)
    ctx.stroke()
    ctx.set_line_width(2.5)
    ctx.arc(0, 0, r * 0.66, 0, math.tau)
    ctx.stroke()

    for i in range(8):
        ang = i * math.tau / 8
        ctx.move_to(0, 0)
        ctx.line_to(math.cos(ang) * r * 0.76, math.sin(ang) * r * 0.76)
    rgba(ctx, GOLD_A, a * 0.75)
    ctx.set_line_width(3)
    ctx.stroke()
    circle(ctx, 0, 0, r * 0.14, GOLD_A, a)
    ctx.restore()


def result_scroll_prop(ctx, cx, cy, t, stress=1.0):
    """Glowing anxious result sheet / report card floating near Ankit."""
    ctx.save()
    bob = math.sin(t * 3.4) * 6 * stress
    ctx.translate(cx, cy + bob)
    ctx.rotate(-0.08 + 0.03 * math.sin(t * 5.0) * stress)
    glow(ctx, 0, 0, 110, hexc("#FF6E6E"), 0.28 * stress)
    g = cairo.LinearGradient(-65, -80, 65, 80)
    g.add_color_stop_rgb(0, *hexc("#FFF8EE"))
    g.add_color_stop_rgb(1, *hexc("#E2D4C0"))
    rrect(ctx, -65, -80, 130, 160, 14)
    ctx.set_source(g)
    ctx.fill_preserve()
    rgba(ctx, hexc("#B71C1C"), 0.85)
    ctx.set_line_width(3)
    ctx.stroke()
    for row in range(4):
        ry = -44 + row * 28
        line(ctx, [(-42, ry), (42, ry)], hexc("#5A4A42"), 4)
    line(ctx, [(-24, 52), (24, 52)], hexc("#D32F2F"), 7)
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Din7(Cued):
    def beats(self, d):
        return {"s": self.cue("SAATVA", d * 0.60)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["s"], "ghanti")]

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


class Chinta(Cued):
    def beats(self, d):
        return {"f": self.cue("FAL", d * 0.35), "b": self.cue("BIGAAD", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "tick"), (0.55, "tock"), (b["b"], "soft_thud")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.78)
        home_altar(ctx, 160, FEET - 120, t, lit=0.45)
        wall_clock(ctx, 855, 420, t, speed=2.2, r=60)
        book_stack(ctx, 845, FEET - 10, s=1.05)
        _rim_edge(ctx, 610, 760, 260, hexc("#FF7043"), 0.25)
        _contact_shadow(ctx, 255, FEET, rx=90, a=0.30)
        _contact_shadow(ctx, 610, FEET, rx=95, a=0.45)
        krishna_a(ctx, 255, MAN_Y - 105, 0.75, t, pose="bless", a=0.38)
        ankit(ctx, 610, MAN_Y - 70, MAN_S, t, pose="phone", mood="sad")
        result_scroll_prop(ctx, 435, 650, t, stress=1.0)
        _film_grain(ctx, t)


class Niyam(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.35), "h": self.cue("HAQ", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["k"], "shimmer"), (b["h"], "ghanti")]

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
        kanha_light(ctx, 360, 520, t, a=0.88)
        _rim_edge(ctx, 360, 740, 310, hexc("#82C4FF"), 0.32)
        _contact_shadow(ctx, 360, FEET, rx=105, a=0.42)
        _contact_shadow(ctx, 760, FEET, rx=90, a=0.42)
        adult_krishna(ctx, 360, MAN_Y - 80, 0.82, t, pose="bless", face="sundar")
        ankit_day2(ctx, 760, MAN_Y - 75, MAN_S, t, pose="namaste", mood="calm")
        sparkle_burst(ctx, 360, 560, u, n=14, r=240)
        _film_grain(ctx, t)


class Karm(Cued):
    def beats(self, d):
        return {"k": self.cue("KHUL", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        terrace_bg(ctx, t, ease_in_out(clamp(t / max(0.5, b["k"]))))
        tulsi_pot(ctx, 145, FEET + 20, t)
        _rim_edge(ctx, 345, 740, 290, GOLD_A, 0.32)
        _contact_shadow(ctx, 345, FEET, rx=105, a=0.38)
        _contact_shadow(ctx, 735, FEET, rx=90, a=0.40)
        adult_krishna(ctx, 345, MAN_Y - 80, 0.80, t, pose="bless", face="sundar")
        ankit_day2(ctx, 735, MAN_Y - 80, MAN_S, t, pose="stand", mood="calm")
        su = clamp((t - b["k"]) / 0.75)
        dawn_wash(ctx, 1.0 - su if su > 0 else 0.0, GOLD_A, 0.22)
        sparkle_burst(ctx, 540, 620, su, n=16, r=270)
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
            Din7().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din7, Chinta, Niyam, Karm, Loop]
SCENE_CLASSES = {"din7": Din7, "chinta": Chinta, "niyam": Niyam, "karm": Karm, "loop": Loop}

UPLOAD = {
    "titles": [
        "Result Ki Tension Chhodo... Ye Geeta Niyam Suno | 28 Din 28 Geeta Niyam Day 7 #shorts",
        "Day 7: Fal Ki Chinta Kyun Karte Ho? | Geeta Niyam #shorts",
        "Karm Karo Fal Ki Chinta Mat Karo... Par Kaise? | Day 7 #shorts",
    ],
    "thumb_text": "DAY 7: KARM",
    "queries": ["fal ki chinta mat karo geeta", "result ki tension kaise kam kare", "krishna motivation shorts"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 7. Kya result ya anjaam ke dar se aapka aaj ka kaam bhi bigad jaata hai? "
        "Bhagavad Gita (2.47) kehti hai - aapka adhikar sirf apne aaj ke karm par hai, uske fal par nahi.\n\n"
        "Jab aap fal ki chinta chhodkar poora dhyan karm par lagate hain, tabhi raasta khud khulta hai. "
        "Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #Karma #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "karm karo fal ki chinta mat karo",
        "result ki tension", "krishna motivation", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 7 haajiri: aaj kaun sa ek kaam bina result ke dar ke poori mehnat se karoge? 🙏 "
        "Comment mein 'Radhe Radhe' likhkar sankalp lo!"
    ),
}


def thumbnail(ctx):
    room_bg(ctx, 0.5, night=0.45)
    glow(ctx, 300, 520, 380, PHONE_BLUE, 0.32)
    _contact_shadow(ctx, 310, FEET, rx=100, a=0.45)
    _contact_shadow(ctx, 760, FEET, rx=110, a=0.40)
    ankit(ctx, 330, MAN_Y, 0.86, 0.5, pose="phone", mood="sad")
    result_scroll_prop(ctx, 145, 760, 0.4, stress=1.0)
    wall_clock(ctx, 480, 480, 0.6, speed=2.0, r=56)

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
    big("RESULT SE", 205, 118, (1.0, 1.0, 1.0), 15)
    big("DAR LAGTA HAI?", 345, 132, GOLD_A, 20)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True, face="sundar")

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 7", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
