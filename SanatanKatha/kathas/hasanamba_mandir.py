"""Hasanamba Mandir: Bharat ka woh mandir jiska darwaza saal mein sirf ek baar khulta hai (~27s, 6 scenes).

  1. dwar      - Ancient locked temple doors with heavy chains at dusk, Maa Devi's golden aura above
  2. tala      - Giant brass lock & spinning 12-month sun/moon cycle, Maa Devi glowing inside
  3. diya      - Inside dark sanctum: earthen diya burning brightly after 1 year under Maa Devi's gaze
  4. phool     - Fresh flower garlands, falling petals, steaming prasad bowl, amazed pujari & Maa Devi
  5. hasanamba - Grand temple doors open wide revealing radiant Maa Hasanamba in Karnataka
  6. cta       - Close-up Maa Hasanamba Abhaya darshan + debate CTA, seamless loop into Scene 1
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


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "HASANAMBA MANDIR KA DARWAJA JO SAAL MEIN SIRF EK BAAR KHULTA HAI"
OUTPUTS = {"edge": "hasanamba_mandir_short.mp4", "files": "hasanamba_mandir_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 106
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

GOLD_A = hexc("#FFD54F")
SAFF = hexc("#FF9933")
STONE_L = hexc("#9E7B56")
STONE_D = hexc("#5A422B")
WOOD_M = hexc("#5E3219")
WOOD_D = hexc("#381C0C")
IRON_C = hexc("#2E3440")
BRASS_C = hexc("#D4A024")

SOURCES = [
    "Hasanamba Temple, Hassan, Karnataka — opens once a year during Ashwayuja / Diwali for ~7-10 days.",
    "Traditional belief & local temple accounts: the earthen lamp lit before closing remains burning and flowers/naivedya stay fresh when reopened the following year.",
]

SPEC = [
    {
        "key": "dwar",
        "text": "",
        "visual": "Ancient temple doors locked with heavy iron chains at twilight; Maa Devi's golden aura shines above",
        "vo": [
            ("build", [("भारत का एक ऐसा रहस्यमयी मंदिर,", "BHARAT KA EK AISA RAHASYAMAYI MANDIR,"),
                       ("जिसका दरवाजा साल में सिर्फ एक बार खुलता है।", "JISKA DARWAJA SAAL MEIN SIRF EK BAAR KHULTA HAI.")], 0.04),
        ],
    },
    {
        "key": "tala",
        "text": "",
        "visual": "Heavy brass lock on temple doors with fast-spinning 12-month sun and moon cycle; Devi glow inside",
        "vo": [
            ("tell", [("दिवाली पर पूजा के बाद,", "DIWALI PAR PUJA KE BAAD,"),
                      ("इसे पूरे एक साल के लिए बंद कर दिया जाता है।", "ISE POORE EK SAAL KE LIYE BAND KAR DIYA JATA HAI.")], 0.04),
        ],
    },
    {
        "key": "diya",
        "text": "",
        "visual": "Dark locked sanctum illuminated by a single blazing earthen diya under Maa Devi's divine presence",
        "vo": [
            ("awe", [("पर जब एक साल बाद पट खुलते हैं,", "PAR JAB EK SAAL BAAD PAT KHULTE HAIN,"),
                     ("तो अंदर का दिया तब भी जलता मिलता है।", "TO ANDAR KA DIYA TAB BHI JALTA MILTA HAI.")], 0.04),
        ],
    },
    {
        "key": "phool",
        "text": "",
        "visual": "Fresh garlands, falling petals, steaming prasad bowl, amazed priest and radiant Maa Devi",
        "vo": [
            ("awe", [("और चढ़ाए हुए फूल बिल्कुल ताजा रहते हैं,", "AUR CHADHAYE HUE PHOOL BILKUL TAJA REHTE HAIN,"),
                     ("जिसे विज्ञान भी नहीं समझ पाया।", "JISE VIGYAN BHI NAHI SAMAJH PAYA.")], 0.04),
        ],
    },
    {
        "key": "hasanamba",
        "text": "",
        "visual": "Grand Hasanamba temple doors open wide in golden light revealing Maa Hasanamba in Karnataka",
        "vo": [
            ("awe", [("यह कर्नाटक का मां हसनम्बा मंदिर है,", "YEH KARNATAKA KA MAA HASANAMBA MANDIR HAI,"),
                     ("जो अटूट आस्था और भक्ति का प्रतीक है।", "JO ATOOT AASTHA AUR BHAKTI KA PRATEEK HAI.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Close-up radiant Maa Hasanamba Abhaya darshan with glowing diya and petals; seamless loop",
        "vo": [
            ("punch", [("क्या आप इस मंदिर के दर्शन करना चाहेंगे,", "KYA AAP IS MANDIR KE DARSHAN KARNA CHAHENGE,"),
                       ("कमेंट में जय माता दी जरूर लिखें।", "COMMENT MEIN JAI MATA DI ZAROOR LIKHEIN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "MANDIR": GOLD_A, "RAHASYAMAYI": SAFF, "DARWAJA": SAFF, "SAAL": GOLD_A, "SIRF": hexc("#FF8A80"),
    "DIWALI": GOLD_A, "BAND": hexc("#FF8A80"), "DIYA": GOLD_A, "JALTA": SAFF,
    "PHOOL": hexc("#69F0AE"), "TAJA": hexc("#69F0AE"), "VIGYAN": hexc("#82C4FF"),
    "KARNATAKA": GOLD_A, "HASANAMBA": GOLD_A, "MAA": GOLD_A, "AASTHA": GOLD_A,
    "BHAKTI": GOLD_A, "DARSHAN": GOLD_A, "JAI": GOLD_A, "MATA": GOLD_A,
})


# =============================================================================
# Props & Backgrounds
# =============================================================================
def devi_a(ctx, x, y, s, t, pose="bless", a=1.0, aura=True):
    """dv.devi with opacity for translucent divine presence."""
    if a <= 0.01:
        return
    if a >= 0.999:
        dv.devi(ctx, x, y, s, t, pose=pose, aura=aura)
        return
    ctx.push_group()
    dv.devi(ctx, x, y, s, t, pose=pose, aura=aura)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def temple_arch_bg(ctx, t, night=0.7):
    """Ancient South-Indian stone temple backdrop with warm torches."""
    dv.sky(ctx, hexc("#140C24"), hexc("#321A40"), hexc("#5B2B3A"), 0.55)
    if night > 0.2:
        dv.stars(ctx, t, n=50, a=night * 0.7)
    # Temple stone gopuram silhouette in distance
    ctx.move_to(220, GROUND)
    ctx.line_to(320, 420)
    ctx.line_to(760, 420)
    ctx.line_to(860, GROUND)
    ctx.close_path()
    rgba(ctx, STONE_D, 0.92)
    ctx.fill()
    for tier, (y0, w0) in enumerate(((420, 440), (350, 340), (285, 240), (230, 140))):
        rrect(ctx, 540 - w0 / 2, y0, w0, 58, 6)
        rgba(ctx, STONE_L if tier % 2 == 0 else STONE_D)
        ctx.fill()
    # Kalash on top
    dv.gem(ctx, 540, 200, 18, GOLD_A)
    # Stone courtyard floor
    ctx.rectangle(-80, GROUND - 30, W + 160, H - GROUND + 120)
    rgba(ctx, hexc("#3A2B22"))
    ctx.fill()
    line(ctx, [(-80, GROUND - 30), (W + 80, GROUND - 30)], STONE_L, 5)


def heavy_doors(ctx, x, y, open_amt=0.0, locked=True, t=0.0):
    """Carved wooden temple doors with optional heavy iron chains and brass lock."""
    ctx.save()
    ctx.translate(x, y)
    # Stone door frame
    rrect(ctx, -235, -520, 470, 520, 14)
    rgba(ctx, STONE_D)
    ctx.fill()
    rrect(ctx, -205, -490, 410, 490, 8)
    rgba(ctx, hexc("#120A08"))
    ctx.fill()
    if open_amt > 0.05:
        glow(ctx, 0, -250, 320 * open_amt, GOLD_A, 0.55 * open_amt)
    # Left & right wooden panels
    for side in (-1, 1):
        w_panel = 202 * (1.0 - 0.82 * open_amt)
        px = -202 if side == -1 else 202 - w_panel
        rrect(ctx, px, -488, w_panel, 488, 4)
        rgba(ctx, WOOD_M)
        ctx.fill()
        rrect(ctx, px + 10, -470, max(4, w_panel - 20), 450, 4)
        rgba(ctx, WOOD_D)
        ctx.stroke()
        # Brass studs
        if w_panel > 50:
            for sy in (-410, -310, -210, -110):
                circle(ctx, px + w_panel * 0.5, sy, 8, BRASS_C)
    if locked and open_amt < 0.15:
        # Heavy iron chains across doors
        for cy, ang in ((-300, 0.12), (-230, -0.10)):
            ctx.save()
            ctx.translate(0, cy)
            ctx.rotate(ang)
            line(ctx, [(-210, 0), (210, 0)], IRON_C, 14)
            for lx in range(-180, 181, 36):
                ell(ctx, lx, 0, 14, 9)
                rgba(ctx, hexc("#525C6E"))
                ctx.set_line_width(4)
                ctx.stroke()
            ctx.restore()
        # Giant brass lock in center
        pulse = 1.0 + 0.03 * math.sin(t * 4.0)
        ctx.save()
        ctx.translate(0, -260)
        ctx.scale(pulse, pulse)
        ctx.arc(0, -22, 28, math.pi, 0)
        rgba(ctx, BRASS_C)
        ctx.set_line_width(11)
        ctx.stroke()
        rrect(ctx, -38, -22, 76, 70, 12)
        rgba(ctx, BRASS_C)
        ctx.fill()
        circle(ctx, 0, 6, 9, WOOD_D)
        ctx.rectangle(-4, 6, 8, 22)
        rgba(ctx, WOOD_D)
        ctx.fill()
        ctx.restore()
    ctx.restore()


def prasad_bowl(ctx, x, y, t):
    """Brass bowl with warm steaming rice/naivedya and flower garland."""
    ctx.save()
    ctx.translate(x, y)
    # Brass bowl
    ctx.move_to(-85, -35)
    ctx.curve_to(-75, 25, 75, 25, 85, -35)
    ctx.close_path()
    rgba(ctx, BRASS_C)
    ctx.fill()
    ell(ctx, 0, -35, 85, 22)
    rgba(ctx, hexc("#FFF6E0"))
    ctx.fill()
    # Steam wisps
    for i in range(3):
        sx = -30 + i * 30 + 8 * math.sin(t * 2.5 + i)
        sy = -65 - ((t * 35 + i * 20) % 55)
        ell(ctx, sx, sy, 10, 18)
        rgba(ctx, hexc("#FFFFFF"), 0.35)
        ctx.fill()
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Dwar(Cued):
    def beats(self, d):
        return {"k": self.cue("DARWAJA", d * 0.55)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["k"], "thud")]

    def draw(self, ctx, t, d):
        temple_arch_bg(ctx, t, night=0.75)
        kanha_light(ctx, 540, 420, t, a=0.55)
        devi_a(ctx, 540, 560, 0.52, t, pose="bless", a=0.42)
        heavy_doors(ctx, 540, GROUND - 30, open_amt=0.0, locked=True, t=t)
        dv.diya(ctx, 210, GROUND - 30, 0.8, t)
        dv.diya(ctx, 870, GROUND - 30, 0.8, t)


class Tala(Cued):
    def beats(self, d):
        return {"b": self.cue("BAND", d * 0.65)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["b"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        temple_arch_bg(ctx, t, night=0.85)
        # Spinning sun/moon orbit showing 1 full year passing
        ang = t * 3.8
        ox, oy = 540 + 340 * math.cos(ang), 470 + 180 * math.sin(ang)
        dv.sun_disc(ctx, ox, oy, 46, t, a=0.9, rays=10)
        circle(ctx, 540 - 340 * math.cos(ang), 470 - 180 * math.sin(ang), 34, hexc("#E6ECFF"))
        devi_a(ctx, 250, FEET - 40, 0.70, t, pose="bless", a=0.48)
        heavy_doors(ctx, 640, GROUND - 30, open_amt=0.0, locked=True, t=t)
        sparkle_burst(ctx, 640, 890, clamp((t - b["b"]) / 0.8), n=10, r=160)


class Diya(Cued):
    def beats(self, d):
        return {"j": self.cue("JALTA", d * 0.70)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["j"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        dv.sky(ctx, hexc("#0A0612"), hexc("#1B0F26"), hexc("#2E1818"), 0.6)
        ctx.rectangle(-80, GROUND - 30, W + 160, H - GROUND + 120)
        rgba(ctx, hexc("#241812"))
        ctx.fill()
        glow(ctx, 540, 860, 460, GOLD_A, 0.55 + 0.12 * math.sin(t * 4.0))
        devi_a(ctx, 350, FEET - 30, 0.76, t, pose="bless", a=0.72)
        # Giant glowing earthen diya in sanctum
        dv.diya(ctx, 730, FEET - 20, 2.3, t)
        sparkle_burst(ctx, 730, FEET - 160, clamp((t - b["j"]) / 0.8), n=14, r=210)


class Phool(Cued):
    def beats(self, d):
        return {"p": self.cue("TAJA", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["p"], "shimmer"), (d * 0.72, "pop")]

    def draw(self, ctx, t, d):
        temple_arch_bg(ctx, t, night=0.35)
        kanha_light(ctx, 340, 520, t, a=0.75)
        devi_a(ctx, 310, FEET - 20, 0.76, t, pose="bless", a=0.88)
        dv.brahmin(ctx, 770, FEET - 20, 0.76, t, pose="namaste", mood="smile", flip=True)
        prasad_bowl(ctx, 540, FEET - 25, t)
        dv.petals(ctx, t, n=36, seed=7)


class Hasanamba(Cued):
    def beats(self, d):
        return {"h": self.cue("HASANAMBA", d * 0.65)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["h"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        open_u = ease_in_out(clamp(t / 0.9))
        temple_arch_bg(ctx, t, night=0.25)
        kanha_light(ctx, 540, 520, t, a=0.95)
        heavy_doors(ctx, 540, GROUND - 30, open_amt=open_u, locked=False, t=t)
        dv.devi(ctx, 540, FEET - 20, 0.78, t, pose="bless", aura=True)
        dv.diya(ctx, 210, FEET - 20, 1.0, t)
        dv.diya(ctx, 870, FEET - 20, 1.0, t)
        dv.petals(ctx, t, n=30, seed=11)
        sparkle_burst(ctx, 540, 560, clamp((t - b["h"]) / 0.8), n=16, r=270)


class Cta(Cued):
    def beats(self, d):
        return {"m": self.cue("MATA", d * 0.72)}

    def events(self, d):
        return [(self.beats(d)["m"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        dv.sky(ctx, hexc("#2A0C1E"), hexc("#5B1A30"), hexc("#9E4728"), 0.55)
        ctx.rectangle(-80, GROUND - 30, W + 160, H - GROUND + 120)
        rgba(ctx, hexc("#3A2418"))
        ctx.fill()
        kanha_light(ctx, 540, 500, t, a=0.95)
        dv.devi(ctx, 540, FEET - 10, 0.84, t, pose="bless", aura=True)
        dv.diya(ctx, 220, FEET - 15, 1.2, t)
        dv.diya(ctx, 860, FEET - 15, 1.2, t)
        dv.petals(ctx, t, n=28, seed=3)
        sparkle_burst(ctx, 540, 560, clamp((t - b["m"]) / 0.7), n=14, r=240)
        if t > d - 0.45:
            u = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Dwar().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Dwar, Tala, Diya, Phool, Hasanamba, Cta]
SCENE_CLASSES = {
    "dwar": Dwar,
    "tala": Tala,
    "diya": Diya,
    "phool": Phool,
    "hasanamba": Hasanamba,
    "cta": Cta,
}

UPLOAD = {
    "titles": [
        "Saal Mein Sirf Ek Baar Khulta Hai Ye Mandir! Hasanamba Temple Mystery #shorts",
        "1 Saal Band Mandir Mein Diya Kaise Jalta Rehta Hai? Maa Hasanamba #shorts",
        "Bharat Ka Rahasyamayi Mandir Jahan Phool 1 Saal Taaja Rehte Hain #shorts",
    ],
    "thumb_text": "1 SAAL BAND... PHIR BHI JALTA DIYA!",
    "queries": [
        "hasanamba temple mystery hindi",
        "mandir jo saal mein ek baar khulta hai",
        "bharat ke rahasyamayi mandir shorts",
    ],
    "description": (
        "Karnataka ke Hassan mein sthit Maa Hasanamba Mandir ke darwaze saal mein sirf ek baar Diwali ke "
        "samay khulte hain. Pooja ke baad mandir ko poore ek saal ke liye band kar diya jata hai, lekin jab "
        "agale saal darwaze khulte hain to andar jalaya gaya mitti ka diya tab bhi jalta milta hai, phool "
        "taaja rehte hain aur prasad garam milta hai.\n\n"
        "Aapko kya lagta hai — ye Maa Hasanamba ki divya kripa hai ya koi prachin gupt vigyan? Comment "
        "mein 'Jai Mata Di' likhkar apni rai zaroor batayein.\n\n"
        "#Shorts #HasanambaTemple #DivyaRahasya #TempleMystery #JaiMataDi"
    ),
    "tags": [
        "hasanamba temple mystery", "saal mein ek baar khulne wala mandir", "bharat ke rahasyamayi mandir",
        "karnataka temple mystery", "divya rahasya", "jai mata di", "hindu temple secrets", "mandir rahasya",
    ],
    "hashtags": ["#Shorts", "#DivyaRahasya", "#TempleMystery"],
    "pinned_comment": (
        "1 saal band rehne ke baad bhi diya jalta hai aur phool taaja rehte hain — aapko kya lagta hai, "
        "ye Maa Hasanamba ki kripa hai ya koi gupt vigyan? Comment mein 'Jai Mata Di' likhkar batayein!"
    ),
}


def thumbnail(ctx):
    """High-CTR vertical Shorts thumbnail: locked glowing temple door + Maa Devi aura + bold text."""
    temple_arch_bg(ctx, 0.5, night=0.80)
    kanha_light(ctx, 540, 560, 0.5, a=0.85)
    heavy_doors(ctx, 360, GROUND - 30, open_amt=0.0, locked=True, t=0.5)
    dv.devi(ctx, 760, FEET - 10, 0.84, 0.5, pose="bless", aura=True)
    dv.diya(ctx, 360, GROUND - 30, 1.3, 0.5)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 540)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.82)
    g.add_color_stop_rgba(0.75, 0, 0, 0, 0.55)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 540)
    ctx.fill()
    big("SAAL MEIN SIRF", 185, 100, (1.0, 1.0, 1.0), 15)
    big("1 BAAR KHULTA HAI!", 330, 130, GOLD_A, 20)

    rrect(ctx, 90, 1260, 900, 230, 34)
    rgba(ctx, hexc("#8E151B"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1260, 900, 230, 34)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("HASANAMBA MANDIR", 1365, 96, (1.0, 1.0, 1.0), 14, max_w=820)
    big("DIVYA RAHASYA", 1450, 56, GOLD_A, 10, max_w=820)


if __name__ == "__main__":
    run(__file__)
