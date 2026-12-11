"""28 Din, 28 Geeta Niyam - Day 11: Sahi Aur Galat Ka Faisla (~24s, 6 scenes, crossroads look).

  1. din11   - Dusk crossroads: dark red path left, golden path right, Ankit at the fork, Shri Krishna on the gold side
  2. lalach  - Night alley: hooded friend holds out a glowing cash envelope, Ankit's hand reaches for it
  3. saans   - Close-up: Ankit stops, eyes closed, a deep breath ring; Kanha's golden form rises behind him
  4. vani    - Kurukshetra-gold sky: radiant Shri Krishna speaks, red smoke of greed/anger dissolves into light
  5. sach    - Crossroads at sunrise: the envelope drops, Ankit walks onto the golden path beside Shri Krishna
  6. loop    - Golden crossroads darshan: Krishna blessing, Ankit namaste, cross-fade into Scene 1
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back  # noqa: F401
import core.devta as dv
from core.devta import ell, group, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, MAN_S, MAN_Y, SAFF, ankit, dawn_wash
from kathas.geeta_niyam_02_chinta import ankit_day2
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from kathas.geeta_niyam_09_ahankar import _lotus_glow
from longform.mahabharat_3_shrap import _grad_poly, adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def golden_krishna(ctx, x, s, t, a=0.5, flip=False, pose="bless"):
    """Translucent golden form of the 7-head Shri Krishna (a divine presence, not a second body)."""
    if a <= 0.02:
        return
    glow(ctx, x, FEET - 560 * s, 460 * s, GOLD_A, 0.45 * a)
    dv.group(ctx, a, lambda: adult_krishna(ctx, x, FEET + 10, s, t, pose=pose, flip=flip, face="sundar"))


TOPIC = "28 DIN 28 GEETA NIYAM DAY 11 SAHI AUR GALAT KA FAISLA"
OUTPUTS = {"edge": "geeta_niyam_11_faisla_short.mp4", "files": "geeta_niyam_11_faisla_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 92
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 2.62-2.63 (from desire comes anger, from anger delusion, and delusion destroys the buddhi).",
    "Bhagavad Gita 18.30 (sattvic buddhi knows what should and should not be done).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din11",
        "text": "",
        "visual": "Dusk crossroads: dark red path left, golden path right, Ankit at the fork, Shri Krishna on gold side",
        "vo": [
            ("build", [("सही और गलत में उलझे हों,", "SAHI AUR GALAT MEIN ULJHE HON,"),
                       ("तो गीता का ग्यारहवां नियम सुनें।", "TO GEETA KA GYARAHVAN NIYAM SUNEIN.")], 0.04),
        ],
    },
    {
        "key": "lalach",
        "text": "",
        "visual": "Night alley: hooded friend holds out a glowing cash envelope, Ankit's hand reaches for it",
        "vo": [
            ("tell", [("दोस्त ने कहा,", "DOST NE KAHA,"),
                      ("झूठ बोल दे तो पैसा मिलेगा।", "JHOOTH BOL DE TO PAISA MILEGA.")], 0.04),
        ],
    },
    {
        "key": "saans",
        "text": "",
        "visual": "Ankit stops with eyes closed, deep breath rings, Kanha's golden form rising behind him",
        "vo": [
            ("low", [("मन ललचाया,", "MAN LALCHAYA,"),
                     ("तो अंकित ने गहरी सांस ली।", "TO ANKIT NE GEHRI SAANS LI.")], 0.04),
        ],
    },
    {
        "key": "vani",
        "text": "",
        "visual": "Radiant Shri Krishna speaks; red smoke of greed and anger dissolves into golden light",
        "vo": [
            ("awe", [("तभी श्री कृष्ण बोले,", "TABHI SHRI KRISHNA BOLE,"),
                     ("लालच और गुस्से में", "LAALACH AUR GUSSE MEIN"),
                     ("बुद्धि खो जाती है।", "BUDDHI KHO JAATI HAI.")], 0.04),
        ],
    },
    {
        "key": "sach",
        "text": "",
        "visual": "Sunrise crossroads: envelope drops, Ankit walks onto the golden path beside Shri Krishna",
        "vo": [
            ("awe", [("अंकित ने शांत मन से सोचा,", "ANKIT NE SHAANT MAN SE SOCHA,"),
                     ("तो सच का रास्ता चुन लिया।", "TO SACH KA RAASTA CHUN LIYA.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Golden crossroads darshan: Krishna blessing, Ankit namaste; seamless loop into Scene 1",
        "vo": [
            ("punch", [("जो सच चुनेगा,", "JO SACH CHUNEGA,"),
                       ("वो राधे राधे लिखे,", "WO RADHE RADHE LIKHE,"),
                       ("और याद रखे कि", "AUR YAAD RAKHE KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "SAHI": hexc("#69F0AE"), "GALAT": hexc("#FF8A80"), "GEETA": GOLD_A, "GYARAHVAN": SAFF, "NIYAM": GOLD_A,
    "JHOOTH": hexc("#FF8A80"), "PAISA": hexc("#FFD54F"), "LALCHAYA": hexc("#FF8A80"), "SAANS": hexc("#82C4FF"),
    "KRISHNA": hexc("#82C4FF"), "LAALACH": hexc("#FF8A80"), "GUSSE": hexc("#FF5252"), "BUDDHI": GOLD_A,
    "SHAANT": hexc("#82C4FF"), "SACH": hexc("#69F0AE"), "RADHE": GOLD_A,
})

RED_PATH = hexc("#5A1C24")
GOLD_PATH = hexc("#E8B04A")


# =============================================================================
# Backgrounds
# =============================================================================
def _crossroads_bg(ctx, t, gold=0.4, sunrise=0.0):
    """Two roads split from the viewer's feet: a red, smoky road to the left and a golden road to the right."""
    g = cairo.LinearGradient(0, 0, 0, H)
    top = (lerp(0.07, 0.16, sunrise), lerp(0.08, 0.22, sunrise), lerp(0.18, 0.42, sunrise))
    g.add_color_stop_rgb(0.0, *top)
    g.add_color_stop_rgb(0.34, *hexc("#4A3460"))
    g.add_color_stop_rgb(0.52, lerp(0.85, 1.0, sunrise), lerp(0.45, 0.66, sunrise), 0.32)
    g.add_color_stop_rgb(0.62, *hexc("#3A2A2E"))
    g.add_color_stop_rgb(1.0, *hexc("#21181A"))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Sun disc low on the golden side
    sy = lerp(880, 800, sunrise)
    glow(ctx, 800, sy, 360, GOLD_A, 0.30 + 0.25 * gold)
    ctx.set_source_rgba(1.0, 0.86, 0.5, 0.75)
    ctx.arc(800, sy, 66, 0, math.tau)
    ctx.fill()

    # Three hill layers
    for i, (col, base, amp) in enumerate((("#3B2C44", 860, 80), ("#2E2335", 890, 60), ("#241B28", 915, 40))):
        ctx.set_source_rgb(*hexc(col))
        ctx.move_to(-80, H)
        for x in range(-80, W + 100, 40):
            ctx.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x * 0.006 + i * 1.7)))
        ctx.line_to(W + 80, H)
        ctx.close_path()
        ctx.fill()

    # Ground
    ctx.set_source_rgb(*hexc("#2A1F1C"))
    ctx.rectangle(-80, 915, W + 160, H)
    ctx.fill()

    # Left road (dark, red smoke) and right road (golden), splitting from the bottom centre
    ctx.set_source_rgb(*RED_PATH)
    ctx.move_to(250, H)
    ctx.line_to(560, H)
    ctx.line_to(300, 918)
    ctx.line_to(240, 918)
    ctx.close_path()
    ctx.fill()
    gp = cairo.LinearGradient(0, H, 0, 918)
    gp.add_color_stop_rgba(0, GOLD_PATH[0], GOLD_PATH[1], GOLD_PATH[2], 0.55 + 0.45 * gold)
    gp.add_color_stop_rgba(1, 1.0, 0.92, 0.6, 0.35 + 0.5 * gold)
    ctx.set_source(gp)
    ctx.move_to(520, H)
    ctx.line_to(840, H)
    ctx.line_to(840, 918)
    ctx.line_to(780, 918)
    ctx.close_path()
    ctx.fill()

    # Red-grey smoke over the left road
    for i in range(5):
        sx = 250 + i * 30 + 14 * math.sin(t * 1.3 + i)
        sy2 = 1000 - i * 30 - 10 * math.cos(t * 1.1 + i)
        glow(ctx, sx, sy2, 80, hexc("#8A3A44"), 0.22)

    # Golden dust over the right road
    for i in range(12):
        px = 700 + (i * 37) % 200 + 8 * math.sin(t * 2 + i)
        py = 1160 - ((t * 40 + i * 53) % 260)
        circle(ctx, px, py, 3, GOLD_A, 0.5 * gold + 0.15)

    # Wooden signposts (no text): red lantern on the left post, diya on the right post
    for x, lamp in ((150, "red"), (930, "gold")):
        ctx.set_source_rgb(*hexc("#3E2A1E"))
        ctx.rectangle(x - 7, 860, 14, 320)
        ctx.fill()
        if lamp == "red":
            glow(ctx, x, 855, 90, hexc("#FF3B3B"), 0.35 + 0.08 * math.sin(t * 5))
            circle(ctx, x, 855, 15, hexc("#FF5A4E"))
        else:
            glow(ctx, x, 852, 100, GOLD_A, 0.45 + 0.08 * math.sin(t * 4))
            dv.diya(ctx, x, 862, 0.55, t)


