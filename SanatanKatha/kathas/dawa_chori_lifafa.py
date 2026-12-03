"""Dawa Ke Paise Chori (Karm Aur Kripa): maa's medicine money is stolen, the chemist refuses, the son cries at
Kanha ji's mandir; the pujari hands him an envelope "a little boy left this for someone in need" - inside: the full
money and a mor-pankh (~23 s, 6 scenes, payoff last, no spoken CTA). Kalpanik prerak katha.

  1. chori    - Temple steps: a thief runs off with his wallet, empty pocket; golden Shri Krishna stands behind him
  2. dukan    - Chemist counter: he offers the parcha, the chemist shakes his head and pulls the medicine back
  3. mandir   - He runs into the dusk temple, folded hands, tears; bell rings on "bachao"
  4. pujari   - The pujari walks in and puts an envelope in his hands
  5. balak    - The pujari points at the sanctum door: golden flashback of a little boy leaving the envelope
  6. lifafa   - Close-up: envelope opens, full notes fan out, a glowing mor-pankh rises, Krishna smiles (loop)

Usage (from SanatanKatha/):
  python make.py dawa_chori_lifafa --preview
  python make.py dawa_chori_lifafa --kiki-split --check-voice
  python make.py dawa_chori_lifafa --engine files
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo  # noqa: F401

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back
import core.devta as dv
from core.devta import ell

from kathas.daadi_morpankh import FEET, GOLDEN, bell, papa
from kathas.daadi_morpankh import temple_bg as dusk_temple
from kathas.beti_fees import lifafa, steps_bg, bal_kanha
from kathas.kanha_batua import chemist_bg, counter, dawa, parcha
from kathas.kanha_aakhri_bus import young_man, morpankh_prop
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from longform.mahabharat_3_shrap import adult_krishna

TOPIC = "KARM AUR KRIPA DAWA KE PAISE CHORI PUJARI LIFAFA BALAK MORPANKH"
OUTPUTS = {"edge": "dawa_chori_lifafa_short.mp4", "files": "dawa_chori_lifafa_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 76
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45

GOLD_A = hexc("#FFD54F")
YS = 0.76                  # the son
PS = 0.74                  # the pujari

SOURCES = [
    "Kalpanik prerak katha (original fictional faith story, Karm Aur Kripa series).",
    "Mor-pankh as Shri Krishna's sign: Krishna is Mor-mukut-dhari in Bhagavata tradition.",
]

SPEC = [
    {
        "key": "chori",
        "text": "",
        "visual": "Temple steps: a thief runs off with the wallet, son shows an empty pocket; golden Krishna behind him",
        "vo": [
            ("build", [("माँ की दवा के पैसे चोरी हुए", "MAA KI DAWA KE PAISE CHORI HUE"),
                       ("तो भी कान्हा ने बेटे को", "TO BHI KANHA NE BETE KO"),
                       ("अकेला नहीं छोड़ा।", "AKELA NAHI CHHODA.")], 0.04),
        ],
    },
    {
        "key": "dukan",
        "text": "",
        "visual": "Chemist counter: son holds out the parcha, chemist shakes head and pulls the medicine back",
        "vo": [
            ("tell", [("दुकान वाले ने बिना पैसे", "DUKAAN WALE NE BINA PAISE"),
                      ("दवा देने से मना कर दिया।", "DAWA DENE SE MANA KAR DIYA.")], 0.04),
        ],
    },
    {
        "key": "mandir",
        "text": "",
        "visual": "Dusk temple: son runs in crying, folds hands before Kanha ji's murti, temple bell rings",
        "vo": [
            ("low", [("बेटा रोता हुआ मंदिर पहुंचा", "BETA ROTA HUA MANDIR PAHUNCHA"),
                     ("और बोला कान्हा", "AUR BOLA KANHA"),
                     ("अब तुम ही बचाओ।", "AB TUM HI BACHAO.")], 0.04),
        ],
    },
    {
        "key": "pujari",
        "text": "",
        "visual": "Pujari walks up and places an envelope in the son's hands",
        "vo": [
            ("tell", [("तभी पुजारी जी ने", "TABHI PUJARI JI NE"),
                      ("एक लिफाफा दिया", "EK LIFAFA DIYA")], 0.04),
        ],
    },
    {
        "key": "balak",
        "text": "",
        "visual": "Pujari points to the sanctum door: golden flashback of a little boy leaving the envelope",
        "vo": [
            ("awe", [("और बोले एक छोटा बालक", "AUR BOLE EK CHHOTA BAALAK"),
                     ("ये किसी जरूरतमंद के लिए", "YE KISI JAROORATMAND KE LIYE"),
                     ("दे गया।", "DE GAYA.")], 0.04),
        ],
    },
    {
        "key": "lifafa",
        "text": "",
        "visual": "Close-up: envelope opens, full notes fan out, glowing mor-pankh rises, Shri Krishna smiles; loop",
        "vo": [
            ("punch", [("लिफाफा खोला तो उसमें", "LIFAFA KHOLA TO USMEIN"),
                       ("पूरे पैसे थे", "POORE PAISE THE"),
                       ("और एक मोरपंख।", "AUR EK MORPANKH.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "DAWA": hexc("#69F0AE"), "CHORI": hexc("#FF8A80"), "KANHA": hexc("#82C4FF"), "AKELA": GOLD_A,
    "MANA": hexc("#FF8A80"), "MANDIR": GOLD_A, "BACHAO": GOLD_A, "PUJARI": GOLD_A, "LIFAFA": GOLD_A,
    "BAALAK": hexc("#82C4FF"), "POORE": hexc("#69F0AE"), "MORPANKH": hexc("#4FC3F7"),
})


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def krishna_a(ctx, x, y, s, t, pose="bless", flip=False, a=1.0):
    """Shri Krishna (new sundar face) as a golden translucent presence."""
    if a <= 0:
        return
    glow(ctx, x, y - 560 * s, 300 * s, GOLDEN, 0.35 * a)
    ctx.push_group()
    adult_krishna(ctx, x, y, s, t, pose=pose, flip=flip)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def tears(ctx, x, y, t, a=1.0):
    for i in range(2):
        u = (t * 0.9 + i * 0.5) % 1
        for side in (-1, 1):
            ell(ctx, x + side * 15, y + 60 * u, 4, 6)
            rgba(ctx, hexc("#BFE6FF"), a * (1 - u))
            ctx.fill()


def thief(ctx, x, t):
    """Dark running silhouette with the stolen wallet (no face)."""
    dv.silhouette(ctx, lambda: young_man(ctx, x, FEET, 0.70, t * 1.6, pose="walk", mood="worried", flip=False),
                  c=hexc("#1A1420"), a=0.95)
    rrect(ctx, x + 70, FEET - 520, 54, 38, 6)
    rgba(ctx, hexc("#5A3A22"))
    ctx.fill()


def golden_vignette(ctx, x, y, r, a):
    if a <= 0:
        return
    g = cairo.RadialGradient(x, y, r * 0.2, x, y, r)
    g.add_color_stop_rgba(0, 1.0, 0.85, 0.45, 0.45 * a)
    g.add_color_stop_rgba(1, 1.0, 0.85, 0.45, 0.0)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, math.tau)
    ctx.fill()


# =============================================================================
# Scenes
# =============================================================================
class Chori(Cued):
    def beats(self, d):
        return {"chori": self.cue("CHORI", d * 0.2), "kanha": self.cue("KANHA", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(b["chori"], "whoosh", 0.5), (b["kanha"], "shimmer", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        steps_bg(ctx, t, glow_a=0.3 + 0.4 * clamp((t - b["kanha"]) / 0.6))
        k = clamp((t - b["kanha"]) / 0.6)
        krishna_a(ctx, 760, FEET + 40, 0.80, t, pose="bless", flip=True, a=0.15 + 0.75 * k)
        run = clamp((t - 0.05) / 1.4)
        if run < 1:
            thief(ctx, lerp(560, 1250, ease_in_out(run)), t)
        young_man(ctx, 300, FEET, YS, t, pose="empty_pocket", mood="worried" if k < 1 else "pray",
                  look=(0.8, 0.0) if run < 1 else (0.4, -0.3))
        sparkle_burst(ctx, 560, 700, clamp((t - b["kanha"]) / 1.0), n=12, r=200)


class Dukan(Cued):
    def beats(self, d):
        return {"mana": self.cue("MANA", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "dingdong", 0.35), (b["mana"], "soft_thud", 0.55)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        chemist_bg(ctx, t)                                          # Kanha ji's picture on the wall
        papa(ctx, 790, FEET - 120, 0.70, t, pose="stand", mood="neutral", flip=True)
        nay = clamp((t - b["mana"]) / 0.9)
        shake = 0.0
        if 0 < nay < 1:                                             # chemist shakes his head 'no'
            shake = 10 * math.sin(nay * math.pi * 6)
        counter(ctx, 790)
        dawa(ctx, lerp(610, 860, ease_in_out(nay)), FEET - 420, s=1.3, glow_a=0.4 * (1 - nay))   # medicine pulled back
        young_man(ctx, 300 + shake * 0.2, FEET, YS, t, pose="offer_pay" if nay < 0.3 else "empty_pocket",
                  mood="worried", look=(0.7, -0.1))
        if nay < 0.3:
            parcha(ctx, 455, FEET - 560, ang=0.2, s=1.0)


class Mandir(Cued):
    def beats(self, d):
        return {"bola": self.cue("BOLA", d * 0.45), "bachao": self.cue("BACHAO", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["bachao"], "ghanti", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        dusk_temple(ctx, t)
        ring = clamp((t - b["bachao"]) / 0.3) * math.exp(-max(0.0, t - b["bachao"]) * 2.5)
        bell(ctx, 880, 520, t, ring=ring)
        glow(ctx, 720, 950, 260, GOLDEN, 0.25 + 0.35 * clamp((t - b["bachao"]) / 0.5))
        walk = clamp(t / max(0.6, b["bola"] - 0.1))
        x = lerp(-120, 420, ease_in_out(walk))
        young_man(ctx, x, FEET, YS, t, pose="walk" if walk < 1 else "namaste",
                  mood="worried" if walk < 1 else "pray", look=(0.6, -0.3))
        if walk >= 1:
            tears(ctx, x, FEET - 690 * YS - 40, t)


class Pujari(Cued):
    def beats(self, d):
        return {"lifafa": self.cue("LIFAFA", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "ghanti", 0.3), (b["lifafa"], "pop", 0.4)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        dusk_temple(ctx, t)
        enter = clamp(t / 0.8)
        px = lerp(1150, 760, ease_in_out(enter))
        dv.brahmin(ctx, px, FEET, PS, t, pose="ask", mood="smile", look=(-0.6, 0.0), flip=True)
        give = clamp((t - b["lifafa"]) / 0.6)
        hx0, hy0 = px - 262 * PS, FEET - 440 * PS                  # pujari's open palm
        hx1, hy1 = 420 + 10, FEET - 510 * YS                        # son's folded hands
        ex, ey = lerp(hx0, hx1, ease_in_out(give)), lerp(hy0, hy1, ease_in_out(give)) - 30 * math.sin(math.pi * give)
        young_man(ctx, 420, FEET, YS, t, pose="namaste" if give < 0.9 else "hold_med", mood="pray",
                  look=(0.7, -0.2))
        lifafa(ctx, ex, ey, s=0.55, glow_a=0.3 * give)


class Balak(Cued):
    def beats(self, d):
        return {"balak": self.cue("BAALAK", d * 0.2), "de": self.cue("DE GAYA", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(b["balak"], "shimmer", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        dusk_temple(ctx, t)
        fb = clamp((t - b["balak"]) / 0.5)                          # golden flashback at the sanctum door
        golden_vignette(ctx, 720, 860, 380, fb)
        if fb > 0:
            walk = clamp((t - b["balak"]) / max(0.8, b["de"] - b["balak"]))
            bal_kanha(ctx, lerp(760, 640, walk), FEET - 40, 0.58, t, pose="hold" if walk < 0.85 else "wave",
                      flip=True, a=0.8 * fb, divine=0.9, envelope=walk < 0.85)
            if walk >= 0.85:
                lifafa(ctx, 610, FEET - 60, s=0.4, glow_a=0.8 * fb)
        dv.brahmin(ctx, 920, FEET, PS, t, pose="point" if t > 0.3 else "ask", mood="smile", look=(-0.6, -0.2),
                   flip=True)
        young_man(ctx, 260, FEET, YS, t, pose="hold_med", mood="worried" if fb < 1 else "pray", look=(0.8, -0.3))
        lifafa(ctx, 260 + 0, FEET - 450 * YS, s=0.5)


class Lifafa(Cued):
    def beats(self, d):
        return {"khola": self.cue("KHOLA", d * 0.15), "paise": self.cue("PAISE", d * 0.45),
                "mor": self.cue("MORPANKH", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["khola"], "pop", 0.4), (b["paise"], "kaching", 0.45), (b["mor"], "shimmer", 0.75)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        dusk_temple(ctx, t)
        rgba(ctx, hexc("#1A0A10"), 0.45)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        mor = clamp((t - b["mor"]) / 0.7)
        krishna_a(ctx, 720, FEET + 60, 0.84, t, pose="bless", flip=True, a=0.25 + 0.7 * mor)
        op = clamp((t - b["khola"]) / 0.5)
        notes = clamp((t - b["paise"]) / 0.6)
        lifafa(ctx, 330, 1080, s=1.5, open_=op, notes=notes, glow_a=0.4 + 0.6 * mor)
        if mor > 0:
            k = ease_out_back(mor)
            morpankh_prop(ctx, 330, lerp(1000, 780, k), 1.0 + 0.4 * k, t, ang=-0.25)
            sparkle_burst(ctx, 330, 780, mor, n=16, r=220)
            dv.petals(ctx, t, n=18, seed=5, a=mor)
        if t > d - 0.45 and d > 0.6:                                # loop into frame 0
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Chori().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENES = [Chori, Dukan, Mandir, Pujari, Balak, Lifafa]
SCENE_CLASSES = {"chori": Chori, "dukan": Dukan, "mandir": Mandir, "pujari": Pujari, "balak": Balak,
                 "lifafa": Lifafa}

UPLOAD = {
    "titles": [
        "Maa Ki Dawa Ke Paise Chori Hue... Phir Mandir Mein Kanha Ne Bheja Lifafa #shorts",
        "Aakhri Dawa Ke Paise Chori Hue... Phir Kanha Ne Bachaya #shorts",
        "Pujari Ne Diya Lifafa... Andar Paise Aur Ek Morpankh #shorts",
    ],
    "thumb_text": "DAWA KE PAISE CHORI... PHIR KANHA",
    "queries": [
        "kanha miracle story hindi",
        "krishna bhakt kahani shorts",
        "maa ki dawa kahani",
    ],
    "description": (
        "Kanha miracle story: maa ki dawa ke paise chori ho gaye, dukan wale ne mana kar diya... beta rota hua "
        "Kanha ji ke mandir pahuncha. Tabhi pujari ji ne ek lifafa diya - ek chhota balak kisi zarooratmand ke "
        "liye de gaya tha. Andar poore paise the aur ek morpankh.\n\n"
        "Kalpanik prerak katha - mehnat aur bharosa saath chalte hain.\n\n"
        "Aapke hisaab se ye sanyog tha ya Kanha ki kripa? Comment mein batayein.\n\n"
        "#Shorts #JaiShriKrishna #Kanha #DivyaRahasya #KrishnaMiracle"
    ),
    "tags": [
        "kanha miracle story", "krishna bhakt kahani", "jai shri krishna", "maa ki dawa",
        "morpankh", "divya rahasya", "karm aur kripa", "kalpanik prerak katha",
    ],
    "hashtags": ["#Shorts", "#JaiShriKrishna", "#DivyaRahasya"],
    "pinned_comment": (
        "Aapko kya lagta hai - wo chhota balak sirf ek sanyog tha, ya khud Kanha? 🦚 "
        "Apna jawab likho... aur jo Kanha par bharosa rakhta hai, wo 'Jai Shri Krishna' zaroor likhe 🙏"
    ),
}


def thumbnail(ctx):
    dusk_temple(ctx, 0.5)
    rgba(ctx, hexc("#1A0A10"), 0.35)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    krishna_a(ctx, 760, FEET + 40, 0.84, 0.5, pose="bless", flip=True, a=0.9)
    young_man(ctx, 300, FEET, YS, 0.5, pose="hold_med", mood="pray", look=(0.8, -0.3))
    lifafa(ctx, 300, FEET - 450 * YS, s=0.7, open_=1.0, notes=1.0, glow_a=0.8)
    morpankh_prop(ctx, 520, 820, 1.3, 0.5, ang=-0.25)
    text(ctx, "DAWA KE PAISE CHORI...", 540, 170, 70, (1.0, 1.0, 1.0), font=CAPTION_FONT, stroke=(0, 0, 0),
         stroke_w=16)
    text(ctx, "PHIR KANHA NE BHEJA LIFAFA", 540, 270, 62, GOLD_A, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "DIVYA RAHASYA", 540, 1800, 40, GOLD_A, a=0.85)
