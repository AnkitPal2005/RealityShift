"""Krishna Ne Kele Ka Chhilka Kyun Khaya? (~60 s one-off length test, user 16 Dec 2026: question in the hook, answer in the last line).

  1 sawaal   - the question picture: Krishna eats a banana skin in a mud hut -> close-up
  2 bhog     - Duryodhan's hall and the royal feast -> along the golden bowls
  3 uthe     - Krishna looks at the food -> walks out, Duryodhan left behind
  4 gussa    - Duryodhan's angry face -> he points at his hall
  5 prem     - Krishna's calm answer -> the gold of the feast turns grey
  6 paidal   - the dusk path to Vidur's hut
  7 dwaar    - the door opens, Vidur's wife stands there
  8 aansu    - Krishna in the doorway -> her tears
  9 kele     - a small bunch of bananas -> she feeds him
 10 khoyi    - her spell-bound eyes -> the fruit falls to the floor -> the skin goes to his mouth
 11 muskaan  - Krishna eats and smiles
 12 vidur    - Vidur at the door -> his shocked face
 13 asli     - Vidur kneels and offers the real fruit, his wife in tears
 14 swaad    - Krishna speaks -> Vidur listens
 15 jawaab   - the answer: love, not food -> all three in golden light; loop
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
from core.hook_text import hook_text
from core import hastinapur as h
from core import murti as m
from core import parivar as p
import core.devta as dv
from core.murti import GOLD_L, soft

from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _film_grain
from kathas.geeta_niyam_15_sapna import camera, flash, rays, shade, sparks

TOPIC = "KRISHNA NE KELE KA CHHILKA KYUN KHAYA VIDUR KI KUTIYA"
OUTPUTS = {"edge": "krishna_kela_chhilka_short.mp4", "files": "krishna_kela_chhilka_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 76
MUSIC_SEED = 1612
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
LENGTH_TEST_SECONDS = 68   # one-off 1-minute test approved by the user, 16 Dec 2026
LENGTH_TEST_WORDS = 175

SOURCES = [
    "Mahabharata, Udyoga Parva (Bhagavad Yana Parva): Shri Krishna declines Duryodhana's food in Hastinapura, saying food is taken "
    "out of love or in distress, and eats at Vidura's house.",
    "Bhakti folk tradition (retold in katha and bhajans): Vidura's wife, lost in devotion, feeds Krishna the banana peels. Not in the "
    "critical Mahabharata text; the description says so.",
    "Bhagavad Gita 9.26 (patram pushpam phalam toyam: He accepts what is offered with devotion).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("sawaal", "Krishna seated in a mud hut eats a banana skin from a village woman's hand; close-up",
       [("कृष्ण ने मीठा केला छोड़कर,", "KRISHNA NE MEETHA KELA CHHODKAR,"), ("उसका छिलका क्यों खाया।", "USKA CHHILKA KYUN KHAYA.")], "build"),
    _s("bhog", "Duryodhan shows Krishna his golden hall and a long table of food",
       [("उस दिन दुर्योधन ने", "US DIN DURYODHAN NE"), ("कृष्ण के लिए,", "KRISHNA KE LIYE,"), ("छप्पन भोग सजाए थे।", "CHHAPPAN BHOG SAJAYE THE.")]),
    _s("uthe", "Krishna looks at the food, then walks out of the hall; Duryodhan stands behind",
       [("पर कृष्ण ने थाली देखी,", "PAR KRISHNA NE THALI DEKHI,"), ("और बिना खाए", "AUR BINA KHAYE"), ("उठकर चल दिए।", "UTHKAR CHAL DIYE.")]),
    _s("gussa", "Duryodhan's angry face; he sweeps his arm at the hall",
       [("दुर्योधन गुस्से में बोला कि,", "DURYODHAN GUSSE MEIN BOLA KI,"), ("मेरे महल में", "MERE MAHAL MEIN"), ("ऐसी क्या कमी है।", "AISI KYA KAMI HAI.")], "low"),
    _s("prem", "Krishna's calm face; the golden feast loses its colour",
       [("कृष्ण बोले कि", "KRISHNA BOLE KI"), ("यहाँ भोजन तो है,", "YAHAN BHOJAN TO HAI,"), ("पर प्रेम नहीं है।", "PAR PREM NAHI HAI.")], "awe"),
    _s("paidal", "Krishna walks the dusk path to a small thatched hut",
       [("फिर वो पैदल चलकर,", "PHIR VO PAIDAL CHALKAR,"), ("विदुर की छोटी सी", "VIDUR KI CHHOTI SI"), ("कुटिया पर पहुंचे।", "KUTIYA PAR PAHUNCHE.")]),
    _s("dwaar", "The wooden door opens; Vidur's wife stands in lamplight",
       [("विदुर घर पर नहीं थे,", "VIDUR GHAR PAR NAHI THE,"), ("और उनकी पत्नी ने", "AUR UNKI PATNI NE"), ("दरवाजा खोला।", "DARWAZA KHOLA.")]),
    _s("aansu", "Krishna in the doorway with the evening behind him; her tears of joy",
       [("सामने कृष्ण को देखा,", "SAMNE KRISHNA KO DEKHA,"), ("तो वो खुशी से रो पड़ी।", "TO VO KHUSHI SE RO PADI.")], "awe"),
    _s("kele", "A small bunch of bananas on the mat; she peels one and feeds him",
       [("घर में बस", "GHAR MEIN BAS"), ("थोड़े से केले थे,", "THODE SE KELE THE,"), ("तो वो वही", "TO VO VAHI"), ("छीलकर खिलाने लगी।", "CHHEELKAR KHILANE LAGI.")]),
    _s("khoyi", "Her spell-bound eyes; the white fruit falls to the floor; the skin goes to his mouth",
       [("पर वो कृष्ण को देखने में", "PAR VO KRISHNA KO DEKHNE MEIN"), ("इतनी खो गई,", "ITNI KHO GAYI,"), ("कि केला", "KI KELA"), ("नीचे गिराती रही", "NEECHE GIRATI RAHI"),
        ("और छिलका", "AUR CHHILKA"), ("खिलाती रही।", "KHILATI RAHI.")], "build"),
    _s("muskaan", "Krishna chews the skin and smiles",
       [("कृष्ण भी मुस्कुराते रहे,", "KRISHNA BHI MUSKURATE RAHE,"), ("और चुपचाप", "AUR CHUPCHAP"), ("छिलके खाते रहे।", "CHHILKE KHATE RAHE.")]),
    _s("vidur", "Vidur stops at the door; his shocked face",
       [("तभी विदुर आए,", "TABHI VIDUR AAYE,"), ("और ये देखकर", "AUR YE DEKHKAR"), ("चीख पड़े।", "CHEEKH PADE.")], "low"),
    _s("asli", "Vidur kneels and offers the real fruit; his wife is in tears",
       [("उन्होंने जल्दी से", "UNHONE JALDI SE"), ("केला छीला,", "KELA CHHEELA,"), ("और कृष्ण को", "AUR KRISHNA KO"), ("अपने हाथ से खिलाया।", "APNE HAATH SE KHILAYA.")]),
    _s("swaad", "Krishna speaks with the fruit in his hand; Vidur listens",
       [("कृष्ण बोले विदुर", "KRISHNA BOLE VIDUR"), ("केला मीठा है,", "KELA MEETHA HAI,"), ("पर छिलके जैसा", "PAR CHHILKE JAISA"), ("स्वाद इसमें नहीं है।", "SWAAD ISMEIN NAHI HAI.")], "awe"),
    _s("jawaab", "Krishna's loving face, then all three in golden light; cross-fade to scene 1",
       [("क्योंकि भगवान भोजन नहीं,", "KYUNKI BHAGWAN BHOJAN NAHI,"), ("खिलाने वाले का", "KHILANE WALE KA"), ("प्रेम चखते हैं।", "PREM CHAKHTE HAIN.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "BHAGWAN": hexc("#82C4FF"), "CHHILKA": GOLD_A, "CHHILKE": GOLD_A, "KELA": GOLD_A, "KELE": GOLD_A, "KYUN": SAFF,
    "DURYODHAN": hexc("#FF8A80"), "GUSSE": hexc("#FF8A80"), "CHHAPPAN": GOLD_A, "PREM": hexc("#FF9EB5"), "NAHI": hexc("#FF8A80"), "VIDUR": hexc("#69F0AE"),
    "KHUSHI": hexc("#69F0AE"), "SWAAD": hexc("#69F0AE"), "CHEEKH": hexc("#FF8A80"),
})

SIDE_L = ((-120, -580), (-100, -470))          # relaxed arm, screen left
SIDE_R = ((120, -580), (100, -470))


# =============================================================================
# Figures in action
# =============================================================================
def k_eat(ctx, x, y, s, t, bite=0.2, look=0.0, fruit=False, **kw):
    """Shri Krishna brings the skin (or the fruit) to his own mouth and chews."""
    bob = 7 * max(0.0, math.sin(t * 3.2))

    def front(c):
        if fruit:
            h.banana(c, 34, -762 + bob, 0.56, 0.55, True)
        else:
            h.peel(c, 52, -748 + bob, 0.50, 2.05, t, bite)
        for k in range(3):                                                    # fingers close over it
            m.tube(c, [(76 - 4 * k, -742 + 9 * k + bob), (54 - 3 * k, -752 + 9 * k + bob)], [5.4, 4.4], m.BLUE, 7, 1)
    m.krishna(ctx, x, y, s, t, joints=(*SIDE_L, (134, -606), (80, -712 + bob)), look=look, mouth=0.22 + 0.22 * math.sin(t * 8.5), front=front, **kw)


def feed(ctx, t, u=1.0, what="peel", mood="bhav", tear=0.5, y=1430, s=1.16, kx=735, vx=352, chew=True, gold=0.0):
    """She feeds him: Krishna on the right, Vidur's wife on the left. u moves her hand from her lap to his mouth."""
    if gold > 0:
        glow(ctx, kx, y - 480 * s, 560, hexc("#FFD27A"), 0.5 * gold)
    m.krishna(ctx, kx, y, s, t, sit=True, joints=(*SIDE_L, *SIDE_R), look=-0.6, mouth=(0.2 + 0.25 * abs(math.sin(t * 7))) if chew and u > 0.8 else 0.55 * clamp(u * 2 - 1))
    tx, ty = (kx - vx) / s - 62, -764                                        # his lips in her own units
    wx, wy = lerp(96, tx - 22, u), lerp(-500, ty + 40, u)
    ex, ey = lerp(126, 176, u), lerp(-570, -640, u)

    def front(c):
        if what == "peel":
            h.peel(c, wx + 30, wy - 34, 0.62, lerp(0.2, -1.1, u), t, 0.1)
        else:
            h.banana(c, wx + 38, wy - 40, 0.62, -0.3, True)
    h.vidurani(ctx, vx, y, s, t, mood, sit=True, look=(0.85, -0.12), tear=tear, joints=((-120, -572), (-84, -486), (ex, ey), (wx, wy)), kinds=("relaxed", "relaxed"), front=front)