def _alley_bg(ctx, t):
    """Night alley with brick walls, a buzzing tube light and a temple bell niche on the right."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0B0E18"), (0.6, "#1A1C2A"), (1.0, "#110F14")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    # Brick wall
    for row in range(0, 22):
        y = 380 + row * 38
        off = 0 if row % 2 == 0 else 40
        for col in range(-2, 14):
            x = col * 80 + off
            rgba(ctx, hexc("#3A2424") if (row + col) % 3 else hexc("#2F1E1F"), 0.85)
            ctx.rectangle(x, y, 76, 34)
            ctx.fill()
    # Flickering tube light
    fl = 0.75 + 0.25 * (1 if math.sin(t * 23) > -0.6 else 0)
    glow(ctx, 330, 430, 260, hexc("#BFE3FF"), 0.30 * fl)
    rgba(ctx, hexc("#E8F6FF"), fl)
    rrect(ctx, 240, 420, 180, 14, 7)
    ctx.fill()
    # Wall niche with a small diya and a temple bell (Bhagwan's presence)
    rgba(ctx, hexc("#1A0F0C"), 1)
    rrect(ctx, 860, 620, 130, 170, 60)
    ctx.fill()
    glow(ctx, 925, 740, 110, GOLD_A, 0.40 + 0.08 * math.sin(t * 4))
    dv.diya(ctx, 925, 770, 0.6, t)
    line(ctx, [(925, 625), (925, 665)], hexc("#B8860B"), 3)
    sw = 0.12 * math.sin(t * 2.4)
    ctx.save()
    ctx.translate(925, 665)
    ctx.rotate(sw)
    ctx.move_to(-18, 30)
    ctx.curve_to(-18, 0, 18, 0, 18, 30)
    ctx.close_path()
    rgba(ctx, GOLD_A, 1)
    ctx.fill()
    ctx.restore()
    # Wet ground
    ctx.set_source_rgb(*hexc("#141318"))
    ctx.rectangle(-80, FEET - 30, W + 160, H)
    ctx.fill()
    for i in range(7):
        rgba(ctx, hexc("#BFE3FF"), 0.07)
        ell(ctx, 120 + i * 140, FEET + 60 + (i % 3) * 40, 60, 8)
        ctx.fill()


def _gita_sky_bg(ctx, t, clear=0.0):
    """Indigo-gold sky with sun rays; clear goes 0 -> 1 as the smoke burns away."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#120F2E"), (0.45, "#3A2E6A"), (0.7, "#C9813F"), (1.0, "#2B1E1A")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    ctx.save()
    ctx.translate(540, 640)
    for i in range(16):
        ctx.rotate(math.tau / 16)
        ctx.move_to(0, 0)
        ctx.line_to(-30, -900)
        ctx.line_to(30, -900)
        ctx.close_path()
        rgba(ctx, GOLD_A, 0.04 + 0.05 * clear)
        ctx.fill()
    ctx.restore()
    ctx.set_source_rgb(*hexc("#2E2226"))
    ctx.rectangle(-80, FEET - 35, W + 160, H)
    ctx.fill()


