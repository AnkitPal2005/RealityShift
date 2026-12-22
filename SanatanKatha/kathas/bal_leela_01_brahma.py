"""Bal Leela, Episode 1: Brahma Ji Ne Kanha Ke Bachde Chura Liye (~23 s, 6 scenes / 12 shots, loop).

Brahma-vimohana leela, Bhagavata Purana 10.13-10.14. Flat toon kit (core/toon.py + core/toon_braj.py).
  1. chori   - Brahma ji on his lotus pulls the calves and boys up in a golden swirl -> close-up: Kanha smiles
  2. bhojan  - lunch on the Yamuna bank, Kanha in the middle -> the calves vanish, boys look around
  3. dhoondh - Kanha walks through the forest -> back at the bank: leaf plates, no boys
  4. roop    - Kanha glows, eyes closed -> boys and calves pop out of his light, each with a blue glow
  5. saal    - Gokul at dusk, boys bring the calves home -> a mother hugs her son; his shadow is Kanha
  6. charan  - Brahma ji sees every boy turn into Kanha -> he kneels in pranam, Kanha blesses; loop
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back, rnd  # noqa: F401
from core import toon as tn
from core import toon_braj as bj
from core.toon import INK, ell, fill_line, poly

from kathas.kanha_mohan_01_zero import camera, petals, toon_caption

TOPIC = "BAL LEELA EP1 BRAHMA JI NE KANHA KE BACHDE AUR GWALE CHURAYE BRAHMA VIMOHAN"
OUTPUTS = {"edge": "bal_leela_01_brahma_short.mp4", "files": "bal_leela_01_brahma_short.mp4"}
FULL_BLEED = True
VIGNETTE = 0.22
MUSIC_STYLE = "puranik"
MUSIC_BPM = 90
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0
CAPTION_FN = toon_caption

SOURCES = [
    "Bhagavata Purana 10.13.1-10.13.15: vana-bhojan on the Yamuna bank; the calves stray; Brahma hides the calves, "
    "then the cowherd boys, while Shri Krishna searches.",
    "Bhagavata Purana 10.13.18-10.13.27: Krishna becomes every calf and every boy; for one year nobody knows, "
    "and the mothers and cows love them even more.",
    "Bhagavata Purana 10.13.40-10.13.64 and 10.14: Brahma returns, sees every boy as the Lord, bows at Krishna's "
    "feet and offers his stuti.",
]

SPEC = [
    {"key": "chori", "text": "", "visual": "Brahma ji on his lotus lifts the calves and boys away in a golden swirl; Kanha smiles",
     "vo": [("build", [("ब्रह्मा जी ने कान्हा के", "BRAHMA JI NE KANHA KE"), ("सारे बछड़े और ग्वाले", "SAARE BACHDE AUR GWALE"),
                       ("चुरा लिए,", "CHURA LIYE,"), ("तो कान्हा मुस्कुरा दिए।", "TO KANHA MUSKURA DIYE.")], 0.04)]},
    {"key": "bhojan", "text": "", "visual": "Lunch on the Yamuna bank with Kanha in the middle; the calves vanish",
     "vo": [("low", [("यमुना किनारे सब", "YAMUNA KINARE SAB"), ("खाना खा रहे थे,", "KHAANA KHA RAHE THE,"),
                     ("कि तभी बछड़े", "KI TABHI BACHDE"), ("गायब हो गए।", "GAAYAB HO GAYE.")], 0.04)]},
    {"key": "dhoondh", "text": "", "visual": "Kanha searches the forest; back at the bank only leaf plates remain",
     "vo": [("low", [("कान्हा ढूंढने गए", "KANHA DHOONDHNE GAYE"), ("तो लौटकर देखा,", "TO LAUTKAR DEKHA,"),
                     ("ग्वाले भी गायब थे।", "GWALE BHI GAAYAB THE.")], 0.04)]},
    {"key": "roop", "text": "", "visual": "Kanha glows; boys and calves pop out of his light, each with a blue glow",
     "vo": [("awe", [("तब कान्हा खुद", "TAB KANHA KHUD"), ("हर बछड़ा और", "HAR BACHDA AUR"),
                     ("हर ग्वाला बन गए।", "HAR GWALA BAN GAYE.")], 0.04)]},
    {"key": "saal", "text": "", "visual": "Gokul at dusk; a mother hugs her son and his shadow on the wall is Kanha",
     "vo": [("low", [("एक साल तक", "EK SAAL TAK"), ("किसी को पता नहीं चला,", "KISI KO PATA NAHI CHALA,"),
                     ("कि हर बच्चा", "KI HAR BACHCHA"), ("कान्हा है।", "KANHA HAI.")], 0.04)]},
    {"key": "charan", "text": "", "visual": "Brahma ji sees every boy as Kanha, then kneels in pranam; Kanha blesses",
     "vo": [("awe", [("ब्रह्मा जी लौटे तो", "BRAHMA JI LAUTE TO"), ("हर ग्वाले में", "HAR GWALE MEIN"),
                     ("कान्हा दिखे,", "KANHA DIKHE,"), ("और वो चरणों में", "AUR WO CHARNON MEIN"),
                     ("गिर पड़े।", "GIR PADE.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({w: hexc("#E3261E") for w in (
    "BRAHMA", "BACHDE", "CHURA", "MUSKURA", "YAMUNA", "KHAANA", "GAAYAB", "LAUTKAR", "KHUD", "HAR", "SAAL", "PATA",
    "BACHCHA", "DIKHE", "CHARNON")})

HOOK = ["KANHA", "KE", "BACHDE", "KISNE", "CHURAYE?"]
GOLD_L = hexc("#FFE08A")


def hook_label(ctx, t, hold=2.6):
    a = 1.0 - clamp((t - hold) / 0.25)
    if a <= 0:
        return
    ctx.push_group()
    tn.paper_label(ctx, 540, 330, HOOK, red=("KISNE",), size=60, bg=hexc("#FFD93B"), rot=-0.03, seed=7)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def lotus_cloud(ctx, x, y, s, t):
    for dx, r in ((-200, 70), (-90, 95), (40, 105), (170, 80)):
        ell(ctx, x + dx * s, y + 10 * s + 6 * math.sin(t + dx), r * 1.4 * s, r * s)
        ctx.set_source_rgba(1, 1, 1, 0.95)
        ctx.fill()


def sparkles(ctx, t, x, y, r, n=16, c=GOLD_L, a=1.0, seed=1):
    for i in range(n):
        an = rnd(i, seed) * math.tau + t * (0.6 + rnd(i, seed + 1))
        rr = r * (0.3 + 0.7 * rnd(i, seed + 2))
        circle(ctx, x + rr * math.cos(an), y + rr * math.sin(an), 3 + 5 * rnd(i, seed + 3), c,
               a * (0.5 + 0.5 * math.sin(t * 6 + i)))


def lifted(ctx, u, x0, y0, x1, y1, draw):
    """Something carried up into Brahma ji's swirl: moves, spins a little, shrinks, fades."""
    if u >= 1:
        return
    e = ease_in_out(u)
    ctx.save()
    ctx.translate(lerp(x0, x1, e) + 60 * math.sin(u * 9), lerp(y0, y1, e))
    ctx.rotate(0.6 * math.sin(u * 7))
    ctx.push_group()
    draw(lerp(1.0, 0.25, e))
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(1 - e ** 3)
    ctx.restore()


