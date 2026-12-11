"""Divya Rahasya Articulated Demo - "Jab Sab Saath Chhod Dein: Baarish Mein Mandir & Kanha Darshan" (~21.5s).

Demonstrates full-screen camera pan/zoom, articulated running/falling/rising Ankit rig,
swinging temple bell, rain-shielding golden aura, and seamless loop.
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
from core.devta import circle, ell, group, ink, line, rrect, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET, kanha_light
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from longform.mahabharat_3_shrap import adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "DR ARTICULATED DEMO JAB SAB SAATH CHHOD DEIN"
OUTPUTS = {"edge": "dr_articulated_demo_short.mp4", "files": "dr_articulated_demo_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 94
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.45
MAX_GAP = 0.35
KIKI_PAUSE_MS = 150

INK = hexc("#1A1412")
WHITE = (1, 1, 1)

SOURCES = [
    "Bhagavad Gita 9.22 (yogakshemam vahamy aham: Krishna personally carries what a steadfast devotee lacks).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' articulated animation demo.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Stormy night: Ankit running up wet temple steps toward glowing mandir",
        "vo": [
            ("build", [("जब पूरी दुनिया,", "JAB POORI DUNIYA,"),
                       ("आपका साथ छोड़ दे,", "AAPKA SAATH CHHOD DE.")], 0.04),
        ],
    },
    {
        "key": "slip",
        "text": "",
        "visual": "Ankit slips onto his knees on wet steps; mor-pankh glows softly",
        "vo": [
            ("low", [("और हर रास्ता,", "AUR HAR RAASTA,"),
                     ("बंद लगने लगे।", "BAND LAGNE LAGE.")], 0.04),
        ],
    },
    {
        "key": "darshan",
        "text": "",
        "visual": "Golden dome of light shields Ankit from rain as Shri Krishna appears above steps",
        "vo": [
            ("awe", [("तब श्री कृष्ण खुद,", "TAB SHRI KRISHNA KHUD,"),
                     ("आपकी ढाल बनकर आते हैं।", "AAPKI DHAAL BANKAR AATE HAIN.")], 0.04),
        ],
    },
    {
        "key": "rise",
        "text": "",
        "visual": "Ankit rises, folds hands in namaste, rings swinging temple bell with golden waves",
        "vo": [
            ("awe", [("बस आप हिम्मत मत हारना,", "BAS AAP HIMMAT MAT HAARNA,"),
                     ("क्योंकि कान्हा देख रहे हैं।", "KYUNKI KANHA DEKH RAHE HAIN.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Golden sunrise over mandir, Krishna blessing smiling Ankit; seamless loop",
        "vo": [
            ("punch", [("और यही विश्वास,", "AUR YAHI VISHWAAS,"),
                       ("आपको बचा लेता है,", "AAPKO BACHA LETA HAI,")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "DUNIYA": hexc("#82C4FF"), "SAATH": hexc("#FF8A80"),
    "RAASTA": hexc("#FF8A80"), "BAND": hexc("#FF8A80"),
    "KRISHNA": hexc("#82C4FF"), "DHAAL": GOLD_A,
    "HIMMAT": hexc("#69F0AE"), "KANHA": GOLD_A,
    "VISHWAAS": GOLD_A, "BACHA": hexc("#69F0AE"),
})


# ============================================================ RICH WORLD + MANDIR + RAIN
def draw_mandir_world(ctx, t, storm=0.8, cam_y=0.0, zoom=1.0):
    """Full-screen temple steps + mandir + sky with camera pan & zoom."""
    ctx.save()
    ctx.translate(W / 2, H / 2)
    ctx.scale(zoom, zoom)
    ctx.translate(-W / 2, -H / 2 + cam_y)

    # Sky
    g = cairo.LinearGradient(0, -300, 0, FEET)
    if storm > 0.4:
        stops = ((0.0, "#0C1226"), (0.45, "#1E2B4D"), (0.85, "#364063"), (1.0, "#242230"))
    else:
        stops = ((0.0, "#1E3A6E"), (0.45, "#5D5A8A"), (0.85, "#E89954"), (1.0, "#4B352A"))
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-200, -400, W + 400, H + 600)
    ctx.fill()

    # Distant hills
    dv.hill(ctx, 240, FEET - 120, 750, 260, hexc("#1A2436") if storm > 0.4 else hexc("#3A3548"))
    dv.hill(ctx, 880, FEET - 100, 720, 240, hexc("#151E2E") if storm > 0.4 else hexc("#2F2A3B"))

    # Mandir structure on right-center
    mx = 760
    # Shikhara (temple spire)
    ctx.move_to(mx - 170, FEET - 260)
    ctx.curve_to(mx - 120, FEET - 540, mx - 40, FEET - 660, mx, FEET - 700)
    ctx.curve_to(mx + 40, FEET - 660, mx + 120, FEET - 540, mx + 170, FEET - 260)
    ctx.close_path()
    rgba(ctx, hexc("#D98245"))
    ctx.fill_preserve()
    rgba(ctx, INK)
    ctx.set_line_width(4)
    ctx.stroke()
    # Kalash + Saffron Flag
    circle(ctx, mx, FEET - 715, 16, GOLD_A)
    line(ctx, [(mx, FEET - 730), (mx, FEET - 800)], GOLD_A, 5)
    wave = math.sin(t * 7) * 10
    ctx.move_to(mx, FEET - 800)
    ctx.line_to(mx + 70, FEET - 780 + wave)
    ctx.line_to(mx, FEET - 755)
    ctx.close_path()
    rgba(ctx, SAFF)
    ctx.fill()

    # Pillars + Warm Sanctum Glow
    rrect(ctx, mx - 185, FEET - 280, 370, 280, 8)
    rgba(ctx, hexc("#B56535"))
    ctx.fill_preserve()
    rgba(ctx, INK)
    ctx.set_line_width(4)
    ctx.stroke()
    rrect(ctx, mx - 90, FEET - 240, 180, 240, 80)
    rgba(ctx, hexc("#33180C"))
    ctx.fill()
    glow(ctx, mx, FEET - 120, 150, GOLD_A, 0.55)

    # Temple steps across bottom
    for i in range(4):
        sy = FEET - 80 + i * 24
        rrect(ctx, -120, sy, W + 240, 28, 4)
        rgba(ctx, hexc("#6E6560") if i % 2 == 0 else hexc("#5A524E"))
        ctx.fill_preserve()
        rgba(ctx, INK, 0.6)
        ctx.set_line_width(2.5)
        ctx.stroke()

    ctx.rectangle(-200, FEET + 10, W + 400, H - FEET + 200)
    rgba(ctx, hexc("#24201E"))
    ctx.fill()
    ctx.restore()


def draw_rain(ctx, t, shield_x=None, shield_y=None, shield_r=220):
    """Animated falling rain streaks that bounce off Krishna's golden shield."""
    for i in range(42):
        rx = (i * 97 + t * 140) % W
        ry = (i * 151 + t * 920) % (FEET + 40)
        if shield_x is not None and math.hypot(rx - shield_x, ry - shield_y) < shield_r:
            continue
        line(ctx, [(rx, ry), (rx - 10, ry + 32)], hexc("#9FD5FF"), 2.5, a=0.55)


