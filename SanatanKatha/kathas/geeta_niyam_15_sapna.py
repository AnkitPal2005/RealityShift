"""28 Din, 28 Geeta Niyam - Day 15: Maa Ka Diya (~24s, 8 scenes, loop).

  1. diya    - The question: Ankit about to give up; Maa shelters one flame, Shri Krishna's golden form between them
  2. geeta   - Today's niyam is for you: scattered lights gather into one beam that reaches the star
  3. bechne  - Ankit walks to the door to sell his books
  4. aandhi  - The window bursts open, the row of diyas dies one by one
  5. maa     - In the dark: two hands around the last flame, then Maa's face in its light
  6. jale    - Her hands glow hot, a tear falls, she does not let go; the books slip from Ankit's hand
  7. kanha   - Shri Krishna's golden hands close over Maa's hands; every diya lights again
  8. jud     - Maa's hand on Ankit's head, his book open, Shri Krishna smiling behind them; loop
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, rnd  # noqa: F401
from core.hook_text import hook_text
import core.devta as dv
from core.devta import ell, gem, group, ink, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET, home_altar
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF, ankit
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_11_faisla import golden_krishna
from kathas.geeta_niyam_13_uthna import ankit_body
from kathas import maa_papa_mannat as ghar_log
from longform.mahabharat_3_shrap import _anat_arm, _grad_poly, _sundar_krishna_head, adult_krishna

TOPIC = "28 DIN 28 GEETA NIYAM DAY 15 APNE SAPNE PAR TIKNA"
OUTPUTS = {"edge": "geeta_niyam_15_sapna_short.mp4", "files": "geeta_niyam_15_sapna_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 82
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 2.41 (vyavasayatmika buddhir ekeha: the resolute mind is one-pointed, the irresolute mind has "
    "endless branches) - paraphrased in simple words.",
    "Bhagavad Gita 6.19 (a lamp that does not flicker in a windless place: the image of the steady mind).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday character).",
]

SPEC = [
    {
        "key": "diya", "text": "",
        "visual": "Storm night: Ankit with tied books, Maa sheltering one flame, Shri Krishna's golden form between them",
        "vo": [("build", [("क्या आप बार बार फेल होकर,", "KYA AAP BAAR BAAR FAIL HOKAR,"),
                          ("अपना सपना छोड़ने वाले हो।", "APNA SAPNA CHHODNE WALE HO.")], 0.04)],
    },
    {
        "key": "geeta", "text": "",
        "visual": "Night sky: scattered lights gather into one beam that reaches the star, Krishna blessing",
        "vo": [("awe", [("तो आज का पंद्रहवां गीता नियम,", "TO AAJ KA 15VA GEETA NIYAM,"),
                        ("आपके लिए है।", "AAPKE LIYE HAI.")], 0.04)],
    },
    {
        "key": "bechne", "text": "",
        "visual": "Evening room: Ankit carries his tied-up books to the door, Krishna watching behind him",
        "vo": [("tell", [("अंकित किताबें बेचने निकला,", "ANKIT KITABEIN BECHNE NIKLA,")], 0.04)],
    },
    {
        "key": "aandhi", "text": "",
        "visual": "The window bursts open and the row of diyas dies one by one",
        "vo": [("low", [("तो आंधी में", "TO AANDHI MEIN"),
                        ("सारे दीये बुझ गए।", "SAARE DIYE BUJH GAYE.")], 0.04)],
    },
    {
        "key": "maa", "text": "",
        "visual": "Darkness: two hands around the last flame, then Maa's face appears in its light",
        "vo": [("low", [("अंधेरे में माँ,", "ANDHERE MEIN MAA,"),
                        ("उसके नाम का दीया", "USKE NAAM KA DIYA"),
                        ("हाथों से बचा रही थी।", "HAATHON SE BACHA RAHI THI.")], 0.04)],
    },
    {
        "key": "jale", "text": "",
        "visual": "Her hands glow hot, a tear falls but she holds on; the books slip from Ankit's hand",
        "vo": [("awe", [("हाथ जल रहे थे,", "HAATH JAL RAHE THE,"),
                        ("पर वो बोली तेरा दीया", "PAR VO BOLI TERA DIYA"),
                        ("नहीं बुझने दूंगी।", "NAHI BUJHNE DOONGI.")], 0.04)],
    },
    {
        "key": "kanha", "text": "",
        "visual": "Shri Krishna's golden hands close over Maa's hands; all the diyas light up again",
        "vo": [("awe", [("तब कान्हा बोले,", "TAB KANHA BOLE,"),
                        ("अपने सपने पर टिके रहो।", "APNE SAPNE PAR TIKE RAHO.")], 0.04)],
    },
    {
        "key": "jud", "text": "",
        "visual": "Maa's hand on Ankit's head, his book open, Shri Krishna smiling behind them; cross-fade to Scene 1",
        "vo": [("punch", [("माँ के लिए जीतना है,", "MAA KE LIYE JEETNA HAI,"),
                          ("तो हमारे साथ जुड़ जाओ।", "TO HAMARE SAATH JUD JAO.")], 0.04)],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KANHA": hexc("#82C4FF"), "ANKIT": hexc("#9AD0FF"), "MAA": hexc("#FF9EB5"), "DIYA": GOLD_A, "FAIL": hexc("#FF8A80"),
    "SAPNA": hexc("#69F0AE"), "SAPNE": hexc("#69F0AE"), "15VA": SAFF, "GEETA": GOLD_A, "BECHNE": hexc("#FF8A80"),
    "AANDHI": hexc("#FF8A80"), "BUJH": hexc("#FF8A80"), "JAL": SAFF, "NAHI": hexc("#FF8A80"), "JEETNA": GOLD_A,
    "JUD": hexc("#69F0AE"),
})

FY = FEET + 10
SKIN_K = hexc("#3E78CC")


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def vgrad(ctx, stops, y1=H):
    g = cairo.LinearGradient(0, 0, 0, y1)
    for at, c in stops:
        g.add_color_stop_rgb(at, *(hexc(c) if isinstance(c, str) else c))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.fill()


def zoomed(ctx, z, cx, cy):
    ctx.translate(cx, cy)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


# =============================================================================
# Props
# =============================================================================
def flame_lamp(ctx, x, y, s, t, lit=1.0, wind=0.0, halo=0.6):
    """Brass diya; lit 0..1 = flame size (0 leaves a thread of smoke), wind bends the flame."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if lit > 0.02:
        glow(ctx, 0, -40, 190 if halo > 0.5 else 80, hexc("#FFB84A"), halo * lit)
    else:
        for k in range(5):
            q = (t * 0.5 + k / 5) % 1
            circle(ctx, 18 * wind * q * 3 + 6 * math.sin(q * 7 + k), -20 - 90 * q, 4 + 7 * q, hexc("#B8B8C8"), 0.35 * (1 - q))
    smooth(ctx, [(-52, -12), (-38, 18), (0, 28), (38, 18), (52, -12), (0, -4)], k=0.16)
    g = cairo.LinearGradient(0, -12, 0, 28)
    g.add_color_stop_rgb(0, *hexc("#F2B84A"))
    g.add_color_stop_rgb(1, *hexc("#8A4A16"))
    ctx.set_source(g)
    ctx.fill()
    ell(ctx, 0, -11, 50, 9)
    rgba(ctx, hexc("#FFE09A"))
    ctx.fill()
    if lit > 0.02:
        lean = 26 * wind + 4 * math.sin(t * 13)
        for w, h, c in ((17, 74, "#FF7A1A"), (11, 52, "#FFC83A"), (5, 28, "#FFFBE0")):
            hh = h * lit * (1 + 0.05 * math.sin(t * 17 + w))
            ctx.move_to(-w, -16)
            ctx.curve_to(-w * 1.5, -16 - hh * 0.5, lean * 0.4, -16 - hh * 0.7, lean, -16 - hh)
            ctx.curve_to(lean * 0.5 + w * 0.6, -16 - hh * 0.6, w * 1.5, -16 - hh * 0.4, w, -16)
            ctx.close_path()
            rgba(ctx, hexc(c), 0.96)
            ctx.fill()
    ctx.restore()


