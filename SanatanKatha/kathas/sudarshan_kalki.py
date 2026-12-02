"""Sudarshan Kalki: Mahabharat ke baad Sudarshan Chakra kahan gayab ho gaya (~35 s, 6 scenes).

Puranic / folk-tradition mystery Short: after Shri Krishna left his mortal body and Dwarka sank into the sea,
no ordinary human could wield the Sudarshan Chakra, so it merged into the earth to return in the hand of
Bhagwan Kalki at the end of Kali Yuga.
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
from core.devta import ell, eye, group, ink, limb, place, shade, sheen, smooth

from kathas.daadi_morpankh import FEET, kanha_light
from kathas.eklavya_krishna import sparkle_burst

TOPIC = "SUDARSHAN CHAKRA KAHAN GAYAB HUA KALKI AVTAR"
OUTPUTS = {"edge": "sudarshan_kalki_short.mp4", "files": "sudarshan_kalki_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 86
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

CHAKRA_GOLD = hexc("#FFD54F")
CHAKRA_FIRE = hexc("#FF8F00")
SEA_DEEP = hexc("#0D2B45")
SEA_FOAM = hexc("#7FC8F8")
KALKI_WHITE = hexc("#F4F7FF")
KALKI_GOLD = hexc("#FFE082")
SKIN_H = hexc("#C88E64")

SOURCES = [
    "Mahabharata (Mausala Parva) & Bhagavata Purana (Skandha 11-12): Shri Krishna's departure from Dwarka and "
    "the submergence of Dwarka under the ocean.",
    "Kalki Purana & popular Sanatan tradition: Sudarshan Chakra awaits Bhagwan Kalki at the end of Kali Yuga "
    "(noted as Puranic/folk tradition in the description).",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Kurukshetra twilight: blazing spinning Sudarshan Chakra hovers above Shri Krishna's golden aura",
        "vo": [
            ("punch", [("महाभारत के बाद जब", "MAHABHARAT KE BAAD JAB"),
                       ("श्री कृष्ण ने अपना शरीर त्यागा", "SHRI KRISHNA NE APNA SHARIR TYAGA"),
                       ("तो उनका सबसे शक्तिशाली अस्त्र", "TO UNKA SABSE SHAKTISHALI ASTRA"),
                       ("सुदर्शन चक्र आखिर कहां गायब हो गया।", "SUDARSHAN CHAKRA AAKHIR KAHAN GAYAB HO GAYA.")], 0.04),
        ],
    },
    {
        "key": "dwarka",
        "text": "",
        "visual": "Dwarka's golden palaces and temple spires sinking beneath surging ocean waves under Krishna's sky aura",
        "vo": [
            ("build", [("पुराणों के अनुसार", "PURANON KE ANUSAAR"),
                       ("जब द्वापर युग का अंत हुआ", "JAB DWAPAR YUG KA ANT HUA"),
                       ("और पूरी द्वारका समुद्र में डूबने लगी।", "AUR POORI DWARKA SAMUDRA MEIN DOOBNE LAGI.")], 0.04),
        ],
    },
    {
        "key": "mortal",
        "text": "",
        "visual": "Blazing Sudarshan Chakra hovers high; two mortal warriors step back in awe unable to hold its divine heat",
        "vo": [
            ("tell", [("तब सुदर्शन चक्र को", "TAB SUDARSHAN CHAKRA KO"),
                      ("कोई भी आम मनुष्य", "KOI BHI AAM MANUSHYA"),
                      ("नहीं संभाल सकता था।", "NAHI SAMBHAL SAKTA THA.")], 0.04),
        ],
    },
    {
        "key": "earth",
        "text": "",
        "visual": "Glowing golden fissure opens in the earth; Sudarshan Chakra descends into divine light below as Kalki's dawn silhouette forms",
        "vo": [
            ("awe", [("तब सुदर्शन चक्र ने स्वयं को", "TAB SUDARSHAN CHAKRA NE SWAYAM KO"),
                     ("धरती के अंदर समाहित कर लिया", "DHARTI KE ANDAR SAMAHIT KAR LIYA"),
                     ("और कहा जाता है कि कलयुग के अंत में", "AUR KAHA JATA HAI KI KALYUG KE ANT MEIN"),
                     ("जब भगवान कल्कि अवतार लेंगे।", "JAB BHAGWAN KALKI AVTAR LENGE.")], 0.04),
        ],
    },
    {
        "key": "kalki",
        "text": "",
        "visual": "Radiant Bhagwan Kalki in white-gold armor raises his hand as the blazing Sudarshan Chakra flies back into his palm",
        "vo": [
            ("punch", [("तभी सुदर्शन चक्र एक बार फिर", "TABHI SUDARSHAN CHAKRA EK BAAR PHIR"),
                       ("उनके हाथ में लौट आएगा।", "UNKE HAATH MEIN LAUT AAYEGA.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Shri Krishna & radiant Kalki aura beside the spinning Sudarshan Chakra; smooth cross-fade loop to Hook",
        "vo": [
            ("awe", [("अगर आप भी सनातन धर्म के", "AGAR AAP BHI SANATAN DHARM KE"),
                     ("इन रहस्यों को मानते हैं", "IN RAHASYON KO MAANTE HAIN"),
                     ("तो कमेंट में जय श्री कृष्ण", "TO COMMENT MEIN JAI SHRI KRISHNA"),
                     ("जरूर लिखें।", "ZAROOR LIKHEN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "MAHABHARAT": hexc("#FF8A80"), "KRISHNA": hexc("#82C4FF"), "SUDARSHAN": CHAKRA_GOLD,
    "CHAKRA": CHAKRA_GOLD, "GAYAB": hexc("#FF8A80"), "DWARKA": CHAKRA_GOLD,
    "SAMUDRA": SEA_FOAM, "DOOBNE": SEA_FOAM, "MANUSHYA": hexc("#FF8A80"),
    "DHARTI": hexc("#69F0AE"), "KALYUG": hexc("#FF8A80"), "KALKI": KALKI_GOLD,
    "LAUT": CHAKRA_GOLD, "SANATAN": CHAKRA_GOLD, "JAI": CHAKRA_GOLD,
})


# =============================================================================
# Visuals & Characters
# =============================================================================
def sudarshan_chakra(ctx, x, y, r, t, a=1.0):
    """Spinning, blazing Sudarshan Chakra with 12 serrated golden blades and divine lotus core."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        glow(ctx, 0, 0, r * 2.5, CHAKRA_FIRE, 0.45)
        glow(ctx, 0, 0, r * 1.5, CHAKRA_GOLD, 0.55)
        ctx.rotate(t * 6.5)

        # 12 serrated blades
        n_blades = 12
        for i in range(n_blades):
            ang = 2 * math.pi * i / n_blades
            ctx.save()
            ctx.rotate(ang)
            smooth(ctx, [(r * 0.72, -r * 0.14), (r * 1.16, -r * 0.04), (r * 1.0, r * 0.16), (r * 0.72, r * 0.12)],
                   k=0.06)
            ink(ctx, CHAKRA_GOLD, 2.5)
            ctx.restore()

        # Outer & inner rings
        circle(ctx, 0, 0, r * 0.82, CHAKRA_FIRE)
        circle(ctx, 0, 0, r * 0.68, CHAKRA_GOLD)
        circle(ctx, 0, 0, r * 0.46, hexc("#FFF6D0"))
        # Spokes
        for i in range(6):
            ang = 2 * math.pi * i / 6
            line(ctx, [(0, 0), (r * 0.68 * math.cos(ang), r * 0.68 * math.sin(ang))], CHAKRA_FIRE, 4)
        circle(ctx, 0, 0, r * 0.18, (1, 1, 1))
        ctx.restore()

    group(ctx, a, draw)