def draw_bell(ctx, x, y, t, swing=0.0):
    """Swinging golden temple ghanti."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(swing * math.sin(t * 10))
    line(ctx, [(0, 0), (0, 38)], GOLD_A, 5)
    ctx.move_to(-26, 86)
    ctx.curve_to(-24, 42, 24, 42, 26, 86)
    ctx.close_path()
    rgba(ctx, GOLD_A)
    ctx.fill_preserve()
    rgba(ctx, INK)
    ctx.set_line_width(4)
    ctx.stroke()
    circle(ctx, 0, 92, 8, SAFF)
    ctx.restore()


# ============================================================ ARTICULATED ANKIT RIG
def ankit_puppet(ctx, x, y, s=0.76, t=0.0, pose="run", face="determined", flip=False):
    """Articulated 2D Ankit rig with jointed legs, torso lean, animated arms, and expressive faces."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    breathe = 1.0 + 0.014 * math.sin(t * 3.0)
    ctx.scale(1.0, breathe)

    skin = hexc("#D89D72")
    shirt = hexc("#2B6CB0")
    pants = hexc("#1E293B")
    shoes = hexc("#4A3525")
    hair = hexc("#1A1512")

    def inked(col, lw=4):
        rgba(ctx, col)
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(lw)
        ctx.stroke()

    # Legs + Shoes
    if pose == "run":
        sw = math.sin(t * 15)
        legs = [
            ((-16, -155), (-16 + sw * 45, -80), (-26 + sw * 65, -12)),
            ((16, -155), (16 - sw * 45, -80), (26 - sw * 65, -12)),
        ]
        hip_y = -155 - abs(sw) * 8
    elif pose == "kneel":
        legs = [
            ((-16, -105), (-54, -48), (-82, -12)),
            ((16, -105), (48, -50), (14, -12)),
        ]
        hip_y = -105
    else:
        legs = [
            ((-18, -165), (-18, -85), (-20, -10)),
            ((18, -165), (18, -85), (20, -10)),
        ]
        hip_y = -165

    for p0, p1, p2 in legs:
        line(ctx, [(p0[0], hip_y), p1, p2], INK, 34)
        line(ctx, [(p0[0], hip_y), p1, p2], pants, 24)
        rrect(ctx, p2[0] - 18, p2[1] - 6, 38, 18, 7)
        inked(shoes, 3)

    # Torso with forward lean
    lean = 0.28 if pose == "run" else (0.38 if pose == "kneel" else 0.0)
    ctx.save()
    ctx.translate(0, hip_y)
    ctx.rotate(lean)
    rrect(ctx, -42, -138, 84, 142, 20)
    inked(shirt, 4)
    # Collar
    ctx.move_to(-18, -138)
    ctx.line_to(0, -116)
    ctx.line_to(18, -138)
    ctx.close_path()
    inked(hexc("#90CDF4"), 3)

    # Arms by pose
    if pose == "run":
        sw = math.sin(t * 15)
        arms = [
            ((-38, -118), (-54 - sw * 35, -66), (-36 - sw * 45, -24)),
            ((38, -118), (54 + sw * 35, -66), (36 + sw * 45, -24)),
        ]
    elif pose == "kneel":
        arms = [
            ((-38, -118), (-42, -62), (-14, -12)),
            ((38, -118), (44, -62), (24, -12)),
        ]
    elif pose == "namaste":
        arms = [
            ((-38, -118), (-56, -68), (-8, -88)),
            ((38, -118), (56, -68), (8, -88)),
        ]
    elif pose == "ring":
        raise_y = -190 + math.sin(t * 10) * 14
        arms = [
            ((-38, -118), (-52, -68), (-34, -22)),
            ((38, -118), (66, -155), (56, raise_y)),
        ]
    else:  # "walk" / "stand"
        arms = [
            ((-38, -118), (-52, -64), (-44, -14)),
            ((38, -118), (52, -64), (44, -14)),
        ]

    for a0, a1, a2 in arms:
        line(ctx, [a0, a1, a2], INK, 26)
        line(ctx, [a0, a1, a2], shirt, 18)
        circle(ctx, a2[0], a2[1], 13, skin)
        ctx.arc(a2[0], a2[1], 13, 0, math.tau)
        rgba(ctx, INK)
        ctx.set_line_width(3)
        ctx.stroke()

    # Head
    circle(ctx, 0, -182, 42, skin)
    ctx.arc(0, -182, 42, 0, math.tau)
    rgba(ctx, INK)
    ctx.set_line_width(4)
    ctx.stroke()
    # Hair
    ctx.arc(0, -192, 42, math.pi * 0.92, math.tau * 0.98)
    ctx.close_path()
    inked(hair, 3)

    # Eyes + Brows
    for side in (-1, 1):
        ex = side * 15
        er = 10 if face in ("panic", "sad") else 8
        circle(ctx, ex, -186, er, WHITE)
        ctx.arc(ex, -186, er, 0, math.tau)
        rgba(ctx, INK)
        ctx.set_line_width(2.5)
        ctx.stroke()
        circle(ctx, ex + 2, -186, 3.8, INK)
        # Brows
        if face == "sad":
            line(ctx, [(ex - 8, -200), (ex + 8, -204)], hair, 4)
        else:
            line(ctx, [(ex - 9, -203), (ex + 9, -201)], hair, 4)

    # Tilak
    rrect(ctx, -3, -208, 6, 16, 3)
    rgba(ctx, SAFF)
    ctx.fill()

    # Mouth
    if face in ("panic", "sad"):
        ctx.arc(0, -158, 12, math.pi + 0.3, -0.3)
        rgba(ctx, INK)
        ctx.set_line_width(3.5)
        ctx.stroke()
    else:
        ctx.arc(0, -166, 13, 0.2, math.pi - 0.2)
        rgba(ctx, INK)
        ctx.set_line_width(3.5)
        ctx.stroke()

    ctx.restore()
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"c": self.cue("CHHOD", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(0.5, d))
        draw_mandir_world(ctx, t, storm=0.95, cam_y=lerp(60, 20, u), zoom=lerp(1.12, 1.04, u))
        ax = lerp(180, 440, u)
        _contact_shadow(ctx, ax, FEET, rx=75, a=0.45)
        ankit_puppet(ctx, ax, FEET - 10, 1.08, t, pose="run", face="determined")
        draw_rain(ctx, t)
        _film_grain(ctx, t)