def leaf_plate(ctx, x, y, food=True):
    ell(ctx, x, y, 70, 26)
    fill_line(ctx, hexc("#4E9A3E"), 5)
    if food:
        for k in range(3):
            ell(ctx, x - 24 + 24 * k, y - 6, 16, 10)
            ctx.set_source_rgb(*hexc("#F7F2E4" if k != 1 else "#F2B532"))
            ctx.fill()


# ============================================================ scenes

class Chori(Cued):
    def beats(self, d):
        return {"k": max(1.6, self.cue("TO KANHA", d * 0.7) - 0.05)}

    def events(self, d):
        return [(0.05, "shimmer"), (0.8, "whoosh"), (self.beats(d)["k"] + 0.2, "ghanti")]

    def draw(self, ctx, t, d):
        k = self.beats(d)["k"]
        if t < k:                                         # Brahma ji's golden swirl lifts the calves and boys
            u = clamp((t - 0.3) / max(0.6, k - 0.4))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, ease_in_out(clamp(t / k))), 540, 900, 540, 900)
            bj.braj_meadow(ctx, t)
            glow(ctx, 540, 620, 420, GOLD_L, 0.5)
            for i in range(26):                           # the swirl
                an = t * 3 + i * 0.6
                rr = 60 + i * 12
                circle(ctx, 540 + rr * math.cos(an), 780 + 0.45 * rr * math.sin(an) - i * 8, 6, GOLD_L, 0.8)
            lotus_cloud(ctx, 540, 780, 1.0, t)
            bj.brahma(ctx, 540, 760, 0.58, pose="sit", mood="calm", t=t)
            for i, (x, kind) in enumerate([(160, 0), (420, 2), (700, 1)]):
                q = clamp(u * 1.6 - i * 0.25)
                lifted(ctx, q, x, 1150, 540, 800, lambda sc, x=x, kind=kind: bj.bachda(ctx, 0, 0, 0.6 * sc, kind=kind, step=t * 6))
            for i, (x, kind) in enumerate([(300, 1), (900, 3)]):
                q = clamp(u * 1.6 - 0.4 - i * 0.25)
                lifted(ctx, q, x, 1250, 540, 800,
                       lambda sc, x=x, kind=kind: bj.gwala(ctx, 0, 0, 0.7 * sc, kind=kind, mood="shock", arms=("up", "up")))
            tn.bal_kanha(ctx, 860, 1250, 0.72, mood="proud", flute=True, glow=0.7)
            ctx.restore()
        else:                                             # close-up: Kanha only smiles
            u = clamp((t - k) / (d - k))
            bj.braj_meadow(ctx, t)
            glow(ctx, 540, 760, 640, GOLD_L, 0.5)
            ctx.save()
            camera(ctx, lerp(2.4, 2.6, ease_in_out(u)), 540, 1000, 540, 820)
            tn.bal_kanha(ctx, 540, 1250, 0.6, mood="happy_closed" if u > 0.3 else "proud", flute=False, glow=1.0,
                         look=(0.5, -0.4))
            ctx.restore()
            sparkles(ctx, t, 540, 800, 420, n=22)
        hook_label(ctx, t)


