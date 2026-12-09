"""Vishnu Mandir Rahasya - "Kalyug Ke Ant Se Pehle..." (~17-20s, 6 fast-cut scenes, seamless loop).

  1. darwaza   - Dark cave/temple: golden darwaza + Sudarshan Chakra zoom toward camera with lightning flash
  2. shakti    - Fast cuts: glowing temple yantra/runes, fire + water together inside dark cave
  3. vaigyanik - Rishi-Muni in Padmasana dhyan inside cave as golden Vishnu light shines above
  4. brahmand  - Rapid zoom into glowing Vishnu idol + spinning cosmic Brahmand (galaxies & stars)
  5. kaaran    - Intense cosmic pulse & Sudarshan Chakra flare on historical twist
  6. loop      - Golden darwaza + lightning flash matching Frame 0 for seamless 100%+ APV loop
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
from core.devta import ell, group  # noqa: F401

from kathas.daadi_morpankh import FEET, kanha_light
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from longform.mahabharat_3_shrap import adult_krishna

GOLD = hexc("#FFD166")
SAFF = hexc("#FF9F1C")
CYAN = hexc("#38BDF8")
FIRE_C = hexc("#FF5400")
WHITE = (1.0, 1.0, 1.0)


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "KALYUG SE PEHLE VISHNU MANDIR KA AAKHIRI DARWAZA RAHASYA"
OUTPUTS = {"edge": "vishnu_mandir_rahasya_short.mp4", "files": "vishnu_mandir_rahasya_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 112
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.12
MAX_GAP = 0.15
KIKI_PAUSE_MS = 100

SOURCES = [
    "Padmanabhaswamy Temple / Vault B mystery & Puranic traditions of sacred hidden vaults.",
    "Traditional Vaishnava lore on Sudarshan Chakra protection and cosmic cycles (Kaliyuga).",
]

SPEC = [
    {
        "key": "darwaza",
        "text": "",
        "visual": "Dark temple cave: golden darwaza and Sudarshan Chakra zoom toward camera with lightning flash",
        "vo": [
            ("punch", [("कलयुग के अंत से पहले,", "KALYUG KE ANT SE PEHLE,"),
                      ("भगवान विष्णु के इस मंदिर का,", "BHAGWAN VISHNU KE IS MANDIR KA,"),
                      ("आखिरी दरवाजा खुलते ही,", "AAKHIRI DARWAZA KHULTE HI,")], 0.03),
        ],
    },
    {
        "key": "shakti",
        "text": "",
        "visual": "Fast cut: glowing temple yantra runes, then fire and water together inside dark cave",
        "vo": [
            ("build", [("पुरानी मान्यताओं के अनुसार,", "PURANI MANYAATAON KE ANUSAAR,"),
                       ("इस जगह आज भी एक ऐसी,", "IS JAGAH AAJ BHI EK AISI,"),
                       ("दिव्य शक्ति छिपी है,", "DIVYA SHAKTI CHHIPI HAI,")], 0.03),
        ],
    },
    {
        "key": "vaigyanik",
        "text": "",
        "visual": "Rishi-Muni in Padmasana dhyan inside sacred cave as golden Vishnu light shines",
        "vo": [
            ("tell", [("जिसे आम इंसान देख भी नहीं सकता,", "JISE AAM INSAAN DEKH BHI NAHI SAKTA,"),
                      ("और वैज्ञानिक भी अंदर जाने से डरते हैं।", "AUR VAIGYANIK BHI ANDAR JAANE SE DARTE HAIN.")], 0.03),
        ],
    },
    {
        "key": "brahmand",
        "text": "",
        "visual": "Rapid zoom into glowing Vishnu idol inside spinning cosmic Brahmand",
        "vo": [
            ("awe", [("क्योंकि जब भी किसी ने,", "KYUNKI JAB BHI KISI NE,"),
                     ("इसका भेद खोलने की कोशिश की,", "ISKA BHED KHOLNE KI KOSHISH KI,")], 0.03),
        ],
    },
    {
        "key": "kaaran",
        "text": "",
        "visual": "Cosmic universe flare and Sudarshan Chakra spinning behind divine silhouette",
        "vo": [
            ("punch", [("तो उसके साथ कुछ ऐसा हुआ,", "TO USKE SAATH KUCH AISA HUA,"),
                       ("जो इतिहास में दर्ज हो गया।", "JO ITIHAS MEIN DARJ HO GAYA.")], 0.03),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Golden darwaza and lightning flash matching Frame 0 for seamless loop",
        "vo": [
            ("punch", [("और इसका सबसे बड़ा कारण है,", "AUR ISKA SABSE BADA KAARAN HAI,"),
                      ("यही कि,", "YAHI KI,")], 0.03),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KALYUG": hexc("#FF6B6B"), "VISHNU": GOLD, "AAKHIRI": GOLD, "DARWAZA": GOLD,
    "DIVYA": GOLD, "SHAKTI": SAFF, "VAIGYANIK": CYAN, "DARTE": hexc("#FF6B6B"),
    "BHED": hexc("#FF6B6B"), "ITIHAS": GOLD, "KAARAN": GOLD, "YAHI": GOLD,
})


def cave_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#05060D"), (0.5, "#111022"), (1.0, "#1E1410")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    # Stone pillars left & right
    for px in (-20, W - 110):
        rrect(ctx, px, 120, 130, H - 200, 12)
        rgba(ctx, hexc("#1A1624"))
        ctx.fill()


def golden_darwaza(ctx, cx, cy, s, t, glow_a=0.8):
    """Mysterious carved golden temple door with Sudarshan Chakra seal."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    # Stone arch
    rrect(ctx, -230, -340, 460, 680, 220)
    rgba(ctx, hexc("#2A2233"))
    ctx.fill_preserve()
    rgba(ctx, GOLD, 0.55)
    ctx.set_line_width(8)
    ctx.stroke()

    # Golden double doors
    for dx in (-185, 5):
        rrect(ctx, dx, -280, 180, 580, 12)
        g = cairo.LinearGradient(dx, -280, dx + 180, 300)
        g.add_color_stop_rgb(0, *hexc("#8A5A12"))
        g.add_color_stop_rgb(0.5, *hexc("#F5B841"))
        g.add_color_stop_rgb(1, *hexc("#6E4208"))
        ctx.set_source(g)
        ctx.fill_preserve()
        rgba(ctx, hexc("#3D2404"))
        ctx.set_line_width(5)
        ctx.stroke()

    # Spinning Sudarshan seal at center
    ctx.save()
    ctx.rotate(t * 2.8)
    circle(ctx, 0, -10, 95, GOLD, 0.22 * glow_a)
    ctx.arc(0, -10, 74, 0, math.tau)
    rgba(ctx, GOLD, 0.95)
    ctx.set_line_width(7)
    ctx.stroke()
    for i in range(12):
        ang = i * math.tau / 12
        ctx.move_to(math.cos(ang) * 42, -10 + math.sin(ang) * 42)
        ctx.line_to(math.cos(ang) * 98, -10 + math.sin(ang) * 98)
    rgba(ctx, GOLD, 0.9)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()
    ctx.restore()