def hook_wide(ctx, t):
    """The question picture."""
    h.kutiya(ctx, t, 0.5)
    feed(ctx, t, 1.0, y=1440, s=1.22, kx=748, vx=340, gold=1.0)
    litter(ctx, 5)
    h.bunch(ctx, 960, 1560, 1.0, 3)
    sparks(ctx, t, 16, GOLD_L, a=0.6)


def litter(ctx, n, y=1545):
    """White fruit lying wasted on the mat."""
    for k in range(n):
        x, yy = 110 + 150 * k + 40 * rnd(k, 3), y + 70 * rnd(k, 4)
        soft(ctx, x, yy + 26, 66, 12, (0, 0, 0), 0.45)
        h.banana(ctx, x, yy, 0.95, -0.5 + rnd(k, 5), True)


def blur_room(ctx, t, z=1.9, fx=620, fy=760, gold=0.3, veil=0.22, place=h.kutiya):
    """The set, closer and darker, behind a close-up."""
    ctx.save()
    camera(ctx, z, fx, fy, 540, 800)
    place(ctx, t, gold)
    ctx.restore()
    shade(ctx, "#140604", veil)


def walk_bob(t, s):
    return -abs(math.sin(t * 5.2)) * 12 * s


# =============================================================================
# Scenes
# =============================================================================
class Two(Cued):
    """A scene of two shots: the second starts on the word CUT."""
    CUT, FRAC, SFX = "", 0.5, ()

    def c(self, d):
        return min(d - 0.7, max(0.9, self.cue(self.CUT, d * self.FRAC) - 0.05)) if self.CUT else d * self.FRAC

    def events(self, d):
        return [((self.c(d) if at == "c" else at), n) for at, n in self.SFX]

    def draw(self, ctx, t, d):
        c = self.c(d)
        if t < c:
            self.one(ctx, t, clamp(t / c), d)
        else:
            self.two(ctx, t, clamp((t - c) / (d - c)), d)
        _film_grain(ctx, t)