def pedestal(ctx, x, top, w=210):
    """Carved marble stand of the home temple."""
    _grad_poly(ctx, [(x - w * 0.36, top + 20), (x + w * 0.36, top + 20), (x + w * 0.44, FEET + 10), (x - w * 0.44, FEET + 10)],
               hexc("#E8D8C8"), hexc("#7A6258"), x - w / 2, 0, x + w / 2, 0, k=0.01)
    for yy, ww, hh in ((top, w, 26), (top + 34, w * 0.84, 14), (FEET - 26, w * 1.06, 36)):
        rrect(ctx, x - ww / 2, yy, ww, hh, 5)
        g = cairo.LinearGradient(0, yy, 0, yy + hh)
        g.add_color_stop_rgb(0, *hexc("#FFF2E0"))
        g.add_color_stop_rgb(1, *hexc("#A88A78"))
        ctx.set_source(g)
        ctx.fill()
    dv.lotus(ctx, x, top + 190, 0.5, c=hexc("#D8A24A"))


def book_bundle(ctx, x, y, s=1.0, ang=0.0):
    """Books tied with a red thread, hanging from the hand at (x, y)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    line(ctx, [(0, 0), (-28, 34)], hexc("#C8283A"), 5)
    line(ctx, [(0, 0), (28, 34)], hexc("#C8283A"), 5)
    for k, (c, w) in enumerate((("#3E7AB8", 128), ("#D8963A", 116), ("#4E9A6A", 132), ("#8A4A8E", 120))):
        rrect(ctx, -w / 2, 34 + 25 * k, w, 24, 4)
        rgba(ctx, hexc(c))
        ctx.fill()
        rrect(ctx, w / 2 - 12, 37 + 25 * k, 12, 18, 2)
        rgba(ctx, hexc("#FFF6E0"))
        ctx.fill()
    for xx in (-28, 28):
        line(ctx, [(xx, 34), (xx, 134)], hexc("#C8283A"), 5)
    ctx.restore()


def open_book(ctx, x, y, s, u, t):
    """Book on the desk: u 0 closed -> 1 open with lit pages."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if u > 0.1:
        glow(ctx, 0, -20, 200, GOLD_A, 0.5 * u)
    for side in (-1, 1):
        w = lerp(0.2, 1.0, u) if side < 0 else 1.0
        _grad_poly(ctx, [(0, 4), (side * 118 * w, -16), (side * 124 * w, 14), (0, 30)], hexc("#3E7AB8"), hexc("#1E4678"),
                   0, -20, 0, 30, k=0.02)
        _grad_poly(ctx, [(0, -8), (side * 54 * w, -30), (side * 112 * w, -24), (side * 114 * w, 4), (side * 54 * w, 0), (0, 20)],
                   hexc("#FFFBEA"), hexc("#E8D2A0"), 0, -30, 0, 20, k=0.08)
        if u > 0.6:
            for k in range(3):
                line(ctx, [(side * 18, -6 + 7 * k), (side * 56, -21 + 7 * k), (side * 98, -18 + 7 * k)], hexc("#A89068"), 2)
    ctx.restore()


