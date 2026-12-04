"""Karm Aur Kripa / Jab Bhagwan Bhes Badal Ke Aaye - Interview Ke Joote & Kanha (~28s, 6 scenes).

  1. interview - Poor boy walking with file & worn-out shoes, golden Shri Krishna watching over him
  2. baarish   - Rain falls, shoe sole splits open, boy panics checking his watch under Krishna's aura
  3. prarthana - Under a tree, boy closes eyes and prays to Kanha; golden aura expands
  4. mochi     - Kind elderly cobbler (Kanha in disguise) smiles and hands him clean new shoes
  5. morpankh  - Boy returns happy after interview; cobbler vanished, only a glowing mor-pankh remains
  6. cta       - Boy bows to glowing mor-pankh beside radiant Shri Krishna, seamless loop into Scene 1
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

from kathas.daadi_morpankh import FEET, kanha_light, room_bg
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import (
    GOLD_A,
    HAIR_M,
    MAN_S,
    MAN_Y,
    PANT_M,
    SAFF,
    SHIRT_D,
    SHIRT_M,
    SKIN_M,
    _closed_eyes,
    krishna_a,
)
from longform.mahabharat_3_shrap import _adult_head, _anat_arm, _anat_leg, _grad_poly, adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "INTERVIEW KE LIYE JOOTE PHATE THE KANHA NE BHEJA FARISHTA"
OUTPUTS = {"edge": "interview_joote_kanha_short.mp4", "files": "interview_joote_kanha_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 96
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

RAIN_C = hexc("#9AD0FF")
COAT_C = hexc("#6B5344")
COAT_D = hexc("#4A372B")

SOURCES = [
    "Original devotional short story (Kalpanik Prerak Katha) for Divya Rahasya 5:30 PM slot.",
    "Bhagavad Gita 9.22 (ananyas chintayanto mam — Shri Krishna protects and provides for sincere devotees).",
]

SPEC = [
    {
        "key": "interview",
        "text": "",
        "visual": "Boy carrying interview file with worn-out shoes on road; golden Shri Krishna presence behind",
        "vo": [
            ("build", [("नौकरी का आखिरी इंटरव्यू था,", "NAUKRI KA AAKHRI INTERVIEW THA,"),
                       ("पर गरीब बेटे के पास पहनने के लिए", "PAR GAREEB BETE KE PAAS PEHANNE KE LIYE"),
                       ("अच्छे जूते तक नहीं थे।", "ACHHE JOOTE TAK NAHI THE.")], 0.04),
        ],
    },
    {
        "key": "baarish",
        "text": "",
        "visual": "Rain falls, old shoe sole splits on road, boy checks watch in panic while Krishna watches",
        "vo": [
            ("tell", [("बारिश में उसका पुराना जूता बीच रास्ते में ही टूट गया,", "BAARISH MEIN USKA PURANA JOOTA BEECH RAASTE TOOT GAYA,"),
                      ("और समय हाथ से निकल रहा था।", "AUR SAMAY HAATH SE NIKAL RAHA THA.")], 0.04),
        ],
    },
    {
        "key": "prarthana",
        "text": "",
        "visual": "Under tree in rain, boy closes eyes in namaste praying to Kanha as golden aura expands",
        "vo": [
            ("awe", [("उसने आंखें बंद करके कहा,", "USNE AANKHEIN BAND KARKE KAHA,"),
                     ("कान्हा, आज मेरी लाज तेरे ही हाथ में है।", "KANHA, AAJ MERI LAAJ TERE HI HAATH MEIN HAI.")], 0.04),
        ],
    },
    {
        "key": "mochi",
        "text": "",
        "visual": "Kind elderly cobbler (Kanha in disguise) smiles and hands boy clean new shoes",
        "vo": [
            ("tell", [("तभी पास बैठे एक बूढ़े मोची ने मुस्कुराकर", "TABHI PAAS BAITHE EK BOODHE MOCHI NE MUSKURAKAR"),
                      ("उसे नए जूते दिए और कहा,", "USE NAYE JOOTE DIYE AUR KAHA,"),
                      ("जा बेटा, जीत तेरी ही होगी।", "JA BETA, JEET TERI HI HOGI.")], 0.04),
        ],
    },
    {
        "key": "morpankh",
        "text": "",
        "visual": "Boy returns happy after passing interview; cobbler gone, only a glowing mor-pankh on ground",
        "vo": [
            ("awe", [("इंटरव्यू के बाद जब वो पैसे देने लौटा,", "INTERVIEW KE BAAD JAB WO PAISE DENE LAUTA,"),
                     ("तो वहां कोई नहीं था,", "TO WAHAN KOI NAHI THA,"),
                     ("बस एक मोर पंख रखा था।", "BAS EK MOR PANKH RAKHA THA.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Boy bows in namaste to glowing mor-pankh beside radiant Shri Krishna; seamless loop",
        "vo": [
            ("punch", [("अगर आप भी कान्हा पर भरोसा रखते हैं,", "AGAR AAP BHI KANHA PAR BHAROSA RAKHTE HAIN,"),
                       ("तो कमेंट में जय श्री कृष्ण जरूर लिखें।", "TO COMMENT MEIN JAI SHRI KRISHNA ZAROOR LIKHEIN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "INTERVIEW": GOLD_A, "GAREEB": hexc("#FF8A80"), "JOOTE": SAFF,
    "BAARISH": RAIN_C, "TOOT": hexc("#FF8A80"), "SAMAY": hexc("#FF8A80"),
    "KANHA": GOLD_A, "LAAJ": GOLD_A, "MOCHI": SAFF, "NAYE": hexc("#69F0AE"),
    "JEET": hexc("#69F0AE"), "MOR": GOLD_A, "PANKH": GOLD_A,
    "BHAROSA": hexc("#69F0AE"), "KRISHNA": hexc("#82C4FF"), "JAI": GOLD_A,
})


def office_building(ctx, x, y):
    """Background corporate office building for interview context."""
    ctx.save()
    ctx.translate(x, y)
    rrect(ctx, -160, -520, 320, 520, 10)
    rgba(ctx, hexc("#3D4A5D"))
    ctx.fill()
    for row in range(4):
        for col in range(3):
            rrect(ctx, -130 + col * 92, -480 + row * 95, 68, 62, 6)
            rgba(ctx, hexc("#8AB4E8"), 0.78)
            ctx.fill()
    rrect(ctx, -55, -110, 110, 110, 6)
    rgba(ctx, hexc("#253040"))
    ctx.fill()
    ctx.restore()


def cobbler_mat(ctx, x, y):
    """Roadside cobbler mat + wooden tool box."""
    ctx.save()
    ctx.translate(x, y)
    rrect(ctx, -140, -18, 280, 22, 6)
    rgba(ctx, hexc("#8D5B34"))
    ctx.fill()
    rrect(ctx, -120, -68, 90, 52, 6)
    rgba(ctx, hexc("#5E3A1E"))
    ctx.fill()
    ctx.restore()


def torn_shoe_closeup(ctx, x, y, s=1.0):
    """Large clear worn-out shoe with flapping torn sole."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Upper shoe body
    rrect(ctx, -70, -50, 135, 48, 16)
    rgba(ctx, hexc("#4A3525"))
    ctx.fill()
    # Flapping detached sole hanging down
    ctx.move_to(-68, -2)
    ctx.line_to(65, -2)
    ctx.line_to(72, 26)
    ctx.line_to(-40, 8)
    ctx.close_path()
    rgba(ctx, hexc("#1E1A18"))
    ctx.fill()
    # Scuff marks
    line(ctx, [(-35, -36), (-15, -22)], hexc("#8A725E"), 4)
    line(ctx, [(10, -34), (28, -24)], hexc("#8A725E"), 4)
    ctx.restore()