def lightning_bolt(ctx, x0, y0, a=0.8):
    if a <= 0.01:
        return
    ctx.save()
    pts = [(x0, y0), (x0 - 65, y0 + 260), (x0 + 40, y0 + 310), (x0 - 95, y0 + 680), (x0 + 20, y0 + 720), (x0 - 50, y0 + 1080)]
    line(ctx, pts, WHITE, 8, a=a)
    line(ctx, pts, CYAN, 18, a=a * 0.45)
    ctx.restore()


def draw_rishi(ctx, x, y, s, t):
    """Seated Rishi-Muni in Padmasana dhyan with rudraksha & jata."""
    def body(c):
        # Crossed legs
        ell(c, 0, 120, 115, 38)
        rgba(c, hexc("#D97706"))
        c.fill()
        # Torso
        rrect(c, -48, -30, 96, 135, 28)
        rgba(c, hexc("#EA580C"))
        c.fill()
        # Arms in dhyan mudra
        line(c, [(-44, 0), (-72, 65), (-18, 95)], hexc("#C68B59"), 22)
        line(c, [(44, 0), (72, 65), (18, 95)], hexc("#C68B59"), 22)
        # Head + jata bun
        circle(c, 0, -95, 42, hexc("#C68B59"))
        circle(c, 0, -142, 22, hexc("#292524"))
        # Closed serene eyes + tilak
        line(c, [(-18, -96), (-6, -96)], hexc("#1C1917"), 3.5)
        line(c, [(6, -96), (18, -96)], hexc("#1C1917"), 3.5)
        line(c, [(0, -118), (0, -100)], WHITE, 4)

    dv.place(ctx, x, y, s, t, False)
    dv.group(ctx, 1.0, lambda: body(ctx))
    ctx.restore()