class Bhojan(Cued):
    def beats(self, d):
        return {"v": max(1.4, self.cue("KI TABHI", d * 0.5) - 0.05)}

    def events(self, d):
        return [(0.2, "pop"), (self.beats(d)["v"] + 0.1, "zap")]

    def draw(self, ctx, t, d):
        v = self.beats(d)["v"]
        gone = clamp((t - v) / 0.6)
        ctx.save()
        camera(ctx, lerp(1.12, 1.0, ease_in_out(clamp(t / d))), 540, 1100, 540, 1000)
        bj.braj_meadow(ctx, t)
        ctx.restore()
        for i, (x, y, kind, fl, sc) in enumerate([(300, 1060, 1, False, 0.42), (780, 1060, 2, True, 0.42),
                                                   (95, 1250, 0, False, 0.56), (985, 1250, 3, True, 0.56)]):
            if gone < 1:                                  # calves grazing at the edges, then a golden poof
                ctx.push_group()
                bj.bachda(ctx, x, y, sc, kind=kind, flip=fl, step=t * 2 + i, look=t * 3)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(1 - gone)
            if 0 < gone < 1:
                sparkles(ctx, t, x, y - 120, 120 * (0.5 + gone), n=12, a=1 - gone, seed=i)
        if t < v:                                         # the picnic circle, Kanha in the middle
            leaf_plate(ctx, 540, 1250)
            for i, (x, kind, fl) in enumerate([(250, 0, False), (390, 1, False), (690, 2, True), (830, 4, True)]):
                bj.gwala(ctx, x, 1180 + 20 * (i in (0, 3)), 0.62, kind=kind, mood="happy_closed" if i % 2 else "happy",
                         arms=("eat", "plate"), flip=fl)
            tn.bal_kanha(ctx, 540, 1230, 0.8, mood="happy", flute=False, glow=0.6)
        else:                                             # the boys look around, plates in hand
            for i, (x, kind, fl) in enumerate([(250, 0, False), (390, 1, False), (690, 2, True), (830, 4, True)]):
                bj.gwala(ctx, x, 1190, 0.64, kind=kind, mood="shock", arms=("eyes", "plate"), flip=fl,
                         look=(-0.8 if i < 2 else 0.8, -0.5))
            tn.bal_kanha(ctx, 540, 1240, 0.8, mood="proud", flute=False, glow=0.6, look=(0, -0.6))