def street_bg(ctx, t, rain=0.0, warm=0.3, show_office=False):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    c_top = "#141E30" if rain > 0.3 else "#2A3D58"
    c_bot = "#2E4057" if rain > 0.3 else "#E2AD72"
    for at, c in ((0.0, c_top), (1.0, c_bot)):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, GROUND + 80)
    ctx.fill()
    if show_office:
        office_building(ctx, 210, GROUND - 20)
    else:
        dv.peepal(ctx, 160, GROUND - 20, 0.95, t)
    # Sidewalk & wet road
    ctx.rectangle(-80, GROUND - 35, W + 160, H - GROUND + 120)
    rgba(ctx, hexc("#2A2E36"))
    ctx.fill()
    line(ctx, [(-80, GROUND - 35), (W + 80, GROUND - 35)], hexc("#6E7480"), 5)
    if rain > 0.1:
        for wx in (260, 560, 840):
            ell(ctx, wx, GROUND + 45, 95, 16)
            rgba(ctx, RAIN_C, 0.35 * rain)
            ctx.fill()
    if warm > 0:
        kanha_light(ctx, 540, 520, t, a=warm)
    if rain > 0.1:
        for i in range(44):
            rx = (rnd(i, 1) * W + t * 80) % W
            ry = (rnd(i, 2) * GROUND + t * 680) % GROUND
            line(ctx, [(rx, ry), (rx - 12, ry + 30)], RAIN_C, 2.5, a=0.6 * rain)