def cosmic_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#040212"), (0.5, "#140B38"), (1.0, "#08041C")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    # Swirling stars & nebula rings
    for i in range(28):
        ang = i * 0.45 + t * 0.5
        rad = 80 + (i * 22)
        sx = 540 + math.cos(ang) * rad
        sy = 780 + math.sin(ang) * rad * 1.15
        circle(ctx, sx, sy, 3 + (i % 4), GOLD if i % 3 == 0 else CYAN, 0.65)


# =============================================================================
# Scenes
# =============================================================================
class Darwaza(Cued):
    def beats(self, d):
        return {"f": 0.12}

    def events(self, d):
        return [(0.05, "boom"), (0.18, "zap"), (0.4, "shimmer")]

    def draw(self, ctx, t, d):
        cave_bg(ctx, t)
        zoom = lerp(0.78, 1.18, ease_out_back(clamp(t / 1.4)))
        flash = max(0.0, 1.0 - t / 0.45)
        kanha_light(ctx, 540, 820, t, a=0.75)
        golden_darwaza(ctx, 540, 860, zoom, t, glow_a=0.95)
        lightning_bolt(ctx, 260, 80, a=flash)
        lightning_bolt(ctx, 820, 140, a=flash * 0.8)


class Shakti(Cued):
    def beats(self, d):
        return {"cut": d * 0.48}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["cut"], "boom")]

    def draw(self, ctx, t, d):
        cut = self.beats(d)["cut"]
        cave_bg(ctx, t)
        if t < cut:
            # Cut 1: Glowing geometric sacred Yantra on temple wall
            kanha_light(ctx, 540, 760, t, a=0.85)
            ctx.save()
            ctx.translate(540, 760)
            ctx.rotate(t * 1.2)
            for r in (130, 210, 290):
                ctx.arc(0, 0, r, 0, math.tau)
                rgba(ctx, GOLD, 0.78)
                ctx.set_line_width(5)
                ctx.stroke()
            for rot in (0, math.pi / 3):
                ctx.save()
                ctx.rotate(rot)
                pts = [(0, -240), (208, 120), (-208, 120)]
                line(ctx, pts + [pts[0]], SAFF, 6, a=0.85)
                ctx.restore()
            ctx.restore()
        else:
            # Cut 2: Cave floor + blazing Fire (left) & cascading Water (right)
            rrect(ctx, -40, 1080, W + 80, 260, 0)
            rgba(ctx, hexc("#161118"))
            ctx.fill()
            # Blazing fire tongues (left)
            for i in range(9):
                fx = 240 + math.sin(t * 9 + i * 0.9) * (35 + i * 4)
                fy = 1070 - i * 48
                circle(ctx, fx, fy, 82 - i * 7, FIRE_C, 0.72)
                circle(ctx, fx, fy + 12, 46 - i * 4, GOLD, 0.85)
            # Shimmering waterfall + pool (right)
            g_w = cairo.LinearGradient(780, 380, 780, 1100)
            g_w.add_color_stop_rgba(0, *CYAN, 0.15)
            g_w.add_color_stop_rgba(0.6, *CYAN, 0.65)
            g_w.add_color_stop_rgba(1, *WHITE, 0.80)
            ctx.set_source(g_w)
            rrect(ctx, 735, 380, 110, 710, 24)
            ctx.fill()
            ell(ctx, 790, 1100, 145, 32)
            rgba(ctx, CYAN, 0.65)
            ctx.fill()
            sparkle_burst(ctx, 540, 760, clamp((t - cut) / 0.8), n=12, r=240)


class Vaigyanik(Cued):
    def beats(self, d):
        return {"d": self.cue("DARTE", d * 0.75)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["d"], "ghanti")]

    def draw(self, ctx, t, d):
        cave_bg(ctx, t)
        kanha_light(ctx, 540, 520, t, a=0.88)
        rrect(ctx, -40, 1080, W + 80, 260, 0)
        rgba(ctx, hexc("#161118"))
        ctx.fill()
        draw_rishi(ctx, 540, 920, 1.18, t)
        # Sacred havan glow in front
        circle(ctx, 540, 1080, 52, FIRE_C, 0.55)
        circle(ctx, 540, 1075, 28, GOLD, 0.85)
        sparkle_burst(ctx, 540, 560, clamp(t / 1.0), n=14, r=240)