# =============================================================================
# Props / characters
# =============================================================================
def cash_envelope(ctx, x, y, s=1.0, ang=0.0, glow_a=0.5):
    """Brown envelope stuffed with notes, glowing a sickly green-gold (greed)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    glow(ctx, 0, 0, 110, hexc("#B6FF6A"), 0.25 * glow_a)
    for i, dx in enumerate((-22, -8, 6)):
        rgba(ctx, hexc("#7FBF6A") if i % 2 else hexc("#9AD27F"), 1)
        rrect(ctx, -40 + dx * 0.5, -44 - i * 6, 80, 40, 4)
        ctx.fill()
    rgba(ctx, hexc("#A8743E"), 1)
    rrect(ctx, -56, -26, 112, 66, 6)
    ctx.fill()
    ctx.move_to(-56, -26)
    ctx.line_to(0, 10)
    ctx.line_to(56, -26)
    rgba(ctx, hexc("#7A4F28"), 1)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.restore()


def hooded_friend(ctx, x, y, s, t, offer=1.0, a=1.0):
    """Shady hooded figure (face in shadow) holding out an envelope; offer 0..1 extends the arm."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        coat_t, coat_b = hexc("#2A2E3A"), hexc("#14161E")
        for sx in (-30, 30):
            _grad_poly(ctx, [(sx - 20, -440), (sx + 20, -440), (sx + 16, -10), (sx - 16, -10)],
                       hexc("#1C1E26"), hexc("#0E0F14"), 0, -440, 0, -10, k=0.06)
        _grad_poly(ctx, [(-92, -700), (-40, -740), (40, -740), (92, -700), (86, -380), (-86, -380)],
                   coat_t, coat_b, 0, -740, 0, -380, k=0.1)
        # Hood + shadowed face with two faint eyes
        _grad_poly(ctx, [(-62, -760), (-58, -860), (0, -905), (58, -860), (62, -760), (0, -735)],
                   hexc("#333848"), hexc("#1A1D26"), 0, -905, 0, -735, k=0.16)
        ell(ctx, 0, -800, 36, 46)
        rgba(ctx, hexc("#07080C"), 1)
        ctx.fill()
        for sx in (-13, 13):
            circle(ctx, sx, -808, 4, hexc("#FFB74D"), 0.85)
        # Arm stretched towards Ankit (to the left)
        k = ease_in_out(clamp(offer))
        hx, hy = lerp(-110, -250, k), lerp(-470, -600, k)
        line(ctx, [(-80, -690), (lerp(-120, -180, k), lerp(-560, -640, k)), (hx, hy)], coat_t, 34)
        circle(ctx, hx, hy, 16, hexc("#B98563"))
        ctx.restore()
        cash_envelope(ctx, x + lerp(-110, -250, k) * s - 10, y + lerp(-470, -600, k) * s - 10, 0.9 * s / 0.8,
                      ang=-0.25, glow_a=0.6 + 0.4 * math.sin(t * 4))

    group(ctx, a, draw)