def boy_rig(ctx, x, y, s, t, pose="walk", mood="calm", eyes_closed=False, has_file=True, broken_shoe=False, flip=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    breathe = 3 * math.sin(t * 2.2)
    for sx in (-32, 32):
        _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14,
                  SKIN_M, PANT_M)
    if broken_shoe:
        rrect(ctx, 14, -22, 46, 20, 6)
        rgba(ctx, hexc("#5A3E2B"))
        ctx.fill()
        line(ctx, [(32, -8), (64, -18)], hexc("#222222"), 4)
    _grad_poly(ctx, [(-86, -700 + breathe), (-36, -724 + breathe), (36, -724 + breathe),
                     (86, -700 + breathe), (60, -435), (-60, -435)],
               SHIRT_M, SHIRT_D, -50, -720, 60, -435, k=0.1)
    Ls, Rs = (-86, -688), (86, -688)
    if pose == "namaste":
        _anat_arm(ctx, *Ls, -108, -580, -14, -645, SKIN_M, sleeve_col=SHIRT_M)
        _anat_arm(ctx, *Rs, 108, -580, 14, -645, SKIN_M, sleeve_col=SHIRT_M)
    elif pose == "watch":
        _anat_arm(ctx, *Ls, -120, -610, -45, -670, SKIN_M, sleeve_col=SHIRT_M)
        _anat_arm(ctx, *Rs, 114, -565, 98, -455, SKIN_M, sleeve_col=SHIRT_M)
    else:
        _anat_arm(ctx, *Ls, -114, -565, -98, -455, SKIN_M, sleeve_col=SHIRT_M)
        _anat_arm(ctx, *Rs, 114, -565, 98, -455, SKIN_M, sleeve_col=SHIRT_M)
    if has_file and pose != "namaste":
        rrect(ctx, 76, -500, 48, 66, 5)
        rgba(ctx, hexc("#E0B870"))
        ctx.fill()
    _adult_head(ctx, t, SKIN_M, HAIR_M, mood=mood)
    if eyes_closed:
        _closed_eyes(ctx)
    ctx.restore()


def shoe_pair(ctx, x, y, s=1.0, glow_a=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if glow_a > 0:
        glow(ctx, 0, -10, 90, GOLD_A, glow_a)
    for ox in (-38, 38):
        rrect(ctx, ox - 28, -22, 56, 24, 8)
        rgba(ctx, hexc("#1E1E24"))
        ctx.fill()
        line(ctx, [(ox - 24, 0), (ox + 26, 0)], hexc("#8C643C"), 4)
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Interview(Cued):
    def beats(self, d):
        return {"j": self.cue("JOOTE", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["j"], "soft_thud")]

    def draw(self, ctx, t, d):
        street_bg(ctx, t, rain=0.0, warm=0.55, show_office=True)
        krishna_a(ctx, 270, MAN_Y - 100, 0.80, t, pose="bless", a=0.55)
        boy_rig(ctx, lerp(620, 740, clamp(t / 2.5)), MAN_Y - 80, MAN_S, t, pose="walk", mood="sad", broken_shoe=True)
        torn_shoe_closeup(ctx, 470, FEET - 70, s=1.15)


class Baarish(Cued):
    def beats(self, d):
        return {"t": self.cue("TOOT", d * 0.55)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["t"], "pop")]

    def draw(self, ctx, t, d):
        street_bg(ctx, t, rain=0.95, warm=0.25, show_office=False)
        krishna_a(ctx, 250, MAN_Y - 110, 0.76, t, pose="bless", a=0.40)
        boy_rig(ctx, 690, MAN_Y - 80, MAN_S, t, pose="watch", mood="sad", broken_shoe=True)
        torn_shoe_closeup(ctx, 460, FEET - 50, s=1.25)