class Brahmand(Cued):
    def beats(self, d):
        return {"b": self.cue("BHED", d * 0.6)}

    def events(self, d):
        return [(0.04, "boom"), (self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        cosmic_bg(ctx, t)
        sc = lerp(0.68, 0.79, ease_in_out(clamp(t / max(0.5, d))))
        kanha_light(ctx, 540, 680, t, a=0.95)
        adult_krishna(ctx, 540, 1090, sc, t, pose="bless")
        sparkle_burst(ctx, 540, 680, clamp((t - self.beats(d)["b"]) / 0.7), n=16, r=300)


class Kaaran(Cued):
    def beats(self, d):
        return {"i": self.cue("ITIHAS", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["i"], "boom")]

    def draw(self, ctx, t, d):
        cosmic_bg(ctx, t)
        kanha_light(ctx, 540, 720, t, a=0.98)
        adult_krishna(ctx, 540, 1085, 0.78, t, pose="bless")
        sparkle_burst(ctx, 540, 720, clamp(t / 0.8), n=18, r=320)


class Loop(Cued):
    def beats(self, d):
        return {"y": 0.1}

    def events(self, d):
        return [(0.05, "zap")]

    def draw(self, ctx, t, d):
        cave_bg(ctx, t)
        golden_darwaza(ctx, 540, 860, 0.78, t, glow_a=0.95)
        if t > d - 0.5:
            u = clamp((t - (d - 0.5)) / 0.5)
            ctx.push_group()
            Darwaza().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Darwaza, Shakti, Vaigyanik, Brahmand, Kaaran, Loop]
SCENE_CLASSES = {
    "darwaza": Darwaza, "shakti": Shakti, "vaigyanik": Vaigyanik,
    "brahmand": Brahmand, "kaaran": Kaaran, "loop": Loop,
}

UPLOAD = {
    "titles": [
        "Kalyug Se Pehle Khulega Bhagwan Vishnu Ke Mandir Ka Aakhiri Darwaza? #shorts",
        "Is Rahasyamayi Mandir Ke Darwaze Ke Peeche Kya Hai? | Divya Rahasya #shorts",
        "Vaigyanik Bhi Is Mandir Ke Andar Jaane Se Kyun Darte Hain? #shorts",
    ],
    "thumb_text": "AAKHIRI DARWAZA",
    "queries": ["vishnu mandir rahasya", "padmanabhaswamy vault b", "kalyug mandir mystery shorts"],
    "description": (
        "Kalyug ke ant se pehle Bhagwan Vishnu ke is rahasyamayi mandir ka aakhiri darwaza khulte hi kya hoga? "
        "Purani manyataon ke anusaar is gufa aur mandir ke peeche ek aisi divya shakti hai jiske paas jaane se "
        "vaigyanik bhi darte hain.\n\n"
        "Aapke hisaab se is darwaze ke peeche kya chhupa hai? Comment mein likhein!\n\n"
        "#Shorts #VishnuMandir #DivyaRahasya #Mystery #Sanatan"
    ),
    "tags": [
        "vishnu mandir rahasya", "padmanabhaswamy temple", "kalyug secret", "divya rahasya",
        "hindu temple mystery", "youtube shorts",
    ],
    "hashtags": ["#Shorts", "#VishnuMandir", "#DivyaRahasya"],
    "pinned_comment": (
        "Aapko kya lagta hai — kya yeh darwaza sirf divya shakti se khulega ya koi gupth itihas chhupa hai? 🙏 "
        "Comment mein 'Om Namo Bhagavate Vasudevaya' likhein!"
    ),
}


def thumbnail(ctx):
    cave_bg(ctx, 0.2)
    kanha_light(ctx, 540, 820, 0.2, a=0.95)
    golden_darwaza(ctx, 540, 920, 1.02, 0.2, glow_a=1.0)
    lightning_bolt(ctx, 250, 90, a=0.95)
    lightning_bolt(ctx, 830, 130, a=0.85)

    def big(s, y, size, c, sw, max_w=980):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    big("KALYUG SE PEHLE", 215, 115, WHITE, 16)
    big("AAKHIRI DARWAZA?", 355, 135, GOLD, 20)
    text(ctx, "DIVYA RAHASYA", 540, 1560, 42, GOLD, a=0.9)


if __name__ == "__main__":
    run(__file__)