def battlefield_sky(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for at, c in ((0.0, "#0A071A"), (0.45, "#281036"), (0.85, "#6E2326"), (1.0, "#A84A24")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, GROUND + 80)
    ctx.fill()
    dv.stars(ctx, t, n=40, a=0.55)
    kanha_light(ctx, 540, 380, t, a=0.75)

    # Distant hills & ground
    for i in range(5):
        ell(ctx, 180 + i * 240, GROUND - 40, 220, 90)
        rgba(ctx, hexc("#1A0B18"))
        ctx.fill()
    ctx.rectangle(-80, GROUND - 30, W + 160, H - GROUND + 120)
    rgba(ctx, hexc("#1D1014"))
    ctx.fill()


def dwarka_sea_bg(ctx, t, sink_u=0.5):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for at, c in ((0.0, "#061126"), (0.55, "#102C54"), (1.0, "#1D4E78")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    dv.stars(ctx, t, n=45, a=0.6)
    kanha_light(ctx, 540, 340, t, a=0.7)

    # Sinking golden Dwarka palace spires
    sink_y = lerp(0, 220, sink_u)
    ctx.save()
    ctx.translate(0, sink_y)
    for px, pw, ph in ((180, 140, 260), (420, 240, 360), (740, 160, 280)):
        rrect(ctx, px, GROUND - ph, pw, ph + 80, 10)
        ink(ctx, hexc("#C9963B"), 3)
        # Golden shikhara dome
        smooth(ctx, [(px - 10, GROUND - ph), (px + pw / 2, GROUND - ph - 95), (px + pw + 10, GROUND - ph)], k=0.1)
        ink(ctx, CHAKRA_GOLD, 3)
    ctx.restore()

    # Rising ocean waves
    for layer, (wy, col, spd) in enumerate(((GROUND - 140, "#0E3960", 1.8), (GROUND - 70, "#154E80", 2.4),
                                            (GROUND + 20, "#09233D", 3.0))):
        pts = [(-80, H + 80), (-80, wy)]
        for gx in range(-80, W + 120, 80):
            pts.append((gx, wy + 22 * math.sin(gx * 0.015 + t * spd + layer)))
        pts.append((W + 80, H + 80))
        smooth(ctx, pts, k=0.16)
        rgba(ctx, hexc(col), 0.92)
        ctx.fill()


def earth_fissure_bg(ctx, t, open_u=1.0):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for at, c in ((0.0, "#0B1024"), (0.6, "#1E2642"), (1.0, "#3D3136")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, GROUND + 80)
    ctx.fill()
    dv.stars(ctx, t, n=45, a=0.6)
    kanha_light(ctx, 540, 340, t, a=0.55)

    # Earth ground
    ctx.rectangle(-80, GROUND - 35, W + 160, H - GROUND + 120)
    rgba(ctx, hexc("#2A1D17"))
    ctx.fill()
    line(ctx, [(-80, GROUND - 35), (W + 80, GROUND - 35)], hexc("#5D4037"), 6)

    # Glowing fissure in the ground
    fw = 160 * open_u
    glow(ctx, 540, GROUND - 20, 280 * open_u, CHAKRA_GOLD, 0.55)
    ell(ctx, 540, GROUND - 20, fw, 34 * open_u)
    ink(ctx, hexc("#FFF5C0"), 3)


def mortal_warrior(ctx, x, y, s, t, flip=False, a=1.0):
    """Human warrior with proper arms, hands, legs, shoes, shielding eyes in awe."""
    def draw():
        place(ctx, x, y, s, t, flip)
        for side in (-1, 1):
            limb(ctx, [(side * 36, -340), (side * 44, -185), (side * 50, -22)], hexc("#5D2626"), 44)
            ell(ctx, side * 52, -10, 32, 14)
            ink(ctx, hexc("#3A1E14"), 3)

        # Dhoti / waist sash
        rrect(ctx, -84, -378, 168, 52, 12)
        ink(ctx, hexc("#8E3B2E"), 3)
        # Tunic torso
        smooth(ctx, [(-96, -545), (-48, -568), (48, -568), (96, -545), (84, -374), (-84, -374)], k=0.12)
        ink(ctx, hexc("#B5653B"), 3.5)

        # Arms raised shielding eyes from chakra's heat
        Ls, Rs = (-96, -534), (96, -534)
        limb(ctx, [Ls, (-146, -580), (-82, -660)], SKIN_H, 28)
        limb(ctx, [Rs, (148, -455), (168, -370)], SKIN_H, 28)
        for hx, hy in ((-82, -660), (168, -370)):
            ell(ctx, hx, hy, 16, 16)
            ink(ctx, SKIN_H, 2.5)

        # Head
        rrect(ctx, -20, -622, 40, 48, 10)
        ink(ctx, shade(SKIN_H, 0.9), 2.5)
        ell(ctx, 0, -682, 68, 74)
        ink(ctx, SKIN_H, 3.5)
        smooth(ctx, [(-72, -700), (-60, -762), (0, -776), (60, -762), (72, -700), (35, -728), (-35, -728)], k=0.14)
        ink(ctx, hexc("#1D1412"), 3)
        for side in (-1, 1):
            eye(ctx, side * 26, -684, 13, 14, t, look=(0.4, -0.5), iris=hexc("#2C1C14"), skin=SKIN_H, seed=7 + side)
        ell(ctx, 0, -636, 12, 8)
        ink(ctx, hexc("#7A3430"), 2)
        ctx.restore()

    group(ctx, a, draw)


def kalki_avatar(ctx, x, y, s, t, pose="raise", a=1.0):
    """Radiant Bhagwan Kalki in white-gold armor with sword/raised chakra hand & divine halo."""
    def draw():
        place(ctx, x, y, s, t, False)
        glow(ctx, 0, -560, 380, KALKI_GOLD, 0.45)

        # Divine golden chakra halo behind head
        ctx.save()
        ctx.translate(0, -700)
        ctx.rotate(-t * 0.8)
        rgba(ctx, KALKI_GOLD, 0.65)
        ctx.set_line_width(5)
        ctx.arc(0, 0, 125, 0, 2 * math.pi)
        ctx.stroke()
        ctx.restore()

        # Legs in white-gold greaves
        for side in (-1, 1):
            limb(ctx, [(side * 40, -345), (side * 46, -185), (side * 50, -22)], KALKI_WHITE, 46)
            ell(ctx, side * 52, -10, 34, 15)
            ink(ctx, hexc("#D4AF37"), 3)

        # Royal white-gold dhoti & waist belt
        smooth(ctx, [(-92, -375), (92, -375), (108, -120), (-108, -120)], k=0.1)
        ink(ctx, KALKI_WHITE, 3.5)
        rrect(ctx, -90, -384, 180, 26, 6)
        ink(ctx, hexc("#D4AF37"), 3)

        # Armored torso
        smooth(ctx, [(-108, -552), (-54, -578), (54, -578), (108, -552), (90, -374), (-90, -374)], k=0.12)
        ink(ctx, KALKI_WHITE, 3.5)
        line(ctx, [(-65, -540), (0, -470), (65, -540)], hexc("#D4AF37"), 8)
        sheen(ctx, -35, -495, 30, 44, 0.2)

        # Arms
        Ls, Rs = (-108, -540), (108, -540)
        if pose == "raise":
            # Right arm raised to receive Sudarshan Chakra; left holds divine sword
            limb(ctx, [Rs, (165, -660), (195, -790)], hexc("#7AB0FF"), 30)
            ell(ctx, 195, -795, 18, 18)
            ink(ctx, hexc("#7AB0FF"), 2.5)
            limb(ctx, [Ls, (-152, -460), (-170, -365)], hexc("#7AB0FF"), 30)
            ell(ctx, -170, -365, 18, 18)
            ink(ctx, hexc("#7AB0FF"), 2.5)
            # Glowing sword in left hand
            line(ctx, [(-170, -365), (-220, -140)], hexc("#E8F4FF"), 12)
            line(ctx, [(-192, -375), (-148, -355)], hexc("#D4AF37"), 10)
        else:
            limb(ctx, [Rs, (150, -460), (140, -370)], hexc("#7AB0FF"), 30)
            limb(ctx, [Ls, (-150, -460), (-140, -370)], hexc("#7AB0FF"), 30)

        # Head + royal mukut
        rrect(ctx, -22, -622, 44, 48, 10)
        ink(ctx, hexc("#6BA0F0"), 2.5)
        ell(ctx, 0, -684, 70, 74)
        ink(ctx, hexc("#7AB0FF"), 3.5)
        # Crown
        smooth(ctx, [(-68, -736), (-46, -826), (0, -860), (46, -826), (68, -736)], k=0.06)
        ink(ctx, CHAKRA_GOLD, 3)
        for side in (-1, 1):
            eye(ctx, side * 26, -684, 14, 15, t, look=(0.0, 0.0), iris=hexc("#1A237E"), skin=hexc("#7AB0FF"), seed=5 + side)
        smooth(ctx, [(-18, -636), (0, -626), (18, -636)], k=0.2)
        rgba(ctx, hexc("#1A237E"))
        ctx.set_line_width(3.5)
        ctx.stroke()
        ctx.restore()

    group(ctx, a, draw)


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def beats(self, d):
        return {"gayab": self.cue("GAYAB", d * 0.72)}

    def events(self, d):
        b = getattr(self, "b", None) or self.beats(d)
        return [(0.15, "whoosh", 0.55), (b["gayab"], "shimmer", 0.65)]

    def draw(self, ctx, t, d):
        battlefield_sky(ctx, t)
        dv.krishna(ctx, 350, FEET, 0.74, t, pose="bless", look=(0.5, -0.2))
        u = clamp(t / max(d, 0.1))
        cx = lerp(740, 790, u)
        cy = lerp(690, 560, u)
        sudarshan_chakra(ctx, cx, cy, 118, t, a=1.0 - 0.35 * u)


class DwarkaSinks(Cued):
    def beats(self, d):
        return {"doob": self.cue("DOOBNE", d * 0.65)}

    def events(self, d):
        return [(0.2, "boom", 0.55)]

    def draw(self, ctx, t, d):
        u = clamp(t / max(d, 0.1))
        dwarka_sea_bg(ctx, t, sink_u=u)
        sudarshan_chakra(ctx, 540, 440, 105, t)


class MortalAwe(Cued):
    def beats(self, d):
        return {"sambhal": self.cue("SAMBHAL", d * 0.5)}

    def events(self, d):
        return [(0.15, "whoosh", 0.45)]

    def draw(self, ctx, t, d):
        battlefield_sky(ctx, t)
        sudarshan_chakra(ctx, 540, 450, 128, t)
        mortal_warrior(ctx, 270, FEET, 0.72, t, flip=False)
        mortal_warrior(ctx, 810, FEET, 0.72, t, flip=True)


class EarthMerge(Cued):
    def beats(self, d):
        return {"kalki": self.cue("KALKI", d * 0.75)}

    def events(self, d):
        b = getattr(self, "b", None) or self.beats(d)
        return [(0.2, "shimmer", 0.6), (b["kalki"], "ghanti", 0.55)]

    def draw(self, ctx, t, d):
        u = clamp(t / max(d, 0.1))
        earth_fissure_bg(ctx, t, open_u=clamp(u * 1.4))
        cy = lerp(480, FEET - 10, min(1.0, u * 1.25))
        ca = 1.0 - clamp((u - 0.55) / 0.3)
        sudarshan_chakra(ctx, 540, cy, 108, t, a=ca)
        sparkle_burst(ctx, 540, FEET - 20, t, n=12)
        if u > 0.55:
            kalki_avatar(ctx, 540, FEET, 0.66, t, pose="stand", a=clamp((u - 0.55) / 0.35) * 0.65)


class KalkiReturns(Cued):
    def beats(self, d):
        return {"laut": self.cue("LAUT", d * 0.55)}

    def events(self, d):
        b = getattr(self, "b", None) or self.beats(d)
        return [(b["laut"], "shimmer", 0.75), (b["laut"] + 0.1, "boom", 0.45)]

    def draw(self, ctx, t, d):
        b = getattr(self, "b", None) or self.beats(d)
        battlefield_sky(ctx, t)
        kalki_avatar(ctx, 480, FEET, 0.75, t, pose="raise")
        u = clamp(t / max(b["laut"], 0.3))
        cx = lerp(540, 480 + 195 * 0.75, u)
        cy = lerp(FEET - 20, FEET - 795 * 0.75, u)
        sudarshan_chakra(ctx, cx, cy, 92, t)
        if t >= b["laut"]:
            sparkle_burst(ctx, 480 + 195 * 0.75, FEET - 795 * 0.75, t - b["laut"], n=14)


class CtaScene(Cued):
    def beats(self, d):
        return {"krishna": self.cue("KRISHNA", d * 0.65)}

    def events(self, d):
        return [(0.15, "ghanti", 0.6)]

    def draw(self, ctx, t, d):
        battlefield_sky(ctx, t)
        dv.krishna(ctx, 350, FEET, 0.74, t, pose="bless", look=(0.5, 0.0))
        sudarshan_chakra(ctx, 730, 620, 125, t)
        sparkle_burst(ctx, 730, 620, t, n=12)
        if t > d - 0.45 and d > 0.6:
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENES = [Hook, DwarkaSinks, MortalAwe, EarthMerge, KalkiReturns, CtaScene]
SCENE_CLASSES = {
    "hook": Hook, "dwarka": DwarkaSinks, "mortal": MortalAwe,
    "earth": EarthMerge, "kalki": KalkiReturns, "cta": CtaScene,
}

UPLOAD = {
    "titles": [
        "Shri Krishna Ke Baad Sudarshan Chakra Kahan Gayab Ho Gaya? #shorts #jaishrikrishna",
        "Mahabharat Ke Baad Sudarshan Chakra Kiske Paas Hai? Kalki Avtar Ka Rahasya! #shorts",
        "Dwarka Doobne Ke Baad Kahan Chhupa Sudarshan Chakra? #shorts #sanatandharm",
    ],
    "thumb_text": "SUDARSHAN CHAKRA KAHAN GAYA?",
    "queries": [
        "sudarshan chakra kahan gaya",
        "kalki avatar sudarshan chakra",
        "mahabharat ke baad sudarshan chakra",
    ],
    "description": (
        "Puranic aur Sanatan parampara ke anusaar: Jab Dwapar Yug ke ant mein Shri Krishna ne apna sharir "
        "tyaga aur Dwarka samudra mein doobne lagi, tab Sudarshan Chakra dharti mein samahit ho gaya — aur "
        "Kalyug ke ant mein Bhagwan Kalki ke haath mein laut aayega.\n\n"
        "#Shorts #JaiShriKrishna #SudarshanChakra #KalkiAvatar #DivyaRahasya"
    ),
    "tags": [
        "sudarshan chakra", "kalki avatar", "shri krishna", "mahabharat rahasya",
        "dwarka rahasya", "divya rahasya", "jai shri krishna",
    ],
    "hashtags": ["#Shorts", "#JaiShriKrishna", "#DivyaRahasya"],
    "pinned_comment": (
        "Kya aapko lagta hai Sudarshan Chakra abhi bhi dharti ke neeche surakshit hai, ya Bhagwan Kalki ke "
        "janm ke saath hi prakat hoga? 🙏 Comment mein JAI SHRI KRISHNA zaroor likhein!"
    ),
}


def thumbnail(ctx):
    battlefield_sky(ctx, 0.5)
    dv.krishna(ctx, 320, FEET, 0.76, 0.5, pose="bless", look=(0.6, 0.0))
    sudarshan_chakra(ctx, 730, 740, 165, 0.5)
    text(ctx, "SUDARSHAN CHAKRA", 540, 185, 86, CHAKRA_GOLD, font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "AAKHIR KAHAN GAYA?", 540, 295, 68, (1.0, 1.0, 1.0), font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "DIVYA RAHASYA", 540, 1800, 40, CHAKRA_GOLD, a=0.85)
