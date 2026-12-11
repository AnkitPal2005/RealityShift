"""Bhakt Kannappa Nayanar: Mahadev ne ek shikari ko apna sabse bada bhakt kaise banaya (~23s, 5 scenes, seamless loop).

  1. hook     - Forest clearing: Kannappa kneeling in awe before glowing Shivling, faint Mahadev aura above
  2. seva     - Dawn forest: Kannappa offering forest flowers & water to Shivling, Mahadev smiling in aura
  3. pariksha - Dramatic twilight: Shivling eye glows with tears, priest shocked behind, Kannappa raises arrow
  4. arpit    - Golden divine burst: Kannappa offers golden light, Mahadev appears in full glory blessing him
  5. loop     - Radiant Mahadev blessing Kannappa in namaste, golden petals, cross-fading into Scene 1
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
from core.devta import circle, ell, eye, group, halo, hand, ink, limb, line, place, sheen, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from kathas.mahadev_ganga import mahadev
from kathas.mandir_seedhi_mahadev import shivling


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "MAHADEV AUR SHIKARI BHAKT KANNAPPA NAYANAR"
OUTPUTS = {"edge": "mahadev_shikari_kannappa_short.mp4", "files": "mahadev_shikari_kannappa_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 84
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.42
MAX_GAP = 0.25
KIKI_PAUSE_MS = 150

SOURCES = [
    "Shiva Purana / Periya Puranam (Kannappa Nayanar / Thinnappan of Srikalahasti).",
    "Traditional Shaiva bhakti katha: pure devotion (bhava) over ritualistic pride.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Forest clearing: Kannappa kneeling in awe before glowing Shivling, faint Mahadev aura above",
        "vo": [
            ("build", [("महादेव के लिए,", "MAHADEV KE LIYE,"),
                       ("इस शिकारी ने,", "IS SHIKARI NE,"),
                       ("अपनी आंखें अर्पित कर दीं।", "APNI AANKHEIN ARPIT KAR DEEN.")], 0.04),
        ],
    },
    {
        "key": "seva",
        "text": "",
        "visual": "Dawn forest: Kannappa offering flowers to Shivling, Mahadev smiling in golden aura",
        "vo": [
            ("tell", [("कन्नप्पा को कोई मंत्र,", "KANNAPPA KO KOI MANTRA,"),
                      ("नहीं आता था,", "NAHI AATA THA,"),
                      ("पर उसकी भक्ति सच्ची थी।", "PAR USKI BHAKTI SACHCHI THI.")], 0.04),
        ],
    },
    {
        "key": "pariksha",
        "text": "",
        "visual": "Dramatic twilight: Shivling eye glows with tears, priest shocked behind, Kannappa raises arrow",
        "vo": [
            ("low", [("जब महादेव ने परीक्षा ली,", "JAB MAHADEV NE PARIKSHA LI,"),
                       ("तो शिवलिंग की आंख से,", "TO SHIVLING KI AANKH SE,"),
                       ("आंसू बहने लगे।", "AANSU BAHNE LAGE.")], 0.04),
        ],
    },
    {
        "key": "arpit",
        "text": "",
        "visual": "Golden divine burst: Kannappa offers eye light, Mahadev appears in full glory blessing him",
        "vo": [
            ("awe", [("कन्नप्पा ने बिना सोचे,", "KANNAPPA NE BINA SOCHE,"),
                     ("अपनी आंख अर्पित की,", "APNI AANKH ARPIT KI,"),
                     ("तो महादेव प्रकट हुए।", "TO MAHADEV PRAKAT HUE.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Radiant Mahadev blessing Kannappa in namaste, golden petals, seamless loop into Scene 1",
        "vo": [
            ("punch", [("महादेव ने दिखा दिया,", "MAHADEV NE DIKHA DIYA,"),
                       ("वे सिर्फ प्रेम देखते हैं,", "WE SIRF PREM DEKHTE HAIN,"),
                       ("और इसी प्रेम से,", "AUR ISI PREM SE,")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
GOLD_M = hexc("#FFD54F")
CYAN_M = hexc("#82C4FF")
SAFF_M = hexc("#FF9E40")
HOT = hot_words({
    "MAHADEV": CYAN_M, "SHIKARI": SAFF_M,
    "AANKHEIN": GOLD_M, "AANKH": GOLD_M, "ARPIT": GOLD_M,
    "KANNAPPA": SAFF_M, "BHAKTI": GOLD_M, "SACHCHI": hexc("#69F0AE"),
    "PARIKSHA": hexc("#FF8A80"), "SHIVLING": CYAN_M,
    "PRAKAT": GOLD_M, "PREM": GOLD_M,
})


def forest_bg(ctx, t, mood="dawn"):
    """Rich layered forest clearing with sky gradient, moon/sun disc, hills, and trees."""
    if mood == "tense":
        stops = ((0.0, "#120B24"), (0.45, "#2C183D"), (0.78, "#4A2334"), (1.0, "#1B1218"))
    elif mood == "divine":
        stops = ((0.0, "#0D1B3E"), (0.45, "#273C75"), (0.78, "#7B4B2A"), (1.0, "#241812"))
    else:
        stops = ((0.0, "#132145"), (0.45, "#3E3263"), (0.78, "#8F4F38"), (1.0, "#231B16"))

    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    dv.stars(ctx, t, n=50, a=0.55 if mood == "tense" else 0.35)
    disc_c = hexc("#FFD599") if mood != "tense" else hexc("#C8D8FF")
    glow(ctx, 540, 340, 260, disc_c, 0.25)
    circle(ctx, 540, 340, 86, disc_c, 0.85)

    # Layered hills
    dv.hill(ctx, 200, FEET - 280, 750, 260, hexc("#1D192B"))
    dv.hill(ctx, 880, FEET - 240, 720, 230, hexc("#261E2E"))
    dv.hill(ctx, 540, FEET - 140, 1250, 180, hexc("#1A261D"))

    # Forest tree silhouettes on edges
    for tx, th in ((60, 540), (1020, 560)):
        rrect(ctx, tx - 26, FEET - th, 52, th, 12)
        rgba(ctx, hexc("#1B1410"))
        ctx.fill()
        for cx, cy, cr in ((tx, FEET - th, 145), (tx - 70, FEET - th + 65, 110), (tx + 70, FEET - th + 65, 110)):
            circle(ctx, cx, cy, cr, hexc("#13281A"), 0.95)

    # Ground clearing
    g2 = cairo.LinearGradient(0, FEET - 40, 0, H)
    g2.add_color_stop_rgb(0, *hexc("#2B3B24"))
    g2.add_color_stop_rgb(1, *hexc("#131810"))
    ctx.set_source(g2)
    ctx.rectangle(-80, FEET - 20, W + 160, H - FEET + 100)
    ctx.fill()

    # Floating fireflies / spiritual embers
    for i in range(14):
        fx = (120 + i * 73 + math.sin(t * 0.9 + i) * 35) % W
        fy = 420 + ((i * 89 + t * 28) % 700)
        circle(ctx, fx, fy, 4 + (i % 3), GOLD_M, 0.35 + 0.3 * math.sin(t * 2.5 + i))


def kannappa(ctx, x, y, s, t, pose="stand", mood="devout", look=(0.0, 0.0), flip=False, a=1.0):
    """Rustic tribal hunter Kannappa: NO crown, headband topknot, quiver, bow/arrow, leaf-brown dhoti."""
    def draw():
        place(ctx, x, y, s, t, flip)
        skin = hexc("#B97A4E")
        hair = hexc("#1B1512")
        cloth = hexc("#6D4C41")
        leaf_c = hexc("#3E6B38")

        # Quiver on back
        ctx.save()
        ctx.translate(-55, -520)
        ctx.rotate(-0.28)
        rrect(ctx, -20, -110, 40, 170, 8)
        ink(ctx, hexc("#4E342E"))
        for ax in (-8, 0, 8):
            line(ctx, [(ax, -110), (ax, -155)], hexc("#D7CCC8"), 4)
            circle(ctx, ax, -158, 6, hexc("#E57373"))
        ctx.restore()

        # Legs (kneeling or standing)
        if pose in ("kneel", "namaste"):
            limb(ctx, [(-38, -240), (-70, -110), (-15, -20)], skin, 36)
            limb(ctx, [(38, -240), (65, -110), (15, -20)], skin, 36)
        else:
            limb(ctx, [(-42, -260), (-48, -130), (-45, -15)], skin, 36)
            limb(ctx, [(42, -260), (48, -130), (45, -15)], skin, 36)

        # Rustic Dhoti
        smooth(ctx, [(-75, -340), (75, -340), (88, -140), (0, -120), (-88, -140)])
        ink(ctx, cloth)
        # Leaf belt accent
        rrect(ctx, -78, -350, 156, 26, 8)
        ink(ctx, leaf_c)

        # Torso
        smooth(ctx, [(-92, -520), (92, -520), (72, -335), (-72, -335)])
        ink(ctx, skin)
        sheen(ctx, -18, -445, 36, 48, 0.14)
        # Rudraksha mala with connecting cord
        mala_pts = [(-48, -515), (-24, -468), (0, -455), (24, -468), (48, -515)]
        line(ctx, mala_pts, hexc("#3E2723"), 4)
        for mx, my in mala_pts:
            circle(ctx, mx, my, 7, hexc("#5D4037"))

        # Arms by pose
        Ls, Rs = (-88, -500), (88, -500)
        if pose == "namaste":
            limb(ctx, [Ls, (-95, -420), (-14, -445)], skin, 30)
            limb(ctx, [Rs, (95, -420), (14, -445)], skin, 30)
            hand(ctx, 0, -445, skin, 22)
        elif pose == "offer":
            limb(ctx, [Ls, (-110, -430), (-20, -400)], skin, 30)
            limb(ctx, [Rs, (130, -450), (175, -490)], skin, 30)
            hand(ctx, 175, -490, skin, 20)
            circle(ctx, 185, -512, 16, SAFF_M)
        elif pose == "arrow":
            limb(ctx, [Ls, (-120, -440), (-75, -380)], skin, 30)
            limb(ctx, [Rs, (130, -540), (65, -625)], skin, 30)
            hand(ctx, 65, -625, skin, 18)
            # Arrow pointing up-left toward own eye (devotion sacrifice, zero gore)
            line(ctx, [(120, -605), (38, -640)], GOLD_M, 6)
            glow(ctx, 38, -640, 28, GOLD_M, 0.65)
        else:
            limb(ctx, [Ls, (-115, -420), (-105, -330)], skin, 30)
            limb(ctx, [Rs, (115, -420), (105, -330)], skin, 30)
            hand(ctx, -105, -330, skin, 18)
            hand(ctx, 105, -330, skin, 18)
            dv.bow(ctx, -120, -640, -240, -65)

        # Head + topknot (NO crown!)
        ell(ctx, 0, -630, 62, 72)
        ink(ctx, skin)
        sheen(ctx, -16, -655, 24, 30, 0.14)
        # Topknot hair + rustic headband
        ell(ctx, 0, -708, 34, 28)
        ink(ctx, hair)
        rrect(ctx, -60, -682, 120, 18, 6)
        ink(ctx, hexc("#8D4B24"))

        # Brows & Eyes
        for side in (-1, 1):
            eye(ctx, side * 24, -632, 14, 16, t, look=look, iris=hexc("#2C1A10"), seed=5)
            if mood == "intense":
                line(ctx, [(side * 10, -652), (side * 38, -660)], hair, 5)
            else:
                line(ctx, [(side * 10, -656), (side * 38, -654)], hair, 4)

        # Mouth
        if mood == "intense":
            ell(ctx, 0, -592, 14, 7)
            rgba(ctx, hexc("#5A1A1A"))
            ctx.fill()
        else:
            ctx.move_to(-14, -594)
            ctx.curve_to(-5, -588, 5, -588, 14, -594)
            ctx.set_line_width(4)
            rgba(ctx, hexc("#4A2018"))
            ctx.stroke()

        ctx.restore()
    group(ctx, a, draw)


def _shivling_eye_glow(ctx, x, y, t, tear=0.0, gold=0.0):
    """Glowing third-eye / teardrop light on the Shivling."""
    if tear > 0:
        glow(ctx, x + 28, y - 165, 55, hexc("#FF6E6E"), 0.55 * tear)
        ell(ctx, x + 28, y - 165, 14, 9)
        rgba(ctx, hexc("#FF8A80"), 0.9 * tear)
        ctx.fill()
        # Flowing tear light line
        drop_y = (t * 95) % 85
        circle(ctx, x + 28, y - 150 + drop_y, 7, hexc("#FFCDD2"), 0.85 * tear)
    if gold > 0:
        glow(ctx, x + 28, y - 165, 80, GOLD_M, 0.75 * gold)
        circle(ctx, x + 28, y - 165, 14, GOLD_M, 0.95 * gold)


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def beats(self, d):
        return {"a": self.cue("AANKHEIN", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["a"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["a"]) / 0.5)
        forest_bg(ctx, t, mood="dawn")
        _contact_shadow(ctx, 330, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 730, FEET, rx=115, a=0.45)
        mahadev(ctx, 540, FEET - 120, 0.74, t, pose="bless", a=0.35 + 0.15 * u)
        shivling(ctx, 730, FEET - 10, s=1.25, glow_a=0.85)
        _shivling_eye_glow(ctx, 730, FEET - 10, t, gold=0.55 + 0.35 * u)
        kannappa(ctx, 330, FEET - 10, 0.72, t, pose="namaste", mood="devout", look=(0.7, -0.2))
        sparkle_burst(ctx, 730, FEET - 220, u, n=14, r=210)
        _film_grain(ctx, t)


class Seva(Cued):
    def beats(self, d):
        return {"b": self.cue("BHAKTI", d * 0.68)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["b"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["b"]) / 0.6)
        forest_bg(ctx, t, mood="dawn")
        _contact_shadow(ctx, 350, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 740, FEET, rx=115, a=0.45)
        mahadev(ctx, 740, FEET - 140, 0.74, t, pose="bless", a=0.45 + 0.25 * u)
        shivling(ctx, 740, FEET - 10, s=1.25, glow_a=0.88)
        kannappa(ctx, 350, FEET - 10, 0.72, t, pose="offer", mood="devout", look=(0.7, 0.0))
        dv.petals(ctx, t, n=22, a=0.65)
        _film_grain(ctx, t)


class Pariksha(Cued):
    def beats(self, d):
        return {"p": self.cue("PARIKSHA", d * 0.30), "a": self.cue("AANSU", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["a"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tu = clamp((t - b["a"]) / 0.5)
        forest_bg(ctx, t, mood="tense")
        _rim_edge(ctx, 740, 920, 260, hexc("#FF8A80"), 0.28)
        _contact_shadow(ctx, 210, FEET, rx=75, a=0.35)
        _contact_shadow(ctx, 430, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 760, FEET, rx=115, a=0.45)
        dv.brahmin(ctx, 210, FEET - 10, 0.68, t, pose="stand", mood="shock", look=(0.7, 0.0))
        mahadev(ctx, 760, FEET - 140, 0.72, t, pose="meditate", a=0.24, flip=True)
        shivling(ctx, 760, FEET - 10, s=1.25, glow_a=0.75)
        _shivling_eye_glow(ctx, 760, FEET - 10, t, tear=0.4 + 0.6 * tu)
        kannappa(ctx, 430, FEET - 10, 0.72, t, pose="arrow" if tu > 0.3 else "stand", mood="intense", look=(0.7, 0.0))
        _film_grain(ctx, t)


class Arpit(Cued):
    def beats(self, d):
        return {"a": self.cue("ARPIT", d * 0.38), "m": self.cue("MAHADEV", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(b["a"], "shimmer"), (b["m"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        mu = clamp((t - b["m"]) / 0.75)
        forest_bg(ctx, t, mood="divine")
        _rim_edge(ctx, 720, 740, 320, GOLD_M, 0.35)
        _contact_shadow(ctx, 320, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 720, FEET, rx=115, a=0.45)
        shivling(ctx, 540, FEET - 10, s=1.15, glow_a=0.95)
        _shivling_eye_glow(ctx, 540, FEET - 10, t, gold=1.0)
        mahadev(ctx, 720, FEET - 10, 0.76, t, pose="bless", a=lerp(0.25, 1.0, mu), flip=True)
        kannappa(ctx, 320, FEET - 10, 0.72, t, pose="namaste" if mu > 0.2 else "arrow", mood="devout", look=(0.7, -0.2))
        sparkle_burst(ctx, 720, 700, mu, n=18, r=280)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"p": self.cue("PREM", d * 0.50)}

    def events(self, d):
        return [(self.beats(d)["p"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        pu = clamp((t - b["p"]) / 0.65)
        forest_bg(ctx, t, mood="divine")
        _rim_edge(ctx, 700, 740, 310, CYAN_M, 0.34)
        _contact_shadow(ctx, 320, FEET, rx=95, a=0.42)
        _contact_shadow(ctx, 700, FEET, rx=115, a=0.45)
        shivling(ctx, 520, FEET - 10, s=1.15, glow_a=0.95)
        mahadev(ctx, 700, FEET - 10, 0.76, t, pose="bless", flip=True)
        kannappa(ctx, 320, FEET - 10, 0.72, t, pose="namaste", mood="devout", look=(0.7, -0.2))
        dv.petals(ctx, t, n=28, a=0.75)
        sparkle_burst(ctx, 540, 680, pu, n=14, r=250)
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Hook, Seva, Pariksha, Arpit, Loop]
SCENE_CLASSES = {"hook": Hook, "seva": Seva, "pariksha": Pariksha, "arpit": Arpit, "loop": Loop}

UPLOAD = {
    "titles": [
        "Mahadev Ke Liye Shikari Ne Apni Aankhein De Deen! | Bhakt Kannappa #shorts",
        "Mahadev Ne Ek Shikari Ko Apna Sabse Bada Bhakt Kaise Banaya? #shorts",
        "Na Mantra, Na Pooja... Phir Bhi Mahadev Khud Prakat Hue! | Kannappa #shorts",
    ],
    "thumb_text": "SHIKARI KI BHAKTI",
    "queries": ["bhakt kannappa story mahadev", "mahadev aur shikari ki kahani", "shiva devotee kannappa"],
    "description": (
        "Bhakt Kannappa Nayanar ki kahani (Shiva Purana / Periya Puranam). Ek anpadh shikari ko koi ved-mantra nahi "
        "aate the, par jab Mahadev ne uski pariksha li to usne bina soche apni aankhein arpit kar deen!\n\n"
        "Vedon ka gyan bada hai ya ek bhakt ka sachcha prem? Comment mein HAR HAR MAHADEV likhein!\n\n"
        "#Shorts #Mahadev #HarHarMahadev #Kannappa #DivyaRahasya"
    ),
    "tags": [
        "bhakt kannappa", "mahadev aur shikari", "har har mahadev",
        "shiva bhakti story", "kannappa nayanar", "divya rahasya", "sanatan katha",
    ],
    "hashtags": ["#Shorts", "#Mahadev", "#DivyaRahasya"],
    "pinned_comment": (
        "Vedon ka gyan bada hai, ya ek bhakt ka sachcha prem? 🙏 "
        "Apni raay likho aur comment mein HAR HAR MAHADEV zaroor likhna!"
    ),
}


def thumbnail(ctx):
    forest_bg(ctx, 0.5, mood="divine")
    _contact_shadow(ctx, 320, FEET, rx=100, a=0.45)
    _contact_shadow(ctx, 740, FEET, rx=120, a=0.45)
    shivling(ctx, 540, FEET - 10, s=1.20, glow_a=0.95)
    _shivling_eye_glow(ctx, 540, FEET - 10, 0.5, tear=0.8)
    kannappa(ctx, 320, FEET - 10, 0.78, 0.5, pose="arrow", mood="intense", look=(0.7, 0.0))
    mahadev(ctx, 740, FEET - 10, 0.78, 0.5, pose="bless", flip=True)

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
    big("SHIKARI NE", 205, 118, (1.0, 1.0, 1.0), 15)
    big("AANKH DE DI!", 345, 132, GOLD_M, 20)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_M, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