class Sawaal(Two):
    CUT, SFX = "USKA", ((0.05, "shimmer"), ("c", "ghanti"))

    def one(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, lerp(1.0, 1.09, ease_in_out(u)), 560, 820)
        hook_wide(ctx, t)
        ctx.restore()
        hook_text(ctx, t, "KELA CHHODKAR", "CHHILKA KYUN KHAYA?", hold=9, y=196)

    def two(self, ctx, t, u, d):
        blur_room(ctx, t, gold=0.7, fx=700)
        s = lerp(2.15, 2.42, ease_in_out(u))
        k_eat(ctx, 540, 660 + 800 * s, s, t, look=-0.15)
        sparks(ctx, t, 20, GOLD_L)


class Bhog(Two):
    CUT, SFX = "CHHAPPAN", ((0.05, "boom"), ("c", "shimmer"))

    def one(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 800)
        h.mahal(ctx, t)
        m.krishna(ctx, 770, 1345, 1.0, t, pose="stand", look=-0.5)
        q = ease_in_out(clamp(t / 0.7))
        h.purush(ctx, 300, 1345, 1.04, t, "duryodhan", "smile", joints=((-126, -570), (-110, -464), (lerp(126, 176, q), -612), (lerp(110, 262, q), lerp(-464, -560, q))),
                 kinds=("relaxed", "open"), look=(0.7, 0), talk=True)
        h.bhog(ctx, t, y=1420)
        ctx.restore()

    def two(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, 1.45, lerp(330, 760, ease_in_out(u)), 1010, 540, 700)
        h.mahal(ctx, t, 0.35)
        h.bhog(ctx, t, y=880, rows=4, steam=1.6)
        ctx.restore()
        for k in range(9):                                                    # glints on the gold
            soft(ctx, W * rnd(k, 1), 500 + 900 * rnd(k, 2), 26, 26, (1, 1, 0.85), 0.8 * max(0, math.sin(t * 4 + k * 2)) ** 6)


class Uthe(Two):
    CUT, SFX = "AUR BINA", ((0.1, "ghanti"), ("c", "whoosh"))

    def one(self, ctx, t, u, d):
        blur_room(ctx, t, 1.5, 540, 700, 0.25, 0.10, h.mahal)
        s = lerp(1.95, 2.10, u)
        m.krishna(ctx, 540, 560 + 800 * s, s, t, pose="stand", look=0.0)
        h.bhog(ctx, t, y=1240, rows=3)

    def two(self, ctx, t, u, d):
        h.mahal(ctx, t, 0.15)
        h.purush(ctx, 250, 1290, 0.80, t, "duryodhan", "shock", look=(0.7, 0.2), joints=((-126, -570), (-110, -464), (150, -600), (215, -670)), kinds=("relaxed", "open"))
        h.bhog(ctx, t, y=1330, rows=1, steam=0.6)
        s = lerp(1.05, 1.62, u)                                               # he leaves the table and comes towards us
        yy = lerp(1500, 1800, u)
        soft(ctx, 690, yy, 190 * s, 24 * s, (0, 0, 0), 0.5)
        m.krishna(ctx, lerp(760, 650, u), yy + walk_bob(t, s), s, t, pose="stand")