class Dhoondh(Cued):
    def beats(self, d):
        return {"b": max(1.3, self.cue("TO LAUTKAR", d * 0.4) - 0.05)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["b"] + 0.3, "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        if t < b:                                         # Kanha walks through the forest, looking around
            u = clamp(t / b)
            bj.van(ctx, t)
            x = lerp(160, 820, u)
            tn.bal_kanha(ctx, x, 1250 - abs(math.sin(t * 9)) * 18, 0.95, mood="proud", flute=False, glow=0.5,
                         look=(-0.9 if math.sin(t * 2) > 0 else 0.9, -0.2))
            for i in range(3):                            # hoofprints leading away
                ell(ctx, 880 + i * 60, 1240 - i * 30, 18, 10)
                ctx.set_source_rgba(0.35, 0.25, 0.1, 0.5)
                ctx.fill()
        else:                                             # back at the bank: plates, a stick, nobody
            u = clamp((t - b) / (d - b))
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 540, 1150, 540, 1150)
            bj.braj_meadow(ctx, t)
            for i, x in enumerate((220, 420, 660, 860)):
                leaf_plate(ctx, x, 1150 + 40 * (i % 2), food=i % 2 == 0)
            ctx.move_to(200, 1250)
            ctx.line_to(460, 1215)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(16)
            ctx.stroke()
            ctx.move_to(200, 1250)
            ctx.line_to(460, 1215)
            ctx.set_source_rgb(*hexc("#9A6234"))
            ctx.set_line_width(8)
            ctx.stroke()
            tn.bal_kanha(ctx, 760, 1260, 0.9, mood="shock" if u < 0.55 else "proud", flute=False, glow=0.5,
                         look=(-0.8, 0.3))
            glow(ctx, 540, 520, 260, GOLD_L, 0.3 * u)      # a faint golden hint in the sky
            ctx.restore()


class Roop(Cued):
    def beats(self, d):
        return {"p": max(1.0, self.cue("HAR BACHDA", d * 0.35) - 0.05)}

    def events(self, d):
        p = self.beats(d)["p"]
        return [(0.1, "shimmer")] + [(p + 0.22 * i, "pop") for i in range(6)]

    def draw(self, ctx, t, d):
        p = self.beats(d)["p"]
        bj.braj_meadow(ctx, t)
        if t < p:                                         # eyes closed, the light grows
            u = clamp(t / p)
            ctx.save()
            camera(ctx, lerp(1.6, 1.8, ease_in_out(u)), 540, 1000, 540, 900)
            for r in range(4):
                ctx.arc(540, 800, 150 + r * 90 + 40 * math.sin(t * 4 + r), 0, math.tau)
                ctx.set_source_rgba(*GOLD_L, 0.5 - r * 0.1)
                ctx.set_line_width(10)
                ctx.stroke()
            glow(ctx, 540, 800, 500, GOLD_L, 0.4 + 0.4 * u)
            tn.bal_kanha(ctx, 540, 1250, 0.66, mood="happy_closed", flute=True, glow=1.0)
            ctx.restore()
        else:                                             # boys and calves pop out of his light
            glow(ctx, 540, 900, 560, GOLD_L, 0.6)
            tn.bal_kanha(ctx, 540, 1180, 0.72, mood="happy", flute=True, glow=1.0)
            spots = [(170, 1250, "g", 0), (910, 1250, "g", 2), (330, 1110, "c", 1), (760, 1110, "c", 0),
                     (120, 1060, "c", 3), (980, 1060, "g", 4)]
            for i, (x, y, what, kind) in enumerate(spots):
                q = ease_out_back(clamp((t - p - 0.22 * i) / 0.35))
                if q <= 0:
                    continue
                ctx.save()
                ctx.translate(540 + (x - 540) * clamp(q), 1100 + (y - 1100) * clamp(q))
                ctx.scale(q, q)
                if what == "g":
                    bj.gwala(ctx, 0, 0, 0.62 if y > 1200 else 0.5, kind=kind, mood="happy", arms=("up", "down"), kanha_glow=1.0, stick=True)
                else:
                    glow(ctx, 0, -120, 180, hexc("#7FB2FF"), 0.45)
                    bj.bachda(ctx, 0, 0, 0.5, kind=kind, step=t * 4, flip=x > 540)
                ctx.restore()
                sparkles(ctx, t, x, y - 150, 80, n=6, a=clamp(1 - (t - p - 0.22 * i) / 0.8), seed=i)