# =============================================================================
# Shri Krishna sheltering the flame
# =============================================================================
def shelter_krishna(ctx, x, y, s, t, a=1.0, warm=1.0, arms=True):
    """7-head Shri Krishna, both hands cupped around a flame that stands at local (0, -530)."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        glow(ctx, 0, -640, 380, GOLD_A, 0.45 * warm)
        _grad_poly(ctx, [(-58, -850), (-82, -730), (-88, -600), (-54, -590), (54, -590), (88, -600), (82, -730), (58, -850)],
                   hexc("#14192E"), hexc("#0A0D1A"), 0, -850, 0, -590, k=0.16)
        _grad_poly(ctx, [(-64, -445), (64, -445), (86, -40), (-86, -40)], hexc("#FFD54F"), hexc("#E09614"), 0, -445, 0, -40, k=0.06)
        for k in range(-2, 3):
            line(ctx, [(k * 18, -440), (k * 28, -50)], hexc("#C07A10"), 3, 0.6)
        _grad_poly(ctx, [(-88, -700), (-36, -724), (36, -724), (88, -700), (60, -445), (-60, -445)],
                   hexc("#4A8AE0"), hexc("#26569E"), -50, -720, 60, -445, k=0.1)
        _grad_poly(ctx, [(-88, -702), (-50, -720), (70, -470), (58, -440), (34, -446)], hexc("#FFC93A"), hexc("#D88A14"),
                   -80, -700, 60, -445, k=0.06)                                                 # pitambar over the shoulder
        rrect(ctx, -66, -458, 132, 22, 6)
        ink(ctx, GOLD_A, 2.5)
        for r, w in ((46, 7), (72, 6)):
            ctx.new_sub_path()
            ctx.arc(0, -722, r, 0.28, math.pi - 0.28)
            rgba(ctx, GOLD_A)
            ctx.set_line_width(w)
            ctx.stroke()
        _sundar_krishna_head(ctx, t, hexc("#14192E"))
        for side in (-1, 1) if arms else ():
            ex, ey, hx, hy = side * 148, -590, side * 64, -548
            _anat_arm(ctx, side * 86, -688, ex, ey, hx, hy, SKIN_K)
            circle(ctx, lerp(ex, hx, 0.74), lerp(ey, hy, 0.74), 14, GOLD_A)
            rrect(ctx, side * 116 - 16, -650, 32, 11, 4)
            rgba(ctx, GOLD_A)
            ctx.fill()
        ctx.restore()

    group(ctx, a, draw)


# =============================================================================
# The room
# =============================================================================
def ghar(ctx, t, dark=0.0, wind=0.0, bolt=0.0, win=True):
    """Small-town room: arched niche wall, barred window with curtains that blow in. dark 0 evening -> 1 storm night."""
    def mix(c1, c2):
        a1, a2 = hexc(c1), hexc(c2)
        return tuple(lerp(a1[i], a2[i], dark) for i in range(3))

    vgrad(ctx, ((0, mix("#3E6A72", "#101C2E")), (0.55, mix("#6E9A90", "#1C3042")), (1, mix("#2A3A38", "#0A1018"))))
    for k in range(7):                                                                        # stencil border on the wall
        dv.lotus(ctx, 60 + 160 * k, 262, 0.22, c=mix("#E8C878", "#3A4A5A"))
    line(ctx, [(-100, 290), (W + 100, 290)], mix("#E8C878", "#3A4A5A"), 5)
    if win:
        x0, y0, w, h = 60, 360, 250, 330
        rrect(ctx, x0, y0, w, h, 8)
        g = cairo.LinearGradient(0, y0, 0, y0 + h)
        g.add_color_stop_rgb(0, *mix("#5A4A8A", "#0A0E20"))
        g.add_color_stop_rgb(1, *mix("#F2A06A", "#24304E"))
        ctx.set_source(g)
        ctx.fill()
        ctx.save()
        rrect(ctx, x0, y0, w, h, 8)
        ctx.clip()
        if bolt > 0:
            rgba(ctx, hexc("#C8DCFF"), 0.7 * bolt)
            ctx.paint()
            line(ctx, [(190, 350), (160, 440), (205, 470), (150, 600)], (1, 1, 1), 7, bolt)
        if dark > 0.4:
            for k in range(26):
                q = (t * 1.6 + rnd(k, 1)) % 1
                rx = x0 + (rnd(k, 2) * 1.3 - 0.2) * w + 60 * q
                line(ctx, [(rx, y0 + q * h), (rx + 10, y0 + q * h + 34)], hexc("#A8C0E0"), 3, 0.6 * dark)
        ctx.restore()
        rrect(ctx, x0, y0, w, h, 8)
        rgba(ctx, hexc("#6A4024"))
        ctx.set_line_width(16)
        ctx.stroke()
        for k in (1, 2, 3):
            line(ctx, [(x0 + w * k / 4, y0), (x0 + w * k / 4, y0 + h)], hexc("#4A2C18"), 6)
        for side in (-1, 1):                                                                  # curtains fly inwards
            cx = x0 + (0 if side < 0 else w)
            blow = wind * (150 + 34 * math.sin(t * 7 + side))
            _grad_poly(ctx, [(cx - 30, y0 - 26), (cx + 34, y0 - 26), (cx + 30 + blow * 0.5, y0 + h * 0.5),
                             (cx + 46 + blow, y0 + h + 26 - 0.5 * blow), (cx - 26 + blow * 0.9, y0 + h + 34 - 0.35 * blow),
                             (cx - 36 + blow * 0.3, y0 + h * 0.5)],
                       mix("#D8763A", "#6A3A34"), mix("#8A3E1E", "#2E1C22"), 0, y0, 0, y0 + h, k=0.14)
        line(ctx, [(x0 - 50, y0 - 28), (x0 + w + 50, y0 - 28)], hexc("#C89A4A"), 10)
    ctx.rectangle(-200, FEET - 34, W + 400, H)
    rgba(ctx, mix("#8A5A3E", "#241C22"))
    ctx.fill()
    for k in range(9):
        line(ctx, [(540 + (k - 4) * 120, FEET - 34), (540 + (k - 4) * 290, H)], mix("#5A3420", "#12101A"), 3, 0.5)
    if wind > 0.05:                                                                           # streaks of wind, flying pages
        for k in range(12):
            q = (t * (0.9 + 0.4 * rnd(k, 3)) + rnd(k, 4)) % 1
            y = 380 + 720 * rnd(k, 5)
            x = lerp(-200, W + 100, q)
            line(ctx, [(x, y), (x + 90, y - 10), (x + 180, y + 4)], hexc("#D8E8F8"), 3, 0.28 * wind)
        for k in range(6):
            q = (t * 0.55 + rnd(k, 6)) % 1
            ctx.save()
            ctx.translate(lerp(160, W + 80, q), 460 + 520 * rnd(k, 7) - 110 * math.sin(math.pi * q))
            ctx.rotate(t * 3 + k)
            rrect(ctx, -22, -28, 44, 56, 2)
            rgba(ctx, hexc("#FFF6E0"), 0.75 * wind)
            ctx.fill()
            ctx.restore()


def flash(ctx, t, at, c, a, dur):
    if at <= t < at + dur:
        ctx.rectangle(0, 0, W, H)
        rgba(ctx, c, a * (1 - (t - at) / dur))
        ctx.fill()


# =============================================================================
# Scenes
# =============================================================================
MX, MS = 800, 0.72                          # Maa and her pedestal
LY = FY - 530 * MS                          # height of the sheltered flame
ghar_log.ARMS["shelter"] = ((-146, -588, -62, -546), (146, -588, 62, -546))


def maa_diya(ctx, x, t, mood="sad", lit=1.0, wind=0.0, a=1.0, hot=0.0):
    """Maa behind the pedestal with both hands around the flame; hot = her palms glow from the heat."""
    ghar_log.person(ctx, x, FY, MS, t, who="maa", pose="shelter", mood=mood, a=a)
    pedestal(ctx, x, LY + 24, 196)
    flame_lamp(ctx, x, LY + 2, 0.92, t, lit=lit, wind=wind, halo=0.45)
    if hot > 0:
        for side in (-1, 1):
            glow(ctx, x + side * 58 * MS, FY - 552 * MS, 54, hexc("#FF3A1A"), 0.85 * hot)
        for k in range(8):
            q = (t * 0.9 + k / 8) % 1
            circle(ctx, x + (k - 3.5) * 13 + 8 * math.sin(k + t * 5), LY - 20 - 130 * q, 3.5, hexc("#FFB03A"), hot * (1 - q))


def tear(ctx, x, t, t0):
    """A tear runs down Maa's cheek."""
    for side, dt in ((-1, 0.0), (1, 0.45)):
        q = clamp((t - t0 - dt) / 0.9)
        if 0 < q < 1:
            circle(ctx, x + side * 20 * MS, FY - (796 - 46 * q) * MS, 5, hexc("#DDF0FF"), 0.95)