class Gussa(Two):
    CUT, FRAC, SFX = "MERE", 0.45, ((0.05, "boom"), ("c", "soft_thud"))

    def one(self, ctx, t, u, d):
        blur_room(ctx, t, 1.6, 300, 700, 0.45, 0.2, h.mahal)
        soft(ctx, 540, 500, 700, 600, hexc("#C8201E"), 0.35)
        s = lerp(2.5, 2.85, ease_in_out(u))
        h.purush(ctx, 540, 660 + 800 * s, s, t, "duryodhan", "anger", talk=True, shiver=0.5, look=(0.4, 0))

    def two(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, lerp(1.12, 1.02, u), 420, 760)
        h.mahal(ctx, t, 0.12)
        m.krishna(ctx, 800, 1370, 1.0, t, pose="stand", look=-0.6)
        q = ease_out_back(clamp((t - self.c(d)) / 0.4))
        h.purush(ctx, 320, 1400, 1.18, t, "duryodhan", "anger", talk=True, look=(0.6, -0.1),
                 joints=((lerp(-126, -176, q), lerp(-570, -690, q)), (lerp(-110, -232, q), lerp(-464, -800, q)), (160, -640), (212, -740)), kinds=("open", "open"))
        h.bhog(ctx, t, y=1440, rows=2)
        ctx.restore()


class Prem(Two):
    CUT, FRAC, SFX = "PAR PREM", 0.6, ((0.05, "ghanti"), ("c", "soft_thud"))

    def one(self, ctx, t, u, d):
        blur_room(ctx, t, 1.6, 700, 700, 0.3, 0.1, h.mahal)
        glow(ctx, 540, 620, 620, hexc("#FFD27A"), 0.45)
        s = lerp(2.35, 2.6, ease_in_out(u))
        m.krishna(ctx, 540, 690 + 800 * s, s, t, pose="stand", look=-0.3, mouth=0.15 + 0.5 * abs(math.sin(t * 8)) * (0.5 + 0.5 * math.sin(t * 3)))

    def two(self, ctx, t, u, d):
        g = ease_in_out(clamp(u * 1.7))
        ctx.save()
        camera(ctx, lerp(1.0, 1.07, u), 540, 900)
        h.mahal(ctx, t, 0.15 + 0.40 * g)
        m.krishna(ctx, 560, 1175, 0.92, t, pose="stand")                      # the only light left in the hall
        h.bhog(ctx, t, y=1180, rows=4, grey=g)
        ctx.restore()
        sparks(ctx, t, 18, GOLD_L, y0=1000, a=0.7)


class Paidal(Two):
    CUT, FRAC, SFX = "VIDUR", 0.4, ((0.05, "whoosh"), ("c", "shimmer"))

    def one(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, 1.5, 330, 900, 540, 800)
        h.gaon(ctx, t)
        ctx.restore()
        s = lerp(1.55, 1.78, u)
        m.krishna(ctx, lerp(470, 560, u), 640 + 800 * s + walk_bob(t, s), s, t, pose="stand")
        sparks(ctx, t, 16, hexc("#FFF08A"), a=0.8)

    def two(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 700, 1000)
        h.gaon(ctx, t)
        s = lerp(0.82, 0.66, u)
        x, y = lerp(500, 640, u), lerp(1600, 1370, u)
        for k in range(7):                                                    # glowing foot-prints on the path
            q = k / 7
            if q < 0.2 + u:
                soft(ctx, lerp(470, x, q) + 22 * (-1) ** k, lerp(1800, y, q) + 16, 34, 12, GOLD_L, 0.9)
        soft(ctx, x, y, 100, 16, (0, 0, 0), 0.5)
        m.krishna(ctx, x, y + walk_bob(t, s), s, t, pose="stand")
        ctx.restore()


def darwaza(ctx, t, op, inside):
    """Vidur's door seen from the step, opening on the lamplit room."""
    for k in range(1):
        g = cairo.LinearGradient(0, 0, W, H)
        for at, c in ((0, "#A8683E"), (0.5, "#D09460"), (1, "#5E2E16")):
            g.add_color_stop_rgb(at, *hexc(c)[:3])
        ctx.set_source(g)
        ctx.rectangle(-200, -200, W + 400, H + 400)
        ctx.fill()
    h._mitti(ctx, 0, 200, W, 1500, 40, 3)
    for side in (-1, 1):
        for k in range(8):
            x, y = 540 + side * 440, 560 + 130 * k
            line(ctx, [(x - 40, y), (x, y - 44), (x + 40, y), (x, y + 44), (x - 40, y)], hexc("#FFF2DC"), 6, 0.75)
            circle(ctx, x, y, 9, hexc("#C8402E"))
    for o, c in ((46, "#2E140A"), (34, "#8A5426"), (8, "#3E1E0C")):
        ctx.rectangle(200 - o, 330 - o, 680 + 2 * o, 1400)
        rgba(ctx, hexc(c))
        ctx.fill()
    ctx.save()
    ctx.rectangle(200, 330, 680, 1300)
    ctx.clip()
    inside(ctx)
    ctx.restore()
    for side in (-1, 1):                                                      # two plank leaves swing inwards
        w = 340 * (1 - 0.80 * op)
        x0 = 200 if side < 0 else 880 - w
        g = cairo.LinearGradient(x0, 0, x0 + w, 0)
        a, b = ("#A86A34", "#4A2410") if side < 0 else ("#5A2E14", "#A06430")
        g.add_color_stop_rgb(0, *hexc(a)[:3])
        g.add_color_stop_rgb(1, *hexc(b)[:3])
        ctx.rectangle(x0, 330, w, 1300)
        ctx.set_source(g)
        ctx.fill()
        for k in range(1, 5):
            line(ctx, [(x0 + w * k / 5, 330), (x0 + w * k / 5, 1630)], hexc("#2E140A"), 4, 0.8)
        for y in (470, 900, 1330):
            ctx.rectangle(x0, y, w, 34)
            rgba(ctx, hexc("#3E1E0C"), 0.9)
            ctx.fill()
            for k in range(5):
                circle(ctx, x0 + w * (k + .5) / 5, y + 17, 7 * (1 - .6 * op), hexc("#D8A24A"))
    for k in range(13):                                                       # mango leaves and marigold over the door
        x = 190 + 58 * k
        m.form(ctx, [(x - 16, 300), (x, 290), (x + 16, 300), (x + 9, 356), (x, 384), (x - 9, 356)], hexc("#8AC05A"), hexc("#1E4A1C"), (x - 16, 300), (x + 16, 380), k=0.15, w=1.4)
        circle(ctx, x + 29, 306, 17, hexc("#B85A0A"))
        circle(ctx, x + 28, 303, 15, hexc("#FF9A1E") if k % 2 else hexc("#FFC62E"))
    ctx.rectangle(-200, 1620, W + 400, 500)
    rgba(ctx, hexc("#4A2412"))
    ctx.fill()


