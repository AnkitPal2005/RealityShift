"""28 Din, 28 Geeta Niyam - Day 2: bhavishya ki chinta chhodkar aaj ka karm (~25s, 6 scenes).

  1. din2   - Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna
  2. chinta - Dim study room: Ankit stressed at cluttered desk with scattered bills/papers and worry clouds, Krishna watching
  3. niyam  - Ankit closes eyes for a deep breath, worry clouds fade as Shri Krishna's golden aura expands
  4. karm   - Ankit calmly focuses on one single task at the clean desk while Shri Krishna blesses from behind
  5. shant  - Terrace sunrise: calm smiling Ankit beside Shri Krishna, sun rises and sparkles burst on 'shant'
  6. cta    - Radiant Shri Krishna Abhaya darshan with Ankit in namaste, cross-fades into scene 1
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

from kathas.daadi_morpankh import FEET, home_altar, kanha_light, room_bg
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
    dawn_wash,
    krishna_a,
    terrace_bg,
    tulsi_pot,
    wall_clock,
)
from longform.mahabharat_3_shrap import _adult_head, _anat_arm, _anat_leg, _grad_poly, adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 2 BHAVISHYA KI CHINTA"
OUTPUTS = {"edge": "geeta_niyam_02_chinta_short.mp4", "files": "geeta_niyam_02_chinta_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 92
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

CLOUD_C = hexc("#5A657A")
DESK_T = hexc("#7A4E2D")
DESK_D = hexc("#4F311B")
PAPER_C = hexc("#F2EDE0")

SOURCES = [
    "Bhagavad Gita 2.47 (karmanye vadhikaraste ma phaleshu kadachana: focus on action, not anxiety over results).",
    "Bhagavad Gita 18.66 / 9.22 (surrender anxiety and trust Shri Krishna while doing one's duty).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din2",
        "text": "",
        "visual": "Golden dawn room: open Bhagavad Gita with glowing mor-pankh, Ankit in namaste, golden Shri Krishna",
        "vo": [
            ("build", [("28 दिन 28 गीता नियम का,", "28 DIN 28 GEETA NIYAM KA,"),
                       ("आज दूसरा दिन है।", "AAJ DOOSRA DIN HAI.")], 0.04),
        ],
    },
    {
        "key": "chinta",
        "text": "",
        "visual": "Dim study room: Ankit stressed with hands on head near cluttered desk and dark worry clouds, Krishna watches",
        "vo": [
            ("tell", [("अंकित फ्यूचर की चिंता और ओवरथिंकिंग में,", "ANKIT FUTURE KI CHINTA AUR OVERTHINKING MEIN,"),
                      ("दिन भर परेशान रहता है।", "DIN BHAR PARESHAN REHTA HAI.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Ankit closes eyes and takes a deep breath; dark worry clouds dissolve as Shri Krishna's golden aura expands",
        "vo": [
            ("tell", [("आज का गीता नियम है कि,", "AAJ KA GEETA NIYAM HAI KI,"),
                      ("जब भी फ्यूचर का डर सताए,", "JAB BHI FUTURE KA DAR SATAYE,")], 0.04),
        ],
    },
    {
        "key": "karm",
        "text": "",
        "visual": "Clean desk with warm lamp: Ankit calmly focuses on one notebook while golden Shri Krishna blesses behind him",
        "vo": [
            ("tell", [("रुक कर सिर्फ आज के एक काम पर ध्यान दें,", "RUK KAR SIRF AAJ KE EK KAAM PAR DHYAN DEIN,"),
                      ("और फल श्री कृष्ण पर छोड़ दें।", "AUR PHAL SHRI KRISHNA PAR CHHOD DEIN.")], 0.04),
        ],
    },
    {
        "key": "shant",
        "text": "",
        "visual": "Terrace sunrise: calm smiling Ankit beside Shri Krishna, golden sun rises and sparkles burst on 'shant'",
        "vo": [
            ("awe", [("अंकित ने आज यही किया,", "ANKIT NE AAJ YAHI KIYA,"),
                     ("तो उसका दिमाग पहली बार शांत हुआ।", "TO USKA DIMAG PEHLI BAAR SHANT HUA.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Radiant Shri Krishna Abhaya darshan with Ankit in namaste; seamless loop",
        "vo": [
            ("punch", [("आप भी इस यात्रा में साथ हैं तो,", "AAP BHI IS YATRA MEIN SAATH HAIN TO,"),
                       ("कमेंट में राधे राधे लिखकर", "COMMENT MEIN RADHE RADHE LIKHKAR"),
                       ("हाजिरी लगाएं।", "HAAJIRI LAGAYEIN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "28": GOLD_A, "GEETA": GOLD_A, "NIYAM": GOLD_A, "DOOSRA": SAFF,
    "FUTURE": hexc("#FF8A80"), "CHINTA": hexc("#FF8A80"), "OVERTHINKING": hexc("#FF8A80"),
    "PARESHAN": hexc("#FF8A80"), "DAR": hexc("#FF8A80"), "SIRF": GOLD_A,
    "KAAM": GOLD_A, "DHYAN": hexc("#69F0AE"), "KRISHNA": hexc("#82C4FF"),
    "DIMAG": hexc("#82C4FF"), "SHANT": hexc("#69F0AE"), "YATRA": GOLD_A, "RADHE": GOLD_A,
})


# =============================================================================
# Ankit rig (same 7-head look as Day 1) + work pose
# =============================================================================
def ankit_day2(ctx, x, y, s, t, pose="stand", mood="calm", eyes_closed=False, flip=False, a=1.0, legs=True):
    """Ankit with Day 2 poses: stand, namaste, stressed, work."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        breathe = 3 * math.sin(t * 2.2)
        if legs:
            for sx in (-32, 32):
                _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14,
                          SKIN_M, PANT_M)
        _grad_poly(ctx, [(-86, -700 + breathe), (-36, -724 + breathe), (36, -724 + breathe),
                         (86, -700 + breathe), (60, -435), (-60, -435)],
                   SHIRT_M, SHIRT_D, -50, -720, 60, -435, k=0.1)
        line(ctx, [(-22, -724), (0, -692), (22, -724)], hexc("#5B88BD"), 4)
        Ls, Rs = (-86, -688), (86, -688)
        if pose == "stressed":
            _anat_arm(ctx, *Ls, -124, -748, -54, -818, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 124, -748, 54, -818, SKIN_M, sleeve_col=SHIRT_M)
        elif pose == "namaste":
            _anat_arm(ctx, *Ls, -108, -580, -14, -645, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 108, -580, 14, -645, SKIN_M, sleeve_col=SHIRT_M)
        elif pose == "work":
            write_dx = 12 * math.sin(t * 5.0)
            _anat_arm(ctx, *Ls, -110, -540, -50, -455, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 115, -540, 45 + write_dx, -455, SKIN_M, sleeve_col=SHIRT_M)
        else:
            _anat_arm(ctx, *Ls, -114, -565, -98, -455, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 114, -565, 98, -455, SKIN_M, sleeve_col=SHIRT_M)
        _adult_head(ctx, t, SKIN_M, HAIR_M, mood=mood)
        if eyes_closed:
            _closed_eyes(ctx)
        ctx.restore()

    group(ctx, a, draw)