class Prarthana(Cued):
    def beats(self, d):
        return {"k": self.cue("KANHA", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["k"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["k"]) / 1.0)
        street_bg(ctx, t, rain=0.4 * (1 - u), warm=lerp(0.3, 0.9, u), show_office=False)
        krishna_a(ctx, 340, MAN_Y - 90, 0.82, t, pose="bless", a=lerp(0.45, 0.88, u))
        boy_rig(ctx, 720, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm", eyes_closed=True)
        sparkle_burst(ctx, 340, 560, u, n=12, r=220)


class Mochi(Cued):
    def beats(self, d):
        return {"n": self.cue("NAYE", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["n"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        street_bg(ctx, t, rain=0.0, warm=0.75, show_office=False)
        cobbler_mat(ctx, 410, FEET - 20)
        krishna_a(ctx, 210, MAN_Y - 120, 0.74, t, pose="bless", a=0.38)
        dv.brahmin(ctx, 380, FEET - 30, 0.76, t, pose="bless", mood="smile")
        boy_rig(ctx, 780, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        shoe_pair(ctx, 560, FEET - 60, s=1.55, glow_a=clamp((t - b["n"]) / 0.5) * 0.65)


class Morpankh(Cued):
    def beats(self, d):
        return {"m": self.cue("MOR", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["m"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        mu = clamp((t - b["m"]) / 0.7)
        street_bg(ctx, t, rain=0.0, warm=0.88, show_office=True)
        cobbler_mat(ctx, 530, FEET - 20)
        adult_krishna(ctx, 320, MAN_Y - 80, 0.80, t, pose="bless")
        boy_rig(ctx, 790, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        dv.peacock_feather(ctx, 530, FEET - 65, -0.3, 240, t, a=1.0)
        sparkle_burst(ctx, 530, FEET - 130, mu, n=16, r=240)


class Cta(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        room_bg(ctx, t, night=0.0)
        kanha_light(ctx, 390, 520, t, a=0.92)
        adult_krishna(ctx, 380, MAN_Y - 80, 0.84, t, pose="bless")
        boy_rig(ctx, 770, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        dv.peacock_feather(ctx, 575, FEET - 60, -0.25, 120, t, a=1.0)
        sparkle_burst(ctx, 380, 580, clamp((t - b["k"]) / 0.8), n=12, r=240)
        if t > d - 0.45:
            u = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Interview().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Interview, Baarish, Prarthana, Mochi, Morpankh, Cta]
SCENE_CLASSES = {
    "interview": Interview, "baarish": Baarish, "prarthana": Prarthana,
    "mochi": Mochi, "morpankh": Morpankh, "cta": Cta,
}

UPLOAD = {
    "titles": [
        "Interview Ke Liye Joote Phate The... Phir Kanha Ne Bheja Farishta! #shorts",
        "Baarish Mein Toota Joota... Aur Kanha Ne Khud Ki Madad! #shorts #jaishrikrishna",
        "Mochi Ke Roop Mein Aaye Shri Krishna? Dil Chhoo Lene Wali Katha #shorts",
    ],
    "thumb_text": "INTERVIEW KE JOOTE PHATE THE!",
    "queries": ["kanha ki kripa kahani", "krishna devotional shorts", "karm aur kripa divya rahasya"],
    "description": (
        "Naukri ka aakhri interview tha, par gareeb bete ke paas achhe joote tak nahi the. Baarish mein "
        "purana joota toot gaya, tab usne dil se Kanha ko yaad kiya. Paas baithe ek boodhe mochi ne "
        "muskurakar naye joote diye, par interview ke baad wahan sirf ek chamakta hua mor-pankh rakha tha.\n\n"
        "Yeh ek kalpanik prerak katha hai. Agar aap bhi Kanha par bharosa rakhte hain, to comment mein "
        "'Jai Shri Krishna' zaroor likhein!\n\n"
        "#Shorts #JaiShriKrishna #KarmAurKripa #DivyaRahasya"
    ),
    "tags": [
        "jai shri krishna", "kanha ki kripa", "motivational story hindi", "bhakti shorts",
        "karm aur kripa", "divya rahasya", "krishna miracle story",
    ],
    "hashtags": ["#Shorts", "#JaiShriKrishna", "#DivyaRahasya"],
    "pinned_comment": (
        "Agar aap bhi musibat mein Kanha ji par bharosa rakhte hain, to comment mein 'Jai Shri Krishna' "
        "zaroor likhein — hum sab milke prarthana karenge 🙏"
    ),
}


def thumbnail(ctx):
    street_bg(ctx, 0.5, rain=0.7, warm=0.45)
    boy_rig(ctx, 310, MAN_Y, 0.88, 0.5, pose="namaste", mood="sad", broken_shoe=True)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True)
    shoe_pair(ctx, 520, FEET - 20, s=1.4, glow_a=0.6)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 540)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.80)
    g.add_color_stop_rgba(0.75, 0, 0, 0, 0.55)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 540)
    ctx.fill()
    big("JOOTE PHATE THE...", 195, 96, (1.0, 1.0, 1.0), 15)
    big("KANHA AA GAYE!", 340, 130, GOLD_A, 20)
    text(ctx, "DIVYA RAHASYA", 540, 1780, 42, GOLD_A, a=0.85)


if __name__ == "__main__":
    run(__file__)