class Dwaar(Two):
    CUT, FRAC, SFX = "AUR", 0.42, ((0.1, "soft_thud"), ("c", "whoosh"))

    def inside(self, ctx, t, a):
        ctx.save()
        camera(ctx, 1.25, 640, 800, 540, 800)
        h.kutiya(ctx, t, 0.4)
        ctx.restore()
        if a > 0:
            h.vidurani(ctx, 540, 660 + 800 * 1.34, 1.34, t, "calm" if a < 0.6 else "shock", pose="hold", look=(0, -0.1), lit=0.4)

    def one(self, ctx, t, u, d):                                              # his light falls on the closed door
        ctx.save()
        camera(ctx, lerp(1.0, 1.06, u), 540, 900)
        darwaza(ctx, t, 0.0, lambda c: None)
        ctx.restore()
        soft(ctx, 540, 900, 700, 900, hexc("#FFC86A"), 0.15 + 0.35 * u)
        s = 1.2
        m.hand(ctx, 700, 1060 - 10 * abs(math.sin(t * 9)), -0.5, m.BLUE, "fist", 4.2, 1)
        m.tube(ctx, [(1330, 2080), (960, 1480), (706, 1070 - 10 * abs(math.sin(t * 9)))], [74 * s, 60 * s, 44], m.BLUE, 22, 2)
        m.hand(ctx, 700, 1060 - 10 * abs(math.sin(t * 9)), -0.5, m.BLUE, "fist", 4.2, 1)
        m.band(ctx, 742, 1130, 1.05, 56, 34, True)

    def two(self, ctx, t, u, d):
        q = ease_in_out(clamp(u * 1.8))
        ctx.save()
        camera(ctx, lerp(1.06, 1.16, u), 540, 760)
        darwaza(ctx, t, q, lambda c: self.inside(c, t, q))
        ctx.restore()
        glow(ctx, 540, 900, 700, hexc("#FFC86A"), 0.22 * q)


class Aansu(Two):
    CUT, FRAC, SFX = "TO VO", 0.45, ((0.05, "ghanti"), ("c", "shimmer"))

    def one(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, 1.2, 300, 900, 540, 800)
        h.gaon(ctx, t)
        ctx.restore()
        rays(ctx, 540, 560, t, 0.6)
        s = lerp(1.5, 1.66, ease_in_out(u))
        m.krishna(ctx, 540, 610 + 800 * s, s, t, pose="bless")
        for x in (-70, 1010):                                                 # seen through the door frame
            m.form(ctx, [(x, -60), (x + 140, -60), (x + 140, H + 60), (x, H + 60)], hexc("#7A4A22"), hexc("#2A1206"), (x, 0), (x + 140, 0), k=0.01, w=4)
        dv.petals(ctx, t, n=18, seed=21, a=0.8)

    def two(self, ctx, t, u, d):
        blur_room(ctx, t, gold=0.5, fx=760)
        soft(ctx, 1000, 620, 620, 800, hexc("#FFD88A"), 0.40)
        s = lerp(2.5, 2.8, ease_in_out(u))
        h.vidurani(ctx, 540, 690 + 800 * s, s, t, "cry" if u < 0.35 else "smile", joints=h.NAMASTE, kinds=(None, None), tear=clamp(u * 1.5 + 0.1), look=(0.25, -0.3),
                   front=lambda c: m.joined_hands(c, 0, -616, h.R_SKIN, 1.1))
        sparks(ctx, t, 16, GOLD_L)