def breath_rings(ctx, x, y, u):
    """Calm blue rings expanding from the chest: a deep breath."""
    for i in range(3):
        k = (u * 1.2 - i * 0.25)
        if 0 < k < 1:
            ctx.arc(x, y, 60 + 260 * k, 0, math.tau)
            rgba(ctx, hexc("#9AD0FF"), 0.5 * (1 - k))
            ctx.set_line_width(6)
            ctx.stroke()


def red_smoke(ctx, x, y, t, a=1.0, phase=0.0):
    """Swirling red smoke (greed and anger)."""
    if a <= 0.02:
        return
    for i in range(4):
        ox = 40 * math.sin(t * 1.6 + i * 1.3 + phase)
        oy = -i * 38 + 12 * math.cos(t * 1.9 + i + phase)
        glow(ctx, x + ox, y + oy, 150 - i * 14, hexc("#B03A3A"), 0.22 * a)
        glow(ctx, x + ox * 0.6, y + oy - 20, 110 - i * 10, hexc("#5A4650"), 0.30 * a)


# =============================================================================
# Scenes
# =============================================================================
class Din11(Cued):
    def beats(self, d):
        return {"g": self.cue("GEETA", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["g"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _crossroads_bg(ctx, t, gold=0.35 + 0.4 * clamp((t - b["g"]) / 0.8))
        _rim_edge(ctx, 820, 760, 260, GOLD_A, 0.30)
        _contact_shadow(ctx, 470, FEET, rx=95, a=0.45)
        _contact_shadow(ctx, 820, FEET, rx=95, a=0.35)
        # Ankit looks from one road to the other (flip mid-scene)
        look_right = t > b["g"]
        ankit(ctx, 470, MAN_Y - 80, MAN_S * 0.95, t, pose="stressed" if not look_right else "stand",
              mood="sad" if not look_right else "calm", flip=look_right)
        adult_krishna(ctx, 830, MAN_Y - 80, 0.74, t, pose="bless", flip=True, face="sundar")
        sparkle_burst(ctx, 830, 600, clamp((t - b["g"]) / 0.7), n=12, r=220)
        _film_grain(ctx, t)


class Lalach(Cued):
    def beats(self, d):
        return {"p": self.cue("PAISA", d * 0.55)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["p"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _alley_bg(ctx, t)
        offer = clamp(t / max(b["p"], 0.3))
        _contact_shadow(ctx, 330, FEET, rx=100, a=0.5)
        _contact_shadow(ctx, 760, FEET, rx=100, a=0.5)
        reach = clamp((t - b["p"]) / 0.9)
        ankit(ctx, 330, MAN_Y - 75, MAN_S, t, pose="reach", mood="sad", reach=reach)
        hooded_friend(ctx, 760, FEET, 0.82, t, offer=offer)
        _film_grain(ctx, t)


class Saans(Cued):
    def beats(self, d):
        return {"s": self.cue("SAANS", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["s"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["s"]) / 1.6)
        _alley_bg(ctx, t)
        dawn_wash(ctx, u, hexc("#1E2A55"), 0.35)
        # Camera pushes in on Ankit
        z = 1.0 + 0.18 * ease_in_out(clamp(t / max(d, 0.1)))
        ctx.save()
        ctx.translate(540, 1100)
        ctx.scale(z, z)
        ctx.translate(-540, -1100)
        golden_krishna(ctx, 800, 0.80, t, a=0.12 + 0.55 * u, flip=True)
        cash_envelope(ctx, 170, 820 + 30 * u, 0.85, ang=-0.4 + 0.5 * u, glow_a=1.0 - u)
        _contact_shadow(ctx, 420, FEET, rx=100, a=0.45)
        ankit(ctx, 420, MAN_Y - 75, MAN_S, t, pose="stand", mood="calm", eyes_closed=t > b["s"])
        breath_rings(ctx, 420, 620, u)
        ctx.restore()
        _film_grain(ctx, t)


class Vani(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", 0.2), "b": self.cue("BUDDHI", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["k"] + 0.1, "ghanti"), (b["b"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        clear = clamp((t - b["b"]) / 0.9)
        _gita_sky_bg(ctx, t, clear=clear)
        _lotus_glow(ctx, 540, 680, 340, t, a=0.7)
        _rim_edge(ctx, 540, 740, 330, GOLD_A, 0.36)
        _contact_shadow(ctx, 540, FEET, rx=115, a=0.40)
        s = lerp(0.74, 0.84, ease_out_back(clamp((t - b["k"]) / 0.8)))
        adult_krishna(ctx, 540, MAN_Y - 75, s, t, pose="command", face="sundar")
        smoke_a = 1.0 - clear
        red_smoke(ctx, 180, 760, t, a=smoke_a)
        red_smoke(ctx, 900, 720, t, a=smoke_a, phase=1.7)
        red_smoke(ctx, 230, 1050, t, a=smoke_a * 0.8, phase=3.1)
        red_smoke(ctx, 860, 1040, t, a=smoke_a * 0.8, phase=4.2)
        sparkle_burst(ctx, 540, 640, clear, n=18, r=320)
        _film_grain(ctx, t)


class Sach(Cued):
    def beats(self, d):
        return {"c": self.cue("CHUN", d * 0.6)}

    def events(self, d):
        return [(0.15, "soft_thud"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        walk = ease_in_out(clamp(t / max(d * 0.85, 0.5)))
        _crossroads_bg(ctx, t, gold=0.6 + 0.4 * walk, sunrise=0.5 + 0.5 * walk)
        # The envelope falls onto the red road and loses its glow
        drop = clamp(t / 0.8)
        cash_envelope(ctx, 380, lerp(760, 1150, drop * drop), 0.8, ang=1.2 * drop, glow_a=0.6 * (1 - walk))
        # Shri Krishna (left) points Ankit to the golden road; Ankit walks onto it (right)
        _rim_edge(ctx, 250, 740, 280, GOLD_A, 0.32)
        _contact_shadow(ctx, 250, FEET, rx=95, a=0.38)
        adult_krishna(ctx, 250, MAN_Y - 80, 0.76, t, pose="command", face="sundar")
        ax = lerp(520, 770, walk)
        _contact_shadow(ctx, ax, FEET, rx=95, a=0.45)
        bob = 8 * abs(math.sin(t * 6)) * (1 if 0.02 < walk < 0.98 else 0)
        ankit_day2(ctx, ax, MAN_Y - 80 - bob, MAN_S * 0.95, t, pose="stand", mood="happy", flip=True)
        sparkle_burst(ctx, 780, 700, clamp((t - b["c"]) / 0.8), n=16, r=260)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"r": self.cue("RADHE", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["r"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _crossroads_bg(ctx, t, gold=1.0, sunrise=1.0)
        _rim_edge(ctx, 400, 740, 300, GOLD_A, 0.36)
        _contact_shadow(ctx, 400, FEET, rx=105, a=0.40)
        _contact_shadow(ctx, 780, FEET, rx=95, a=0.42)
        adult_krishna(ctx, 400, MAN_Y - 80, 0.80, t, pose="bless", face="sundar")
        ankit_day2(ctx, 780, MAN_Y - 80, MAN_S * 0.95, t, pose="namaste", mood="calm")
        sparkle_burst(ctx, 400, 560, clamp((t - b["r"]) / 0.7), n=12, r=240)
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Din11().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din11, Lalach, Saans, Vani, Sach, Loop]
SCENE_CLASSES = {"din11": Din11, "lalach": Lalach, "saans": Saans, "vani": Vani, "sach": Sach, "loop": Loop}

UPLOAD = {
    "titles": [
        "Sahi Ya Galat? Faisle Se Pehle Ye Geeta Niyam Suno | 28 Din 28 Geeta Niyam Day 11 #shorts",
        "Day 11: Lalach Aaye To Shri Krishna Kya Kehte Hain? | Geeta Niyam #shorts",
        "Jhooth Bolo To Paisa Milega... Ankit Ne Kya Chuna? | Day 11 #shorts",
    ],
    "thumb_text": "DAY 11: SAHI YA GALAT",
    "queries": ["sahi galat ka faisla geeta", "geeta gyan lalach", "28 din 28 geeta niyam"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 11. Jab sahi aur galat mein uljhan ho, tab Geeta (2.62-2.63) yaad rakho: "
        "lalach aur gusse mein buddhi kho jaati hai. Isliye koi bhi faisla gusse ya lalach mein nahi, "
        "ek gehri saans lekar shaant man se lo.\n\n"
        "Aaj ka niyam: bada faisla lene se pehle 3 gehri saans lo, phir socho. Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #Krishna #SahiGalat #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "sahi aur galat ka faisla", "krishna motivation",
        "lalach aur gussa", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 11 haajiri: aaj koi bhi bada faisla lene se pehle 3 gehri saans lena! 🙏 "
        "Tum hote to Ankit ki jagah kya karte, paisa ya sach? Comment mein 'Radhe Radhe' likhkar batao!"
    ),
}


def thumbnail(ctx):
    _crossroads_bg(ctx, 0.5, gold=0.8)
    _contact_shadow(ctx, 330, FEET, rx=100, a=0.45)
    ankit(ctx, 330, MAN_Y, 0.86, 0.5, pose="stressed", mood="sad")
    cash_envelope(ctx, 160, 820, 1.1, ang=-0.3, glow_a=1.0)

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
    big("PAISA YA SACH?", 230, 128, GOLD_A, 18)
    adult_krishna(ctx, 790, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True, face="sundar")

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 11", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