class Slip(Cued):
    def beats(self, d):
        return {"b": self.cue("BAND", d * 0.6)}

    def events(self, d):
        return [(0.05, "soft_thud"), (self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        draw_mandir_world(ctx, t, storm=0.90, cam_y=90, zoom=1.18)
        _contact_shadow(ctx, 430, FEET, rx=90, a=0.48)
        ankit_puppet(ctx, 430, FEET - 10, 1.08, t, pose="kneel", face="sad")
        glow(ctx, 430, FEET - 160, 95, GOLD_A, 0.45 + 0.25 * math.sin(t * 5))
        draw_rain(ctx, t)
        _film_grain(ctx, t)


class Darshan(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.35), "d": self.cue("DHAAL", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["k"], "shimmer"), (b["d"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_out_back(clamp((t - b["k"] * 0.4) / 0.8))
        draw_mandir_world(ctx, t, storm=lerp(0.85, 0.25, u), cam_y=lerp(80, 0, u), zoom=lerp(1.15, 0.98, u))
        kanha_light(ctx, 560, 560, t, a=0.88 * u)
        # Golden rain-shield dome over Ankit
        ctx.arc(410, FEET - 120, 220 * u, math.pi, 0)
        ctx.set_source_rgba(1.0, 0.85, 0.25, 0.22 * u)
        ctx.fill_preserve()
        rgba(ctx, GOLD_A, 0.75 * u)
        ctx.set_line_width(5)
        ctx.stroke()

        _contact_shadow(ctx, 640, FEET - 40, rx=95, a=0.38 * u)
        dv.group(ctx, u, lambda: adult_krishna(ctx, 640, FEET - 40, 0.78, t, pose="bless", face="sundar", flip=True))
        _contact_shadow(ctx, 370, FEET, rx=85, a=0.45)
        ankit_puppet(ctx, 370, FEET - 10, 1.08, t, pose="namaste" if u > 0.5 else "kneel", face="happy")
        draw_rain(ctx, t, shield_x=410, shield_y=FEET - 120, shield_r=220 * u)
        sparkle_burst(ctx, 560, 620, u, n=16, r=260)
        _film_grain(ctx, t)


class Rise(Cued):
    def beats(self, d):
        return {"h": self.cue("HIMMAT", d * 0.45)}

    def events(self, d):
        return [(0.05, "ghanti"), (self.beats(d)["h"], "shimmer")]

    def draw(self, ctx, t, d):
        draw_mandir_world(ctx, t, storm=0.10, cam_y=0.0, zoom=1.0)
        kanha_light(ctx, 660, 540, t, a=0.85)
        draw_bell(ctx, 520, FEET - 390, t, swing=0.35)
        _contact_shadow(ctx, 680, FEET - 40, rx=95, a=0.40)
        adult_krishna(ctx, 680, FEET - 40, 0.78, t, pose="bless", face="sundar", flip=True)
        _contact_shadow(ctx, 420, FEET, rx=80, a=0.42)
        ankit_puppet(ctx, 420, FEET - 10, 1.08, t, pose="ring", face="happy")
        dv.petals(ctx, t, n=22, a=0.75)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"v": self.cue("VISHWAAS", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["v"], "ghanti")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(0.5, d))
        draw_mandir_world(ctx, t, storm=0.0, cam_y=lerp(0.0, 40.0, u), zoom=lerp(0.96, 1.06, u))
        kanha_light(ctx, 640, 540, t, a=0.92)
        _contact_shadow(ctx, 660, FEET - 40, rx=95, a=0.40)
        adult_krishna(ctx, 660, FEET - 40, 0.78, t, pose="bless", face="sundar", flip=True)
        _contact_shadow(ctx, 360, FEET, rx=80, a=0.42)
        ankit_puppet(ctx, 360, FEET - 10, 1.08, t, pose="namaste", face="happy")
        dv.petals(ctx, t, n=26, a=0.80)
        _film_grain(ctx, t)
        if t > d - 0.42:
            fu = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(fu)


SCENES = [Hook, Slip, Darshan, Rise, Loop]
SCENE_CLASSES = {"hook": Hook, "slip": Slip, "darshan": Darshan, "rise": Rise, "loop": Loop}

UPLOAD = {
    "titles": [
        "Jab Sab Saath Chhod Dein... Tab Kanha Aise Aate Hain! #shorts",
        "Baarish Mein Mandir Bhaagta Raha... Aur Kanha Khud Dhaal Ban Gaye! #shorts",
    ],
    "thumb_text": "KANHA KHUD AAYE!",
    "queries": ["krishna saves devotee", "jab sab saath chhod de krishna", "divya rahasya shorts"],
    "description": (
        "Jab poori duniya saath chhod de aur har raasta band lage, tab Shri Krishna khud apni sharan mein "
        "aaye bhakt ki dhaal bankar aate hain.\n\n"
        "Comment mein RADHE RADHE zaroor likhein!\n\n"
        "#Shorts #ShriKrishna #RadheRadhe #DivyaRahasya"
    ),
    "tags": ["shri krishna", "radhe radhe", "divya rahasya", "krishna bhakti", "sanatan katha"],
    "hashtags": ["#Shorts", "#ShriKrishna", "#DivyaRahasya"],
    "pinned_comment": "Aapko bhi Kanha ji par poora bharosa hai? 🙏 Comment mein RADHE RADHE zaroor likhna!",
}


def thumbnail(ctx):
    draw_mandir_world(ctx, 0.5, storm=0.35, cam_y=20, zoom=1.0)
    kanha_light(ctx, 640, 560, 0.5, a=0.90)
    adult_krishna(ctx, 680, FEET - 40, 0.80, 0.5, pose="bless", face="sundar", flip=True)
    ankit_puppet(ctx, 360, FEET - 10, 1.12, 0.5, pose="namaste", face="happy")
    text(ctx, "JAB SAB SAATH", 540, 210, 108, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "CHHOD DEIN!", 540, 345, 118, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)


if __name__ == "__main__":
    run(__file__)