# =============================================================================
# Day 2 Props: Open Geeta + Mor-pankh, Study Desk, Worry Clouds
# =============================================================================
def open_geeta_prop(ctx, x, y, t, s=1.0):
    """Wooden stand with open Bhagavad Gita and floating mor-pankh."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -40, 190, GOLD_A, 0.35 + 0.1 * math.sin(t * 3.0))
    # Wooden stand
    ctx.move_to(-110, 40)
    ctx.line_to(110, 40)
    ctx.line_to(85, 90)
    ctx.line_to(-85, 90)
    ctx.close_path()
    rgba(ctx, DESK_D)
    ctx.fill()
    # Open book pages
    for side in (-1, 1):
        ctx.move_to(0, 20)
        ctx.curve_to(side * 35, -18, side * 90, -12, side * 125, 10)
        ctx.line_to(side * 120, 46)
        ctx.curve_to(side * 85, 28, side * 35, 26, 0, 48)
        ctx.close_path()
        rgba(ctx, PAPER_C)
        ctx.fill()
        line(ctx, [(side * 25, 8), (side * 95, 14)], hexc("#C79A5B"), 3)
        line(ctx, [(side * 25, 22), (side * 90, 26)], hexc("#C79A5B"), 3)
    # Floating mor-pankh
    fy = -55 + 8 * math.sin(t * 2.6)
    ctx.save()
    ctx.translate(0, fy)
    ctx.rotate(-0.22 + 0.05 * math.sin(t * 2.0))
    line(ctx, [(0, 40), (0, -45)], hexc("#D8B86A"), 3)
    ell(ctx, 0, -48, 22, 30)
    rgba(ctx, hexc("#1A8A7D"))
    ctx.fill()
    ell(ctx, 0, -50, 13, 18)
    rgba(ctx, hexc("#183E8E"))
    ctx.fill()
    ell(ctx, 0, -52, 6, 9)
    rgba(ctx, GOLD_A)
    ctx.fill()
    ctx.restore()
    ctx.restore()


def study_desk(ctx, x, y, messy=True, lamp_on=False):
    """Study desk with either scattered worry papers or one clean focused notebook."""
    ctx.save()
    ctx.translate(x, y)
    # Desk legs
    for lx in (-220, 204):
        ctx.rectangle(lx, 20, 18, 230)
        rgba(ctx, DESK_D)
        ctx.fill()
    # Desk top
    rrect(ctx, -250, 0, 500, 28, 8)
    rgba(ctx, DESK_T)
    ctx.fill()
    if messy:
        # Scattered bills / papers
        for px, py, ang in ((-160, -10, -0.18), (-70, -14, 0.14), (40, -12, -0.08), (130, -10, 0.22)):
            ctx.save()
            ctx.translate(px, py)
            ctx.rotate(ang)
            rrect(ctx, -38, -10, 76, 16, 3)
            rgba(ctx, PAPER_C)
            ctx.fill()
            line(ctx, [(-26, -3), (24, -3)], hexc("#B06060"), 2.5)
            ctx.restore()
    else:
        # Single clean notebook in center
        rrect(ctx, -65, -14, 130, 16, 4)
        rgba(ctx, hexc("#FFF8E8"))
        ctx.fill()
        line(ctx, [(-45, -6), (45, -6)], hexc("#5B88BD"), 3)
    if lamp_on:
        # Warm desk lamp on right
        line(ctx, [(170, 0), (195, -95), (155, -125)], hexc("#3E4756"), 8)
        ctx.move_to(135, -125)
        ctx.line_to(175, -125)
        ctx.line_to(185, -105)
        ctx.line_to(125, -105)
        ctx.close_path()
        rgba(ctx, hexc("#D49B42"))
        ctx.fill()
        glow(ctx, 110, -40, 170, GOLD_A, 0.42)
    ctx.restore()


def worry_cloud(ctx, x, y, t, a=1.0, phase=0.0):
    """Swirling grey-blue overthinking cloud."""
    if a <= 0.02:
        return
    dx = 12 * math.sin(t * 2.5 + phase)
    dy = 8 * math.cos(t * 2.1 + phase)
    ctx.save()
    ctx.translate(x + dx, y + dy)
    for ox, oy, rx, ry in ((-32, 6, 32, 22), (0, -6, 38, 28), (34, 8, 30, 21)):
        ell(ctx, ox, oy, rx, ry)
        rgba(ctx, CLOUD_C, 0.72 * a)
        ctx.fill()
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Din2(Cued):
    def beats(self, d):
        return {"k": self.cue("DOOSRA", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        room_bg(ctx, t, night=0.10)
        home_altar(ctx, 175, FEET - 120, t, lit=0.95)
        kanha_light(ctx, 430, 540, t, a=0.72)
        krishna_a(ctx, 410, MAN_Y - 120, 0.80, t, pose="bless", a=0.52)
        ankit_day2(ctx, 790, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        open_geeta_prop(ctx, 450, FEET - 210, t, s=1.08)


class Chinta(Cued):
    def beats(self, d):
        return {"w": self.cue("CHINTA", d * 0.35), "p": self.cue("PARESHAN", d * 0.72)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["w"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        room_bg(ctx, t, night=0.78)
        home_altar(ctx, 165, FEET - 120, t, lit=0.55)
        wall_clock(ctx, 845, 360, t, spin=(t * 0.8) % 12)
        krishna_a(ctx, 250, MAN_Y - 110, 0.76, t, pose="bless", a=0.32)
        ankit_day2(ctx, 590, MAN_Y - 70, MAN_S, t, pose="stressed", mood="sad")
        study_desk(ctx, 590, FEET - 220, messy=True, lamp_on=False)
        wu = clamp(t / max(0.3, b["w"]))
        for cx, cy, ph in ((390, 500, 0.0), (770, 480, 1.7), (585, 400, 3.1)):
            worry_cloud(ctx, cx, cy, t, a=wu, phase=ph)


class Niyam(Cued):
    def beats(self, d):
        return {"n": self.cue("NIYAM", d * 0.35), "s": self.cue("SATAYE", d * 0.75)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["n"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["n"]) / 1.2)
        # Spiritual aura backdrop (distinct from room_bg)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#121633"), (0.55, "#282654"), (1.0, "#4B3832")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        kanha_light(ctx, 350, 540, t, a=lerp(0.35, 0.95, u))
        krishna_a(ctx, 330, MAN_Y - 80, 0.86, t, pose="bless", a=lerp(0.45, 0.88, u))
        ankit_day2(ctx, 730, MAN_Y - 60, MAN_S, t, pose="namaste", mood="calm", eyes_closed=True)
        cloud_fade = 1.0 - ease_in_out(u)
        for cx, cy, ph in ((570, 440, 0.4), (840, 470, 2.0)):
            worry_cloud(ctx, cx, cy, t, a=cloud_fade, phase=ph)
        sparkle_burst(ctx, 330, 580, u, n=14, r=250)


class Karm(Cued):
    def beats(self, d):
        return {"k": self.cue("KAAM", d * 0.35), "c": self.cue("KRISHNA", d * 0.72)}

    def events(self, d):
        return [(self.beats(d)["k"], "pop"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ku = clamp((t - b["c"]) / 0.8)
        room_bg(ctx, t, night=0.15)
        home_altar(ctx, 165, FEET - 120, t, lit=0.90)
        kanha_light(ctx, 360, 520, t, a=0.45 + 0.35 * ku)
        krishna_a(ctx, 330, MAN_Y - 100, 0.80, t, pose="bless", a=0.45 + 0.35 * ku)
        ankit_day2(ctx, 640, MAN_Y - 70, MAN_S, t, pose="work", mood="calm")
        study_desk(ctx, 640, FEET - 220, messy=False, lamp_on=True)
        sparkle_burst(ctx, 330, 580, ku, n=10, r=210)


class Shant(Cued):
    def beats(self, d):
        return {"s": self.cue("SHANT", d * 0.72)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["s"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        sun_u = ease_in_out(clamp((t - 0.15) / max(0.6, b["s"])))
        terrace_bg(ctx, t, sun_u)
        tulsi_pot(ctx, 145, FEET + 20, t)
        adult_krishna(ctx, 340, MAN_Y - 80, 0.80, t, pose="bless")
        ankit_day2(ctx, 730, MAN_Y - 80, MAN_S, t, pose="stand", mood="calm")
        su = clamp((t - b["s"]) / 0.85)
        dawn_wash(ctx, 1.0 - su if su > 0 else 0.0, GOLD_A, 0.22)
        sparkle_burst(ctx, 540, 620, su, n=16, r=280)


class Cta(Cued):
    def beats(self, d):
        return {"r": self.cue("RADHE", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["r"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        room_bg(ctx, t, night=0.0)
        kanha_light(ctx, 390, 520, t, a=0.92)
        adult_krishna(ctx, 380, MAN_Y - 80, 0.84, t, pose="bless")
        ankit_day2(ctx, 770, MAN_Y - 80, MAN_S, t, pose="namaste", mood="calm")
        sparkle_burst(ctx, 380, 580, clamp((t - b["r"]) / 0.8), n=12, r=240)
        if t > d - 0.45:
            u = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Din2().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din2, Chinta, Niyam, Karm, Shant, Cta]
SCENE_CLASSES = {"din2": Din2, "chinta": Chinta, "niyam": Niyam, "karm": Karm, "shant": Shant, "cta": Cta}

UPLOAD = {
    "titles": [
        "Future Ki Chinta Sataye? Geeta Ka Doosra Niyam | 28 Din 28 Geeta Niyam Day 2 #shorts",
        "Day 2: Overthinking Aur Future Ka Dar Kaise Mitaye | Shri Krishna Ka Niyam #shorts",
        "Kal Ki Chinta Mein Din Kharab Karte Ho? Ye Geeta Niyam Aazmao #shorts #geetagyan",
    ],
    "thumb_text": "DAY 2: FUTURE KI CHINTA?",
    "queries": [
        "future ki chinta kaise kam kare",
        "geeta gyan overthinking shorts",
        "krishna motivation stress relief",
    ],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 2. Ankit ki tarah kya aap bhi future ki chinta aur overthinking "
        "mein din bhar pareshan rehte ho? Aaj ka Geeta niyam: jab bhi kal ka dar sataye, ruk kar sirf "
        "aaj ke kaam par dhyan dein aur phal Shri Krishna par chhod dein.\n\n"
        "Bhagavad Gita (2.47) kehti hai - karm karne par hi tumhara adhikar hai, phal ki chinta par nahi. "
        "Ankit ek kalpanik kirdaar hai, niyam aap aaj se shuru kar sakte ho.\n\n"
        "Aap bhi is yatra mein saath hain to comment mein 'Radhe Radhe' likhkar haajiri lagayein. "
        "Kal milte hain Day 3 ke saath.\n\n"
        "#Shorts #GeetaGyan #KrishnaMotivation #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "future ki chinta", "overthinking solution hindi",
        "krishna motivation", "karm aur phal", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 2 haajiri: kya aap bhi future ki chinta mein aaj ka din kharab kar dete ho, ya aaj se sirf "
        "ek kaam par dhyan doge? 'Radhe Radhe' likhkar haajiri lagao aur apni sabse badi chinta neeche "
        "likho, hum sab milke Kanha ji se prarthana karenge."
    ),
}


def thumbnail(ctx):
    """High-CTR vertical Shorts thumbnail matching Day 1 series look."""
    room_bg(ctx, 0.5, night=0.35)
    glow(ctx, 300, 500, 380, hexc("#FFE0A0"), 0.4)
    ankit_day2(ctx, 310, MAN_Y, 0.88, 0.5, pose="stressed", mood="sad")
    for cx, cy, ph in ((150, 520, 0.0), (490, 470, 1.5), (140, 740, 3.0)):
        worry_cloud(ctx, cx, cy, 0.5, a=0.95, phase=ph)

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
    big("FUTURE KI", 205, 100, (1.0, 1.0, 1.0), 15)
    big("CHINTA?", 345, 175, GOLD_A, 22)
    adult_krishna(ctx, 760, MAN_Y + 40, 0.82, 0.5, pose="bless", flip=True)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 2", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)


if __name__ == "__main__":
    run(__file__)