class Saal(Cued):
    def beats(self, d):
        return {"h": max(1.3, self.cue("KI HAR", d * 0.55) - 0.05)}

    def events(self, d):
        return [(0.1, "ghanti"), (self.beats(d)["h"] + 0.2, "shimmer")]

    def draw(self, ctx, t, d):
        h = self.beats(d)["h"]
        if t < h:                                         # Gokul at dusk: the boys bring the calves home
            u = clamp(t / h)
            bj.gokul_shaam(ctx, t)
            bj.maiya(ctx, 300, 1130, 0.5, kind=0, mood="happy", arms=("up", "down"))
            bj.maiya(ctx, 790, 1130, 0.5, kind=2, mood="happy", arms=("down", "up"), flip=True)
            for i, (x0, kind) in enumerate([(-150, 0), (-420, 2), (-690, 1)]):
                x = x0 + 900 * u
                bj.bachda(ctx, x + 170, 1210 + 20 * i, 0.5, kind=kind, step=t * 7 + i)
                bj.gwala(ctx, x, 1250 + 20 * i, 0.64, kind=kind + 1, mood="happy", arms=("down", "down"), stick=True,
                         step=t * 9 + i)
        else:                                             # a mother hugs her son; his shadow on the wall is Kanha
            u = clamp((t - h) / (d - h))
            bj.gokul_shaam(ctx, t)
            ctx.save()
            camera(ctx, lerp(1.5, 1.6, ease_in_out(u)), 560, 1150, 540, 1000)
            ctx.rectangle(500, 600, 600, 520)             # warm lit wall of the hut
            fill_line(ctx, hexc("#E2A86A"), 6)
            ctx.push_group()                               # the shadow
            tn.bal_kanha(ctx, 760, 1110, 0.46, mood="proud", flute=True, glow=0.0)
            pat = ctx.pop_group()
            ctx.set_source_rgba(0.25, 0.12, 0.2, 0.55 * ease_in_out(clamp(u * 2)))
            ctx.mask(pat)
            bj.maiya(ctx, 470, 1200, 0.5, kind=1, mood="happy_closed", arms=("hug", "hug"), flip=True)
            bj.gwala(ctx, 510, 1205, 0.42, kind=1, mood="happy_closed", arms=("hug", "hug"), flip=True)
            ctx.restore()
            sparkles(ctx, t, 740, 760, 160, n=10, c=hexc("#BFD6FF"), a=u)