class Kele(Two):
    CUT, FRAC, SFX = "TO VO", 0.45, ((0.1, "soft_thud"), ("c", "shimmer"))

    def one(self, ctx, t, u, d):                                              # all she owns
        ctx.save()
        camera(ctx, 2.0, 540, 1400, 540, 960)
        h.kutiya(ctx, t, 0.2)
        ctx.restore()
        soft(ctx, 540, 1130, 420, 70, (0, 0, 0), 0.5)
        m.form(ctx, [(170, 1000), (910, 1000), (800, 1130), (640, 1160), (440, 1160), (280, 1130)], hexc("#D89A5A"), hexc("#5A2C12"), (200, 1000), (860, 1150), k=0.1, w=3,
               inside=lambda: [line(ctx, [(170, 1012 + 24 * k), (910, 1012 + 24 * k)], hexc("#7A4418"), 6, 0.5) for k in range(7)])
        ctx.save()
        camera(ctx, lerp(1.0, 1.12, u), 540, 900)
        h.bunch(ctx, 540, 900, 2.7, 5)
        ctx.restore()
        q = ease_in_out(clamp((t - 0.35) / 0.8))                              # her hand reaches for them
        x, y = lerp(1180, 800, q), lerp(560, 800, q)
        m.tube(ctx, [(x + 420, y - 330), (x + 200, y - 170), (x, y)], [86, 70, 46], h.R_SKIN, 22, 2)
        m.hand(ctx, x, y, -2.25, h.R_SKIN, "relaxed", 4.6, -1)
        for k in range(4):
            xx, yy = x + 70 + 34 * k, y - 60 - 27 * k
            m.band(ctx, xx, yy, math.atan2(170, -200), 64, 18) if k % 2 else None

    def two(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 560, 850)
        h.kutiya(ctx, t, 0.4)
        feed(ctx, t, ease_in_out(clamp(u * 1.6)), "peel", "smile", 0.6, gold=0.7)
        h.bunch(ctx, 560, 1580, 0.95, 4)
        litter(ctx, 1)
        ctx.restore()


class Khoyi(Cued):
    """Three shots: her eyes, the falling fruit, the skin at his lips."""

    def beats(self, d):
        a = max(1.2, self.cue("KI KELA", d * 0.42) - 0.05)
        return a, max(a + 0.9, self.cue("AUR CHHILKA", d * 0.72) - 0.05)

    def events(self, d):
        a, b = self.beats(d)
        n = max(2, int((b - a) / 0.6))
        return [(0.05, "shimmer")] + [(a + 0.38 + (b - a - 0.3) * k / n, "soft_thud") for k in range(n)] + [(b, "ghanti")]

    def draw(self, ctx, t, d):
        a, b = self.beats(d)
        if t < a:
            u = clamp(t / a)
            blur_room(ctx, t, gold=0.5, fx=760)
            glow(ctx, 900, 600, 640, hexc("#FFD88A"), 0.55)
            s = lerp(2.35, 2.75, ease_in_out(u))
            h.vidurani(ctx, 540, 700 + 800 * s, s, t, "bhav", tear=0.75, look=(0.55, -0.15), joints=((-126, -566), (-58, -612), (126, -566), (58, -612)),
                       front=lambda c: (h.banana(c, -44, -650, 0.62, 0.9, True), h.peel(c, 50, -656, 0.62, -0.2, t)))
            for k in range(12):                                               # his form floats before her eyes
                q = (t * 0.25 + k / 12) % 1
                soft(ctx, 1000 - 420 * q, 420 + 300 * math.sin(k * 2.1 + q * 3), 16, 16, hexc("#9AD0FF") if k % 2 else GOLD_L, 0.8 * math.sin(math.pi * q))
        elif t < b:
            ctx.save()
            camera(ctx, 1.75, 520, 1480, 540, 1120)
            h.kutiya(ctx, t, 0.3)
            ctx.restore()
            n = max(2, int((b - a) / 0.6))
            step = (b - a - 0.3) / n
            for k in range(n + 2):
                at = a - 2 * step + step * k                                  # two already lie there when we cut
                if t < at:
                    continue
                q = clamp((t - at) / 0.38)
                x = (300, 760, 520, 220, 840, 600, 400)[k % 7]
                yf = (1010, 1060, 930, 1120, 900, 1140, 1040)[k % 7]
                y = lerp(-120, yf, q * q)
                if q >= 1:
                    y -= 46 * abs(math.sin(clamp((t - at - 0.38) / 0.3) * math.pi))
                soft(ctx, x, yf + 70, 190 * (0.3 + 0.7 * q), 30, (0, 0, 0), 0.5 * q)
                h.banana(ctx, x, y, 2.6, -0.4 + 1.1 * rnd(k, 6) + 3.0 * (1 - q), True)
            q = 0.5 + 0.5 * math.sin(t * 5)                                   # her careless hand at the top
            m.tube(ctx, [(-60, 60), (180, 120), (400, 190 + 16 * q)], [86, 66, 44], h.R_SKIN, 22, 2)
            m.hand(ctx, 400, 190 + 16 * q, 2.1, h.R_SKIN, "relaxed", 4.4, 1)
        else:
            u = clamp((t - b) / (d - b))
            blur_room(ctx, t, 1.3, 620, 800, 0.6, 0.08)
            s = 1.75
            feed(ctx, t, ease_in_out(clamp(0.35 + u * 1.8)), "peel", "bhav", 0.8, y=610 + (800 - m.SIT) * s, s=s, kx=790, vx=205, gold=1.0)
        _film_grain(ctx, t)


class Muskaan(Two):
    CUT, FRAC, SFX = "AUR CHUP", 0.5, ((0.05, "shimmer"), ("c", "soft_thud"))

    def one(self, ctx, t, u, d):
        blur_room(ctx, t, gold=0.8, fx=520)
        rays(ctx, 540, 620, t, 0.45)
        s = lerp(2.9, 3.2, ease_in_out(u))
        m.krishna(ctx, 540, 720 + 800 * s, s, t, pose="stand", look=-0.25)
        sparks(ctx, t, 18, GOLD_L)

    def two(self, ctx, t, u, d):
        blur_room(ctx, t, 1.2, 600, 900, 0.6, 0.05)
        s = lerp(1.62, 1.74, u)
        k_eat(ctx, 560, 600 + (800 - m.SIT) * s, s, t, bite=0.2 + 0.6 * u, look=-0.4, sit=True)
        for k in range(1 + int(u * 4)):                                       # empty skins gather beside him
            h.peel(ctx, 180 + 34 * k, 1390 - 18 * k, 1.5, 1.3 + 0.3 * rnd(k, 3), t)