def hook_frame(ctx, t, wind=1.0, bolt=0.0):
    ghar(ctx, t, dark=1.0, wind=wind, bolt=bolt)
    glow(ctx, MX, LY, 480, hexc("#FFA83A"), 0.5)
    golden_krishna(ctx, 535, 0.74, t, a=0.88)
    maa_diya(ctx, MX, t)
    _contact_shadow(ctx, 230, FEET)
    ankit(ctx, 230, FY, 0.78, t, pose="stand", mood="sad")
    book_bundle(ctx, 230 + 98 * 0.78, FY - 452 * 0.78, 0.9, ang=0.06 * math.sin(t * 3))


class Diya(Cued):
    def beats(self, d):
        return {"b": self.cue("SAPNA", d * 0.5)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()
        zoomed(ctx, 1 + 0.015 * ease_in_out(clamp(t / d)), 540, 420)
        hook_frame(ctx, t, bolt=clamp(1 - abs(t - 0.5) / 0.18))
        sparkle_burst(ctx, MX, LY - 40, clamp((t - b["b"]) / 0.8), n=16, r=220)
        ctx.restore()
        _film_grain(ctx, t)
        hook_text(ctx, t, "BAAR BAAR", "FAIL HO RAHE HO?", y=194 + 36 * clamp(t / d))   # cancels the engine zoom drift into the diya row


class Bechne(Cued):
    def beats(self, d):
        return {"f": 0.0, "c": d * 0.5}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "soft_thud"), (b["c"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ghar(ctx, t, dark=0.15)
        # open doorway on the right, dusk street outside
        _grad_poly(ctx, [(880, 420), (1120, 420), (1120, FEET - 30), (880, FEET - 30)], hexc("#6A4A8A"), hexc("#F2A06A"),
                   0, 420, 0, FEET, k=0.005)
        for px in (866, 1066):
            rrect(ctx, px, 400, 26, FEET - 430, 4)
            rgba(ctx, hexc("#6A4024"))
            ctx.fill()
        rrect(ctx, 850, 384, 260, 30, 4)
        rgba(ctx, hexc("#7E4E2C"))
        ctx.fill()
        for k in range(9):                                                                    # marigold toran
            circle(ctx, 884 + 24 * k, 424 + 12 * math.sin(k * math.pi / 8 * 2), 12, SAFF if k % 2 else GOLD_A)
        golden_krishna(ctx, 300, 0.76, t, a=0.62 + 0.25 * clamp((t - b["c"]) / 0.5))
        u = clamp((t - 0.1) / max(0.6, d - 0.1))
        x = lerp(560, 800, u)
        _contact_shadow(ctx, x, FEET)
        ankit_body(ctx, x, 0.80, t, walk=1.0 if u > 0 else 0.0, mood="sad")
        book_bundle(ctx, x + 98 * 0.80, FY - 455 * 0.80, 0.95, ang=0.12 * math.sin(t * 7) * (u > 0))
        _film_grain(ctx, t)


class Aandhi(Cued):
    def beats(self, d):
        return {"a": self.cue("AANDHI", 0.2), "b": self.cue("SAARE", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(b["a"], "whoosh"), (b["a"] + 0.35, "boom"), (b["b"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        w = ease_in_out(clamp((t - b["a"] + 0.1) / 0.4))
        step = max(0.12, (d - b["b"] - 0.5) / 6)
        dark = 0.15 + 0.45 * w + 0.40 * clamp((t - b["b"]) / (step * 6))
        bolt = max(clamp(1 - abs(t - b["a"] - 0.4) / 0.2), clamp(1 - abs(t - b["b"] - step * 5) / 0.16))
        ctx.save()
        ctx.translate(7 * w * math.sin(t * 31) * clamp(1 - (t - b["a"]) / 1.2), 0)
        ghar(ctx, t, dark=dark, wind=w, bolt=bolt)
        home_altar(ctx, 890, 640, t)                                                           # this one keeps burning
        glow(ctx, 890, 640, 220, GOLD_A, 0.35)
        rrect(ctx, 350, 900, 400, 24, 4)                                                      # shelf with the row of lamps
        rgba(ctx, hexc("#6A4024"))
        ctx.fill()
        for k in range(6):
            lit = 1 - clamp((t - b["b"] - step * k) / 0.22)
            flame_lamp(ctx, 385 + 66 * k, 882, 0.56, t + k, lit=lit, wind=1.2 * w)
        _contact_shadow(ctx, 230, FEET)
        ankit(ctx, 230, FY, 0.80, t, pose="stressed" if w > 0.5 else "stand", mood="sad")
        if w > 0.5:                                                                           # the bundle has dropped
            q = clamp((t - b["a"] - 0.1) / 0.35)
            book_bundle(ctx, 330, lerp(FY - 364, FEET - 124, q * q), 0.95, ang=0.10 * q)
        else:
            book_bundle(ctx, 230 + 78, FY - 364, 0.95)
        ctx.restore()
        _film_grain(ctx, t)


class Maa(Cued):
    def beats(self, d):
        return {"n": self.cue("NAAM", d * 0.35)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["n"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        near = ease_in_out(clamp((t - 0.15) / 0.5))
        k = ease_in_out(clamp((t - b["n"] + 0.2) / 1.0))                                       # pull back to her face
        z = lerp(3.6, 1.55, k)
        ctx.save()
        ctx.translate(540, lerp(860, 900, k))
        ctx.scale(z, z)
        ctx.translate(-540, -LY)
        vgrad(ctx, ((0, "#05070E"), (0.5, "#0C1626"), (1, "#04060A")))
        for i in range(12):                                                                   # wind roars around her
            q = (t * 1.1 + rnd(i, 1)) % 1
            x, y = lerp(160, 900, q), LY - 260 + 460 * rnd(i, 2)
            line(ctx, [(x, y), (x + 50, y - 5), (x + 100, y + 3)], hexc("#A8C8E8"), 2, 0.28)
        golden_krishna(ctx, 742, 0.50, t, a=0.28 * k)
        glow(ctx, 540, LY - 20, 270, hexc("#FFA83A"), 0.35 + 0.3 * near)
        maa_diya(ctx, 540, t, lit=lerp(0.45 + 0.12 * math.sin(t * 21), 1.0, near), wind=1.5 * (1 - near), a=near)
        ctx.restore()
        if k < 1:                                                                             # her face stays hidden at first
            g = cairo.LinearGradient(0, 0, 0, 640)
            for at, al in ((0, 1), (0.55, 1), (1, 0)):
                g.add_color_stop_rgba(at, 0.02, 0.03, 0.06, al * (1 - k))
            ctx.set_source(g)
            ctx.rectangle(0, 0, W, 640)
            ctx.fill()
        _film_grain(ctx, t)


class Geeta(Cued):
    def beats(self, d):
        return {"g": self.cue("GEETA", 0.1), "e": self.cue("AAPKE", d * 0.5) - 0.5}

    def events(self, d):
        b = self.beats(d)
        return [(b["g"], "ghanti"), (b["e"] + 0.5, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_in_out(clamp((t - b["e"]) / 0.9))
        vgrad(ctx, ((0, "#0E1440"), (0.4, "#33307A"), (0.62, "#8A5A8E"), (0.75, "#3A2A4E"), (1, "#100C1C")))
        for k in range(60):
            circle(ctx, rnd(k, 1) * W, rnd(k, 2) * 1000, 1.5 + 2 * rnd(k, 3), hexc("#FFF4D0"), 0.3 + 0.3 * math.sin(t * 2 + k))
        sx, sy = 540, 330                                                                     # the one star
        glow(ctx, sx, sy, 130 + 150 * u, GOLD_A, 0.5 + 0.4 * u)
        ctx.save()
        ctx.translate(sx, sy)
        ctx.rotate(0.2 * math.sin(t))
        r = 22 + 26 * u
        for k in range(8):
            a1, rr = k * math.pi / 4, r * (2.0 if k % 2 == 0 else 1.2)
            ctx.move_to(math.cos(a1 - 0.4) * r * 0.5, math.sin(a1 - 0.4) * r * 0.5)
            ctx.line_to(math.cos(a1) * rr, math.sin(a1) * rr)
            ctx.line_to(math.cos(a1 + 0.4) * r * 0.5, math.sin(a1 + 0.4) * r * 0.5)
            ctx.close_path()
            rgba(ctx, hexc("#FFF0B0"))
            ctx.fill()
        ctx.restore()
        _grad_poly(ctx, [(-200, 1150), (200, 1110), (560, 1128), (900, 1100), (1300, 1140), (1300, H), (-200, H)],
                   hexc("#3A3258"), hexc("#0E0A18"), 0, 1100, 0, 1400, k=0.1)
        ax, ay = 270, FY - 620 * 0.78                                                         # his heart
        for k in range(11):                                                                   # wandering rays close into one
            base = math.atan2(sy - ay, sx - ax)
            an = base + lerp((k - 5) * 0.26 + 0.10 * math.sin(t * 2 + k), 0.0, u)
            L = lerp(360 + 150 * rnd(k, 5), math.hypot(sx - ax, sy - ay), u)
            line(ctx, [(ax, ay), (ax + L * math.cos(an), ay + L * math.sin(an))], GOLD_A, lerp(5, 9, u), lerp(0.4, 0.5, u))
            circle(ctx, ax + L * math.cos(an), ay + L * math.sin(an), 9, hexc("#FFF0B0"), 1 - u)
        glow(ctx, 800, 640, 400, GOLD_A, 0.5)
        _contact_shadow(ctx, 800, FEET, a=0.35)
        adult_krishna(ctx, 800, FY, 0.80, t, pose="bless", flip=True)
        _contact_shadow(ctx, 270, FEET)
        ankit(ctx, 270, FY, 0.78, t, pose="namaste" if u > 0.5 else "stand", mood="calm" if u > 0.3 else "sad")
        glow(ctx, ax, ay, 110, GOLD_A, 0.8 * u)
        sparkle_burst(ctx, sx, sy, clamp((t - b["e"] - 0.7) / 0.8), n=18, r=230)
        _film_grain(ctx, t)


def lamp_row(ctx, t, lit):
    """The same shelf of six lamps; lit(k) = flame of lamp k."""
    rrect(ctx, 330, 462, 270, 18, 4)
    rgba(ctx, hexc("#6A4024"))
    ctx.fill()
    for k in range(6):
        flame_lamp(ctx, 352 + 45 * k, 448, 0.40, t + k, lit=lit(k))


class Jale(Cued):
    def beats(self, d):
        return {"j": self.cue("JAL", 0.1), "n": self.cue("NAHI", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(b["j"] + 0.1, "soft_thud"), (b["n"] + 0.4, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()
        zoomed(ctx, 1.04 + 0.12 * ease_in_out(clamp(t / d)), 640, LY - 60)
        ghar(ctx, t, dark=1.0, wind=0.7)
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, (0.01, 0.02, 0.05), 0.4)
        ctx.fill()
        lamp_row(ctx, t, lambda k: 0.0)
        glow(ctx, 720, LY - 40, 430, hexc("#FF9A3A"), 0.5)
        hot = ease_in_out(clamp((t - b["j"]) / 0.4)) * (0.8 + 0.2 * math.sin(t * 9))
        maa_diya(ctx, 720 + 2.5 * math.sin(t * 38) * hot, t, hot=hot)                          # her hands tremble, but stay
        tear(ctx, 720, t, b["j"] + 0.3)
        _contact_shadow(ctx, 300, FEET)
        ankit(ctx, 300, FY, 0.78, t, pose="stand" if t < b["n"] else "stressed", mood="sad")
        q = clamp((t - b["n"] - 0.02) / 0.38)                                                 # his grip opens
        book_bundle(ctx, 376 + 24 * q, lerp(FY - 353, FEET - 118, q * q), 0.9, ang=0.14 * q)
        ctx.restore()
        _film_grain(ctx, t)


def gold_room(ctx, t, gold, cx):
    ghar(ctx, t, dark=1.0 - 0.55 * gold, wind=0.6 * (1 - gold))
    ctx.rectangle(-200, -200, W + 400, H + 400)
    rgba(ctx, hexc("#C85A1A"), 0.55 * gold)
    ctx.fill()
    glow(ctx, cx, 600, 760, GOLD_A, 0.5 * gold)
    for k in range(22):                                                                       # rays of darshan
        an = k * math.tau / 22 + t * 0.15
        ctx.move_to(cx + 170 * math.cos(an - 0.05), 560 + 170 * math.sin(an - 0.05))
        ctx.line_to(cx + 660 * math.cos(an), 560 + 660 * math.sin(an))
        ctx.line_to(cx + 170 * math.cos(an + 0.05), 560 + 170 * math.sin(an + 0.05))
        ctx.close_path()
        rgba(ctx, GOLD_A, 0.32 * gold)
        ctx.fill()


class Kanha(Cued):
    def beats(self, d):
        return {"k": self.cue("KANHA", 0.1) + 0.15, "s": self.cue("SAPNE", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(b["k"], "ghanti"), (b["s"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_in_out(clamp((t - b["k"]) / 0.55))
        x, ky = 620, LY + 392 - 150                                                            # he stands right behind her
        ctx.save()
        zoomed(ctx, 1.0 + 0.07 * ease_in_out(clamp(t / d)), x, 400)
        gold_room(ctx, t, u, x)
        lamp_row(ctx, t, lambda k: clamp((t - b["s"] + 0.2 - 0.10 * k) / 0.2))
        shelter_krishna(ctx, x, ky, 0.74, t, a=u, arms=False)
        maa_diya(ctx, x, t, mood="sad" if u < 0.6 else "calm", hot=1 - u)
        if u > 0:                                                                             # his hands close over her hands
            def hands():
                for side in (-1, 1):
                    off = lerp(90, 0, u)
                    sx, sy = x + side * 70, ky - 684 * 0.74
                    ex, ey = x + side * (176 + off * 0.5), LY - 96
                    hx, hy = x + side * (66 + off), LY - 10
                    glow(ctx, hx, hy, 90, GOLD_A, 0.6)
                    _anat_arm(ctx, sx, sy, ex, ey, hx, hy, SKIN_K, w_top=18, w_mid=14, w_wrist=10)
                    circle(ctx, lerp(ex, hx, 0.72), lerp(ey, hy, 0.72), 12, GOLD_A)
            group(ctx, u, hands)
        _contact_shadow(ctx, 190, FEET)
        ankit(ctx, 190, FY, 0.76, t, pose="namaste" if u > 0.5 else "stressed", mood="sad" if u < 0.8 else "calm")
        sparkle_burst(ctx, x, LY - 40, clamp((t - b["k"] - 0.35) / 0.9), n=24, r=400)
        dv.petals(ctx, t, n=26, seed=15, a=0.9 * u)
        ctx.restore()
        flash(ctx, t, b["k"], (1, 0.93, 0.7), 0.6, 0.4)
        _film_grain(ctx, t)


class Jud(Cued):
    def beats(self, d):
        return {"j": self.cue("JEETNA", d * 0.3)}

    def events(self, d):
        return [(self.beats(d)["j"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()
        zoomed(ctx, 1.0 + 0.06 * ease_in_out(clamp(t / d)), 540, 700)
        gold_room(ctx, t, 1.0, 540)
        lamp_row(ctx, t, lambda k: 1.0)
        golden_krishna(ctx, 850, 0.80, t, a=0.95, flip=True)
        _contact_shadow(ctx, 320, FEET)
        _contact_shadow(ctx, 560, FEET)
        ankit(ctx, 320, FY, 0.76, t, pose="namaste", mood="calm")
        open_book(ctx, 320, FY - 590 * 0.76, 0.72, ease_in_out(clamp((t - b["j"] + 0.2) / 0.4)), t)
        ghar_log.person(ctx, 560, FY, MS, t, who="maa", pose="bless", mood="calm", flip=True)
        sparkle_burst(ctx, 330, 560, clamp((t - b["j"]) / 0.9), n=18, r=260)
        dv.petals(ctx, t, n=30, seed=16, a=0.9)
        ctx.restore()
        _film_grain(ctx, t)
        if t > d - 0.4:
            ctx.push_group()
            SCENE_CLASSES["diya"]().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.4)) / 0.4))


SCENES = [Diya, Geeta, Bechne, Aandhi, Maa, Jale, Kanha, Jud]
SCENE_CLASSES = {"diya": Diya, "geeta": Geeta, "bechne": Bechne, "aandhi": Aandhi, "maa": Maa, "jale": Jale,
                 "kanha": Kanha, "jud": Jud}

UPLOAD = {
    "titles": [
        "Krishna Ne Ankit Ka Bujhta Diya Kyun Bachaya? | Geeta Niyam 15 #shorts",
        "Baar Baar Fail? Maa Ka Diya Aur Krishna Ka Jawab | Geeta Niyam 15 #shorts",
        "Baar Baar Fail Ho Rahe Ho? Krishna Ka Jawab | Geeta Niyam 15 #shorts",
    ],
    "title": "Baar Baar Fail? Maa Ka Diya Aur Krishna Ka Jawab | Geeta Niyam 15 #shorts",
    "thumb_text": "BAAR BAAR FAIL",
    "queries": ["geeta niyam 15", "krishna ka jawab fail", "sapna geeta krishna"],
    "description": (
        "Kya aap bhi baar baar fail hokar apna sapna chhodne wale ho? Ankit apni kitabein bechne nikla tha. Aandhi mein "
        "ghar ke saare diye bujh gaye, par Maa uske naam ka ek diya apne haathon se bacha rahi thi. Haath jal rahe the, "
        "phir bhi usne diya nahi bujhne diya. Bhagavad Gita (2.41) kehti hai ki pakke iraade wala mann ek hi lakshya par "
        "tikta hai.\n\n"
        "Aaj ka niyam: apna ek sapna chunein aur aaj uske liye ek chhota kadam zaroor uthayein.\n\n"
        "28 Din, 28 Geeta Niyam - Day 15. Kalpanik prerak katha: Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!"
    ),
    "tags": [
        "geeta niyam", "28 din 28 geeta niyam", "krishna ka jawab", "fail hone par kya kare", "maa ka pyar", "geeta gyan",
        "bhagavad gita 2.41", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#Krishna"],
    "pinned_comment": (
        "Day 15 haajiri 🙏 Baar baar fail hone par aapko kisne sambhala: MAA ne ya PAPA ne? Unke liye ek line likho, "
        "'Radhe Radhe' ke saath!"
    ),
}


def thumbnail(ctx):
    hook_frame(ctx, 0.5)
    hook_text(ctx, 0.0, "BAAR BAAR", "FAIL HO RAHE HO?", y=150)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 15", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