class Charan(Cued):
    def beats(self, d):
        return {"g": max(1.3, self.cue("KANHA DIKHE", d * 0.4) - 0.05),
                "c": max(2.2, self.cue("AUR WO", d * 0.62) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh"), (b["g"], "shimmer"), (b["c"] + 0.3, "soft_thud"), (b["c"] + 0.6, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["c"]:                                    # every boy turns into Kanha before Brahma ji's eyes
            bj.braj_meadow(ctx, t)
            lotus_cloud(ctx, 540, 760, 0.9, t)
            bj.brahma(ctx, 540, 740, 0.5, pose="sit", mood="shock" if t > b["g"] else "calm", t=t)
            for i, x in enumerate((140, 400, 680, 940)):
                q = clamp((t - b["g"] - 0.15 * i) / 0.4)
                y = 1230 + 30 * (i % 2)
                if q < 1:
                    ctx.push_group()
                    bj.gwala(ctx, x, y, 0.62, kind=i, mood="happy", arms=("down", "down"), stick=True)
                    ctx.pop_group_to_source()
                    ctx.paint_with_alpha(1 - q)
                if q > 0:
                    ctx.push_group()
                    tn.bal_kanha(ctx, x, y, 0.56, mood="happy", flute=True, glow=0.8)
                    ctx.pop_group_to_source()
                    ctx.paint_with_alpha(q)
                    if q < 1:
                        sparkles(ctx, t, x, y - 300, 100, n=8, a=1 - q, seed=i)
        else:                                             # Brahma ji kneels in pranam, Kanha blesses
            u = clamp((t - b["c"]) / (d - b["c"]))
            ctx.save()
            camera(ctx, lerp(1.25, 1.15, ease_in_out(u)), 540, 1000, 540, 880)
            bj.braj_meadow(ctx, t)
            glow(ctx, 740, 800, 520, GOLD_L, 0.6)
            dn = ease_in_out(clamp(u * 2.2))
            bj.brahma(ctx, 330, 1260 - 30 * (1 - dn), 0.56, pose="kneel", mood="moved", t=t)
            tn.bal_kanha(ctx, 790, 1260, 0.74, mood="happy_closed" if u > 0.25 else "happy", flute=False, glow=1.0,
                         flip=True)
            ctx.restore()
            petals(ctx, t, n=22, a=clamp(u * 3))
        if t > d - 0.35:                                  # loop: fade into the hook frame
            ctx.push_group()
            Chori().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Chori, Bhojan, Dhoondh, Roop, Saal, Charan]
SCENE_CLASSES = {"chori": Chori, "bhojan": Bhojan, "dhoondh": Dhoondh, "roop": Roop, "saal": Saal, "charan": Charan}

UPLOAD = {
    "titles": [
        "Brahma Ji Ne Kanha Ke Bachde Kyun Churaye? #shorts",
        "Brahma Ji Ne Gwale Chura Liye... Phir Kanha Khud Sab Ban Gaye #shorts",
        "Kanha Ek Saal Tak Har Bachda Bane Rahe... Brahma Ji Kyun Jhuke? #shorts",
    ],
    "thumb_text": "KISNE CHURAYE?",
    "queries": ["brahma ji ne kanha", "kanha ke bachde", "bal leela"],
    "description": (
        "Brahma ji ne Kanha ke bachde kyun churaye? Bal leela: Brahma vimohan leela.\n"
        "Yamuna kinare vana-bhojan ho raha tha, tabhi bachde gaayab ho gaye. Kanha dhoondhne gaye, lautkar dekha to "
        "gwale bhi gaayab the. Tab Kanha khud har bachda aur har gwala ban gaye, aur poore ek saal tak kisi ko pata "
        "nahi chala. Brahma ji lautkar aaye to har gwale mein Bhagwan dikhe, aur woh charnon mein gir pade.\n\n"
        "Bal Leela - Episode 1. Srot: Shrimad Bhagavata Purana, Dasham Skandha, Adhyay 13-14 "
        "(kuch varnano mein gwale chaturbhuj Vishnu roop mein dikhe).\n\n"
        "Aapke hisaab se yeh Brahma ji ki pariksha thi, ya Kanha ki leela?"
    ),
    "tags": [
        "bal leela", "kanha ki leela", "brahma vimohan leela", "brahma ji ne bachde churaye", "krishna bal leela",
        "bhagavata purana", "shri krishna", "kanha", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#Kanha", "#BalLeela"],
    "pinned_comment": (
        "Brahma ji ne Kanha ki PARIKSHA li, ya Kanha ne Brahma ji ko LEELA dikhayi? Aapka jawab kya hai? 🙏 "
        "Agli Bal Leela kaunsi dekhni hai, woh bhi likho. Jai Shri Krishna"
    ),
}


def thumbnail(ctx):
    """Cover: Brahma ji on his lotus above, the golden swirl, Kanha smiling below."""
    bj.braj_meadow(ctx, 0.0)
    glow(ctx, 540, 760, 600, GOLD_L, 0.6)
    lotus_cloud(ctx, 540, 900, 1.0, 0.0)
    bj.brahma(ctx, 540, 880, 0.6, pose="sit", mood="calm")
    for i in range(30):
        an = i * 0.6
        rr = 80 + i * 14
        circle(ctx, 540 + rr * math.cos(an), 1000 + 0.45 * rr * math.sin(an), 7, GOLD_L, 0.9)
    bj.bachda(ctx, 230, 1380, 0.6, kind=0)
    tn.bal_kanha(ctx, 760, 1720, 0.8, mood="happy_closed", flute=True, glow=1.0)
    tn.paper_label(ctx, 540, 300, HOOK, red=("KISNE",), size=64, bg=hexc("#FFD93B"), rot=-0.03, seed=7)