class Vidur(Two):
    CUT, FRAC, SFX = "AUR YE", 0.42, ((0.05, "whoosh"), ("c", "boom"))

    def one(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, lerp(1.0, 1.10, u), 480, 900)
        h.kutiya(ctx, t, 0.3)
        q = ease_in_out(clamp(u * 1.5))
        h.purush(ctx, lerp(130, 205, q), 1270 + walk_bob(t, 0.9) * (1 - q), 0.94, t, "vidur", "calm" if u < 0.55 else "shock", look=(0.8, 0.1))
        feed(ctx, t, 1.0, "peel", "bhav", 0.6, y=1500, s=1.04, kx=845, vx=505)
        ctx.restore()

    def two(self, ctx, t, u, d):
        blur_room(ctx, t, fx=300, gold=0.1, veil=0.3)
        z = ease_out_back(clamp(u * 4))
        s = lerp(2.2, 2.65, z)
        h.purush(ctx, 540, 690 + 800 * s, s, t, "vidur", "shock", talk=u > 0.4, shiver=0.6, look=(0.3, 0.1),
                 joints=((-140, -600), (-104, -700), (140, -600), (104, -700)), kinds=("open", "open"))
        flash(ctx, t, self.c(d), "#FFF0D0", 0.5, 0.25)


class Asli(Two):
    CUT, FRAC, SFX = "AUR KRISHNA", 0.45, ((0.1, "soft_thud"), ("c", "ghanti"))

    def one(self, ctx, t, u, d):                                              # his quick hands peel the fruit
        blur_room(ctx, t, 2.0, 500, 1300, 0.2, 0.2)
        q = ease_in_out(u)
        for side in (-1, 1):
            x, y = 540 + side * lerp(120, 190, q), 960
            m.tube(ctx, [(540 + side * 560, 1560), (540 + side * 400, 1270), (x + side * 34, y + 74)], [96, 78, 48], h.V_SKIN, 22, 2)
        h.banana(ctx, 540, 800, 3.4, math.pi / 2 + 0.1, True)
        for side in (-1, 1):                                                  # strips fold down
            x1 = 540 + side * lerp(60, 250, q)
            m.form(ctx, [(540 - side * 6, 930), (540 + side * 56, 900), (lerp(540 + side * 58, x1, .6), lerp(700, 830, q)), (x1 + side * 22, lerp(600, 930, q)), (x1 - side * 18, lerp(640, 960, q)),
                         (540 + side * 40, 960)], h.PEEL[0] if side < 0 else h.PEEL[1], h.PEEL[2], (400, 700), (760, 980), k=0.15, w=2.5)
        m.form(ctx, [(484, 900), (596, 900), (600, 1010), (566, 1090), (514, 1090), (480, 1010)], h.PEEL[0], h.PEEL[2], (480, 900), (610, 1080), k=0.15, w=2.5)
        for side in (-1, 1):
            x, y = 540 + side * lerp(120, 190, q), 960
            m.hand(ctx, x + side * 34, y + 74, -side * 0.85, h.V_SKIN, "relaxed", 4.4, -side)

    def two(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 560, 850)
        h.kutiya(ctx, t, 0.5)
        h.vidurani(ctx, 150, 1330, 0.98, t, "cry", tear=0.9, joints=((-122, -580), (-30, -690), (122, -580), (30, -690)), kinds=("open", "open"), look=(0.7, 0.3))
        y, s, kx, vx = 1450, 1.14, 770, 425
        m.krishna(ctx, kx, y, s, t, sit=True, joints=(*SIDE_L, *SIDE_R), look=-0.6, mouth=0.2 + 0.25 * abs(math.sin(t * 7)))
        q = ease_in_out(clamp(u * 1.8))
        tx = (kx - vx) / s - 70
        wx, wy = lerp(110, tx - 22, q), lerp(-500, -634, q)                      # the kneeling rig is lowered less than the seated one
        h.purush(ctx, vx, y, s, t, "vidur", "sad", down=True, look=(0.8, 0), tear=0.4, joints=((-120, -576), (-70, -490), (lerp(126, 176, q), lerp(-570, -600, q)), (wx, wy)),
                 front=lambda c: h.banana(c, wx + 34, wy - 34, 0.60, -0.35, True))
        litter(ctx, 4, 1580)
        ctx.restore()


class Swaad(Two):
    CUT, FRAC, SFX = "PAR", 0.5, ((0.05, "ghanti"), ("c", "shimmer"))

    def one(self, ctx, t, u, d):
        blur_room(ctx, t, gold=0.6, fx=640)
        s = lerp(2.05, 2.2, ease_in_out(u))
        m.krishna(ctx, 540, 640 + 800 * s, s, t, joints=(*SIDE_L, (142, -600), (112, -696)), look=-0.35,
                  mouth=0.12 + 0.5 * abs(math.sin(t * 8)) * (0.5 + 0.5 * math.sin(t * 3.1)), front=lambda c: h.banana(c, 112, -748, 0.62, -0.9, True))

    def two(self, ctx, t, u, d):                                              # two offerings side by side
        blur_room(ctx, t, 1.5, 620, 900, 0.7, 0.15)
        glow(ctx, 720, 760, 560, hexc("#FFD27A"), 0.7)
        s = 1.9
        m.krishna(ctx, 540, 610 + 800 * s, s, t, joints=((-142, -600), (-118, -690), (142, -600), (118, -690)), look=0.35,
                  mouth=0.12 + 0.5 * abs(math.sin(t * 8)) * (0.5 + 0.5 * math.sin(t * 3.1)),
                  front=lambda c: (h.banana(c, -124, -742, 0.62, 0.7, True), glow(c, 124, -700, 110, GOLD_L, 0.5 + 0.2 * math.sin(t * 4)), h.peel(c, 122, -728, 0.78, 0.0, t)))
        sparks(ctx, t, 20, GOLD_L)


class Jawaab(Two):
    CUT, FRAC, SFX = "KHILANE", 0.42, ((0.05, "shimmer"), ("c", "ghanti"))

    def one(self, ctx, t, u, d):
        blur_room(ctx, t, gold=1.0, fx=560)
        rays(ctx, 540, 640, t, 0.7)
        s = lerp(2.6, 2.95, ease_in_out(u))
        m.krishna(ctx, 540, 720 + 800 * s, s, t, pose="stand", mouth=0.12 + 0.4 * abs(math.sin(t * 8)) * (0.5 + 0.5 * math.sin(t * 3.1)))
        dv.petals(ctx, t, n=18, seed=31, a=0.8)

    def two(self, ctx, t, u, d):
        ctx.save()
        camera(ctx, lerp(1.10, 1.0, ease_in_out(u)), 540, 800)
        h.kutiya(ctx, t, 1.0)
        glow(ctx, 540, 600, 800, hexc("#FFD27A"), 0.7)
        rays(ctx, 540, 620, t, 0.8)
        m.krishna(ctx, 540, 1400, 1.28, t, pose="bless", sit=True)
        h.vidurani(ctx, 225, 1560, 1.02, t, "smile", sit=True, tear=0.8, look=(0.6, -0.5), joints=h.NAMASTE, kinds=(None, None), front=lambda c: m.joined_hands(c, 0, -616, h.R_SKIN, 1.1))
        h.purush(ctx, 868, 1560, 1.0, t, "vidur", "smile", down=True, tear=0.7, look=(-0.6, -0.5), joints=h.NAMASTE, kinds=(None, None))
        h.peel(ctx, 520, 1590, 1.3, 1.2, t)
        ctx.restore()
        dv.petals(ctx, t, n=30, seed=32, a=0.9)
        sparks(ctx, t, 26, GOLD_L)
        flash(ctx, t, self.c(d), "#FFF0C0", 0.6, 0.35)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0)
            hook_text(ctx, 0.0, "KELA CHHODKAR", "CHHILKA KYUN KHAYA?", y=196)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Sawaal, Bhog, Uthe, Gussa, Prem, Paidal, Dwaar, Aansu, Kele, Khoyi, Muskaan, Vidur, Asli, Swaad, Jawaab]
SCENE_CLASSES = {sc["key"]: cls for sc, cls in zip(SPEC, SCENES)}

UPLOAD = {
    "titles": [
        "Krishna Ne Kela Chhodkar Chhilka Kyun Khaya? Jawab Rula Dega #shorts",
        "Krishna Ne Chhappan Bhog Kyun Thukra Diya? | Vidur Ki Kutiya #shorts",
        "Krishna Ne Kele Ka Chhilka Kyun Khaya? | Vidur Ki Kutiya #shorts",
    ],
    "title": "Krishna Ne Kele Ka Chhilka Kyun Khaya? | Vidur Ki Kutiya #shorts",
    "thumb_text": "CHHILKA KYUN KHAYA",
    "queries": ["krishna vidur kela chhilka", "krishna ne chhilka kyun khaya", "vidur ki kutiya krishna"],
    "description": (
        "Krishna ne kele ka chhilka kyun khaya? Duryodhan ne Shri Krishna ke liye chhappan bhog sajaye the, par Krishna bina khaye uth gaye aur "
        "Vidur ki chhoti si kutiya par pahunche. Vahan Vidur ki patni unhe dekhne mein itni kho gayi ki kela neeche girati rahi aur chhilka "
        "khilati rahi.\n\n"
        "Duryodhan ka bhojan chhodkar Vidur ke ghar khana Mahabharat (Udyog Parva) mein aata hai. Kele ke chhilke wala prasang bhakti parampara "
        "ki lok-katha hai.\n\n"
        "Bhagavad Gita 9.26: jo prem se patta, phool, phal ya jal arpan kare, Bhagwan use sweekar karte hain."
    ),
    "tags": ["krishna vidur katha", "kele ka chhilka", "vidur ki kutiya", "krishna aur duryodhan", "chhappan bhog", "mahabharat katha", "krishna leela", "bhakti katha", "divya rahasya"],
    "hashtags": ["#Shorts", "#Krishna", "#Mahabharat"],
    "pinned_comment": (
        "Aapko kya lagta hai: Bhagwan ko BADA BHOG chahiye, ya SACHCHA PREM? Ek shabd mein likho, BHOG ya PREM 🙏"
    ),
}


def thumbnail(ctx):
    hook_wide(ctx, 0.5)
    hook_text(ctx, 0.0, "KELA CHHODKAR", "CHHILKA KYUN KHAYA?", y=170)
    text(ctx, "DIVYA RAHASYA", 540, 1760, 40, GOLD_A, a=0.9)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
