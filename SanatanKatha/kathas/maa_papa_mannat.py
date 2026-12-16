"""Maa Papa Ko Har Mandir - the channel's own true story (~24s, 6 scenes, loop).

  1. mannat  - Temple: a son folds his hands before Shri Krishna, Maa and Papa beside him
  2. jeb     - Night room: he turns out his empty pockets; light flows from the home altar into the laptop
  3. roz     - He works day after night; finished videos on the wall go grey, then a new one lights up
  4. channel - The big screen is full of this channel's own katha scenes; the son turns to the viewer
  5. baaki   - Home altar: Maa's hand on his head, Shri Krishna's golden form blesses all three
  6. mandir  - Dawn mountains: temples light up one by one, the family walks on; loop

A true story told by the channel owner, with drawn stand-in characters (no likeness, no names).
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
from core.devta import ell, group, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET, bell, home_altar, window
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_11_faisla import golden_krishna
from longform.mahabharat_3_shrap import _adult_head, _anat_arm, _anat_leg, _grad_poly, adult_krishna

TOPIC = "CHANNEL KI SACHI KAHANI MAA PAPA KO HAR MANDIR LE JAANE KI MANNAT"
OUTPUTS = {"edge": "maa_papa_mannat_short.mp4", "files": "maa_papa_mannat_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 94
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "First-person true story of the Divya Rahasya channel owner, confirmed by the owner on 15 Dec 2026.",
    "The vow is stated as still unfulfilled; no result, miracle or donation request is claimed.",
]

SPEC = [
    {
        "key": "mannat", "text": "",
        "visual": "Temple: the son folds his hands before Shri Krishna, Maa and Papa beside him",
        "vo": [("build", [("एक बेटे ने भगवान से मन्नत मांगी,", "EK BETE NE BHAGWAN SE MANNAT MAANGI,"),
                          ("कि माँ पापा को हर मंदिर ले जाऊंगा।", "KI MAA PAPA KO HAR MANDIR LE JAUNGA.")], 0.04)],
    },
    {
        "key": "jeb", "text": "",
        "visual": "Night room: empty pockets, then light flows from the home altar into his laptop",
        "vo": [("low", [("जेब खाली थी,", "JEB KHAALI THI,"),
                        ("तो उसने भगवान की कहानियां बनाना शुरू कर दिया।",
                         "TO USNE BHAGWAN KI KAHANIYAN BANANA SHURU KAR DIYA.")], 0.04)],
    },
    {
        "key": "roz", "text": "",
        "visual": "Days and nights pass; his videos go grey on the wall, then a new one lights up",
        "vo": [("tell", [("कई वीडियो नहीं चले,", "KAI VIDEO NAHI CHALE,"),
                         ("तो भी वो रोज नई कहानी बनाता रहा।", "TO BHI VO ROZ NAYI KAHANI BANATA RAHA.")], 0.04)],
    },
    {
        "key": "channel", "text": "",
        "visual": "A big screen full of this channel's katha scenes; the son turns to the viewer",
        "vo": [("build", [("ये किसी और की नहीं,", "YE KISI AUR KI NAHI,"),
                          ("इसी चैनल की कहानी है।", "ISI CHANNEL KI KAHANI HAI.")], 0.04)],
    },
    {
        "key": "baaki", "text": "",
        "visual": "Home altar: Maa's hand on his head, Shri Krishna's golden form blesses the family",
        "vo": [("low", [("मन्नत अभी बाकी है,", "MANNAT ABHI BAAKI HAI,"),
                        ("पर भरोसा पूरा है।", "PAR BHAROSA POORA HAI.")], 0.04)],
    },
    {
        "key": "mandir", "text": "",
        "visual": "Dawn mountains: temples light up one by one as the family walks on",
        "vo": [("tell", [("आप बताइए,", "AAP BATAIYE,"),
                         ("सबसे पहले माँ पापा को किस मंदिर ले जाऊं।", "SABSE PEHLE MAA PAPA KO KIS MANDIR LE JAUN.")], 0.04)],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "BETE": hexc("#9AD0FF"), "BHAGWAN": GOLD_A, "MANNAT": SAFF, "MAA": hexc("#FF9EB5"), "PAPA": hexc("#9AD0FF"),
    "MANDIR": GOLD_A, "KHAALI": hexc("#FF8A80"), "KAHANIYAN": GOLD_A, "NAHI": hexc("#FF8A80"), "ROZ": hexc("#69F0AE"),
    "CHANNEL": SAFF, "BAAKI": hexc("#FF8A80"), "BHAROSA": hexc("#69F0AE"), "KIS": SAFF,
})

FY = FEET + 10
SKIN = {"beta": hexc("#CF9A6E"), "maa": hexc("#D8A378"), "papa": hexc("#C08A60")}


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def vgrad(ctx, stops, y1=H):
    g = cairo.LinearGradient(0, 0, 0, y1)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()


# =============================================================================
# The family (7-head adult rigs)
# =============================================================================
ARMS = {                                                        # (left elbow+hand, right elbow+hand)
    "stand": ((-114, -565, -98, -455), (114, -565, 98, -455)),
    "namaste": ((-108, -580, -14, -645), (108, -580, 14, -645)),
    "pockets": ((-138, -570, -112, -440), (138, -570, 112, -440)),
    "type": ((-122, -570, -52, -520), (122, -570, 52, -520)),
    "heart": ((-114, -565, -98, -455), (120, -580, 22, -625)),
    "bless": ((-114, -565, -98, -455), (160, -742, 236, -858)),
}


def person(ctx, x, y, s, t, who="beta", pose="stand", mood="calm", flip=False, a=1.0, walk=0.0, legs=True):
    """beta (maroon kurta, jeans) | maa (saree, bun, bindi) | papa (cream kurta, grey hair, moustache, glasses)."""
    sk = SKIN[who]

    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        b = 3 * math.sin(t * 2.1 + len(who))
        ph = t * 7.0 + (1.3 if who == "maa" else 0)
        if legs and who != "maa":
            pant = hexc("#34405E") if who == "beta" else hexc("#E6DEC8")
            for sx in (-32, 32):
                sw = walk * 24 * math.sin(ph + (0 if sx < 0 else math.pi))
                lift = max(0.0, walk * 14 * math.sin(ph + (0 if sx < 0 else math.pi)))
                kx, ax, ay = sx * 1.1 + sw * 0.5, sx * 1.12 + sw, -14 - lift
                _anat_leg(ctx, sx, -430, kx, -230, ax, ay, sk, pant)
                dark = tuple(c * 0.72 for c in pant)            # one clean trouser leg over the jointed rig
                _grad_poly(ctx, [(sx - 30, -440), (sx + 30, -440), (kx + 25, -230), (ax + 20, ay - 8), (ax - 20, ay - 8),
                                 (kx - 25, -230)], pant, dark, 0, -440, 0, -14, k=0.06)
        if who == "maa":
            sway = walk * 10 * math.sin(ph)
            for sx in (-26, 26):
                ell(ctx, sx + sway * (1 if sx > 0 else -1), -6, 24, 10)
                rgba(ctx, hexc("#7A2A2A"))
                ctx.fill()
            _grad_poly(ctx, [(-58, -470), (58, -470), (88, -200), (98 + sway, -14), (-98 + sway, -14), (-88, -200)],
                       hexc("#2E9A8A"), hexc("#12564E"), 0, -470, 0, -10, k=0.08)
            for k in range(5):
                line(ctx, [(-14 + 9 * k, -450), (-34 + 20 * k + sway, -34)], hexc("#0F4A44"), 2.5, 0.6)
            line(ctx, [(-96 + sway, -24), (96 + sway, -24)], GOLD_A, 11)
            _grad_poly(ctx, [(-76, -694 + b), (-32, -720 + b), (32, -720 + b), (76, -694 + b), (56, -450), (-56, -450)],
                       hexc("#C8503A"), hexc("#7E2A1E"), 0, -720, 0, -450, k=0.1)
            _grad_poly(ctx, [(-84, -700 + b), (-30, -722 + b), (64, -520), (60, -446), (-58, -446)],
                       hexc("#35AC9A"), hexc("#176A60"), -40, -720, 60, -446, k=0.08)
            line(ctx, [(-30, -720 + b), (64, -520)], GOLD_A, 7)
        else:
            c1, c2 = (hexc("#A8384A"), hexc("#5E1826")) if who == "beta" else (hexc("#F4E8CC"), hexc("#BCA880"))
            hem = -330 if who == "beta" else -270
            _grad_poly(ctx, [(-86, -700 + b), (-36, -724 + b), (36, -724 + b), (86, -700 + b), (64, -450), (78, hem),
                             (-78, hem), (-64, -450)], c1, c2, -50, -720, 60, hem, k=0.08)
            line(ctx, [(0, -716 + b), (0, -560)], c2, 4)
            for k in range(3):
                circle(ctx, 0, -690 + 42 * k, 4, GOLD_A)
            if who == "beta":
                for side in (-1, 1):
                    line(ctx, [(side * 22, -724 + b), (0, -700 + b)], GOLD_A, 4)
        sleeve = {"beta": hexc("#A8384A"), "maa": hexc("#C8503A"), "papa": hexc("#F4E8CC")}[who]
        shx = 76 if who == "maa" else 86
        left, right = ARMS[pose]
        if walk:
            q = 16 * math.sin(ph) * walk
            left = (left[0], left[1], left[2] + q, left[3])
            right = (right[0], right[1], right[2] + q, right[3])
        if pose == "type":
            left = left[:3] + (left[3] + 6 * math.sin(t * 17),)
            right = right[:3] + (right[3] + 6 * math.sin(t * 17 + 2),)
        if pose == "pockets":                                   # white pocket linings pulled out
            for side in (-1, 1):
                _grad_poly(ctx, [(side * 66, -452), (side * 108, -436), (side * 124, -372), (side * 92, -352),
                                 (side * 66, -392)], hexc("#FFFFFF"), hexc("#C8C8D0"), 0, -450, 0, -350, k=0.12)
        _anat_arm(ctx, -shx, -688, *left, sk, sleeve_col=sleeve)
        _anat_arm(ctx, shx, -688, *right, sk, sleeve_col=sleeve)
        if who == "maa":
            for (ex, ey, hx, hy) in (left, right):              # bangles
                for q in (0.74, 0.82):
                    circle(ctx, lerp(ex, hx, q), lerp(ey, hy, q), 12, hexc("#E23A4A") if q < 0.8 else GOLD_A)
            circle(ctx, 0, -884, 25, hexc("#1E1614"))           # bun
        hair = {"beta": hexc("#17100E"), "maa": hexc("#1E1614"), "papa": hexc("#8E8A88")}[who]
        _adult_head(ctx, t, sk, hair, mood=mood)
        if mood == "calm":                                      # soft smile
            ctx.move_to(-18, -770)
            ctx.curve_to(-9, -757, 9, -757, 18, -770)
            ctx.curve_to(9, -763, -9, -763, -18, -770)
            ctx.close_path()
            rgba(ctx, hexc("#7A2A2A"))
            ctx.fill()
        if who == "maa":
            for side in (-1, 1):                                # hair framing the face
                _grad_poly(ctx, [(0, -880), (side * 34, -872), (side * 54, -836), (side * 52, -796), (side * 43, -816),
                                 (side * 32, -842)], hair, hair, 0, -880, 0, -790, k=0.12)
            line(ctx, [(0, -880), (0, -856)], hexc("#D8102A"), 5)
            circle(ctx, 0, -832, 5, hexc("#C8102A"))
        elif who == "papa":
            smooth(ctx, [(-22, -766), (0, -777), (22, -766), (0, -769)], k=0.2)
            rgba(ctx, hexc("#77726F"))
            ctx.fill()
            for side in (-1, 1):
                rrect(ctx, side * 19 - 15, -820, 30, 23, 8)
                rgba(ctx, hexc("#1A1A22"))
                ctx.set_line_width(3)
                ctx.stroke()
            line(ctx, [(-4, -812), (4, -812)], hexc("#1A1A22"), 3)
        ctx.restore()

    group(ctx, a, draw)


def cast(ctx, x, s, t, who, **kw):
    _contact_shadow(ctx, x, FEET, a=0.45)
    person(ctx, x, FY, s, t, who=who, **kw)


# =============================================================================
# Props and places
# =============================================================================
def mandir_bg(ctx, t):
    """Inside a stone temple: carved arch, pillars, hanging bells, rows of diyas, warm sanctum light."""
    vgrad(ctx, ((0, "#2A1020"), (0.4, "#7A3420"), (0.62, "#B8642A"), (1, "#2A140C")))
    for k in range(9):                                          # stone courses
        line(ctx, [(-80, 260 + 100 * k), (W + 80, 260 + 100 * k)], hexc("#3A1A10"), 3, 0.35)
    smooth(ctx, [(610, 1160), (610, 620), (660, 480), (830, 390), (1000, 480), (1050, 620), (1050, 1160)], k=0.1)
    rgba(ctx, hexc("#FFC76A"), 0.55)
    ctx.fill_preserve()
    rgba(ctx, hexc("#E8A848"))
    ctx.set_line_width(16)
    ctx.stroke()
    glow(ctx, 830, 760, 460, GOLD_A, 0.55)
    for px in (20, 585):
        _grad_poly(ctx, [(px - 34, 400), (px + 34, 400), (px + 34, 1165), (px - 34, 1165)], hexc("#B8743E"),
                   hexc("#5A2E18"), px - 34, 0, px + 34, 0, k=0.01)
        for yy in (400, 470, 1080, 1140):
            rrect(ctx, px - 46, yy, 92, 26, 6)
            rgba(ctx, hexc("#D8964E"))
            ctx.fill()
    ctx.rectangle(-80, FEET - 22, W + 160, H)
    rgba(ctx, hexc("#4A2818"))
    ctx.fill()
    for k in range(6):
        line(ctx, [(540 + (k - 2.5) * 130, FEET - 22), (540 + (k - 2.5) * 330, H)], hexc("#2A140C"), 3, 0.5)
    for k in range(4):
        dv.diya(ctx, 655 + 115 * k, FEET + 52, 0.62, t + k, a=1.0)


def room(ctx, t, night=1.0, altar_x=900, win_x=90):
    if night > 0.5:
        vgrad(ctx, ((0, "#2E3050"), (0.6, "#1C1C34"), (1, "#0E0E1A")))
    else:
        vgrad(ctx, ((0, "#E8C898"), (0.6, "#C89A68"), (1, "#5A3A24")))
    if win_x is not None:
        window(ctx, win_x, 370, 250, 290, t, night)
    ctx.rectangle(-80, FEET - 26, W + 160, H)
    rgba(ctx, hexc("#3A2A22") if night > 0.5 else hexc("#7A5236"))
    ctx.fill()
    for k in range(5):
        line(ctx, [(-80, FEET + 20 + 60 * k * (1 + k * 0.2)), (W + 80, FEET + 20 + 60 * k * (1 + k * 0.2))],
             hexc("#1E1410"), 3, 0.4)
    if altar_x is not None:
        home_altar(ctx, altar_x, 640, t)


def table(ctx, x, y, w=420):
    for side in (-1, 1):
        _grad_poly(ctx, [(x + side * (w / 2 - 14), y), (x + side * (w / 2 - 40), y), (x + side * (w / 2 - 36), FEET + 12),
                         (x + side * (w / 2 - 18), FEET + 12)], hexc("#7A4A2A"), hexc("#3A2212"), 0, y, 0, FEET, k=0.02)
    rrect(ctx, x - w / 2, y - 14, w, 30, 6)
    rgba(ctx, hexc("#9A6238"))
    ctx.fill()


def laptop_side(ctx, x, y, s, lit, back=False):
    """Laptop on a table. back=True shows the lid from behind (he sits behind it)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _grad_poly(ctx, [(-120, -8), (120, -8), (140, 10), (-140, 10)], hexc("#A8AEBC"), hexc("#5A6070"), 0, -8, 0, 10, k=0.01)
    rrect(ctx, -115, -160, 230, 152, 10)
    rgba(ctx, hexc("#4A5060") if back else hexc("#12141E"))
    ctx.fill()
    if back:
        circle(ctx, 0, -84, 12, GOLD_A, 0.5 + 0.5 * lit)
        glow(ctx, 0, -170, 170, hexc("#9CC8FF"), 0.35 * lit)
    elif lit > 0:
        rrect(ctx, -104, -150, 208, 132, 6)
        rgba(ctx, hexc("#FFD98A"), lit)
        ctx.fill()
        glow(ctx, 0, -84, 230, GOLD_A, 0.6 * lit)
        group(ctx, lit, lambda: dv.krishna(ctx, 0, -22, 0.14, 0.0, pose="flute", aura=False))
    ctx.restore()


def video_tile(ctx, x, y, w, h, grey, k, pop=1.0):
    """A finished video on the wall: a warm little scene with a play triangle; grey = nobody watched."""
    if pop <= 0:
        return
    ctx.save()
    ctx.translate(x + w / 2, y + h / 2)
    ctx.scale(pop, pop)
    ctx.translate(-w / 2, -h / 2)
    if grey < 0.5:
        glow(ctx, w / 2, h / 2, w, GOLD_A, 0.5 * (1 - 2 * grey))
    cols = ("#E88A3A", "#7A5AC8", "#3A9AA8", "#C84A5A", "#F2B83A")
    base, dull = hexc(cols[k % 5]), hexc("#4A4C58")
    mix = tuple(lerp(base[i], dull[i], grey) for i in range(3))
    rrect(ctx, 0, 0, w, h, 12)
    rgba(ctx, mix)
    ctx.fill_preserve()
    rgba(ctx, GOLD_A if grey < 0.5 else hexc("#2A2C36"))
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.move_to(w * 0.38, h * 0.36)
    ctx.line_to(w * 0.68, h * 0.5)
    ctx.line_to(w * 0.38, h * 0.64)
    ctx.close_path()
    rgba(ctx, (1, 1, 1), 1 - 0.6 * grey)
    ctx.fill()
    ctx.restore()


def shikhar(ctx, x, y, s, kind, lit, t):
    """Three temple styles (nagara spire, southern gopuram, mountain stone temple); lit 0..1 = its lamps come on."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if lit > 0:
        glow(ctx, 0, -120, 260, GOLD_A, 0.75 * lit)
    c1, c2 = hexc("#E8B070"), hexc("#7A4428")
    dark1, dark2 = hexc("#6E5670"), hexc("#3A2E48")
    top = tuple(lerp(dark1[i], c1[i], lit) for i in range(3))
    bot = tuple(lerp(dark2[i], c2[i], lit) for i in range(3))
    if kind == "nagara":
        _grad_poly(ctx, [(-80, 0), (-76, -110), (-52, -210), (-12, -290), (12, -290), (52, -210), (76, -110), (80, 0)],
                   top, bot, 0, -290, 0, 0, k=0.08)
        for k in range(4):
            line(ctx, [(-70 + 12 * k, -70 - 52 * k), (70 - 12 * k, -70 - 52 * k)], bot, 5)
        peak = -290
    elif kind == "gopuram":
        for k in range(5):
            w = 96 - 13 * k
            _grad_poly(ctx, [(-w, -54 * k), (w, -54 * k), (w - 9, -54 * k - 50), (-w + 9, -54 * k - 50)], top, bot,
                       0, -54 * k - 50, 0, -54 * k, k=0.01)
        peak = -268
    else:
        _grad_poly(ctx, [(-96, 0), (-96, -120), (96, -120), (96, 0)], top, bot, 0, -120, 0, 0, k=0.01)
        _grad_poly(ctx, [(-108, -120), (108, -120), (60, -186), (-60, -186)], bot, dark2, 0, -186, 0, -120, k=0.01)
        _grad_poly(ctx, [(-50, -186), (50, -186), (36, -262), (-36, -262)], top, bot, 0, -262, 0, -186, k=0.02)
        peak = -262
    smooth(ctx, [(-22, 0), (-22, -50), (0, -74), (22, -50), (22, 0)], k=0.08)
    rgba(ctx, hexc("#FFE6A0") if lit > 0.3 else hexc("#1E1828"))
    ctx.fill()
    circle(ctx, 0, peak - 8, 11, GOLD_A)
    line(ctx, [(0, peak - 10), (0, peak - 84)], hexc("#6A4424"), 5)
    w = 7 * math.sin(t * 5 + x)
    ctx.move_to(0, peak - 84)
    ctx.line_to(58, peak - 66 + w)
    ctx.line_to(0, peak - 46)
    ctx.close_path()
    rgba(ctx, SAFF)
    ctx.fill()
    ctx.restore()


def yatra_bg(ctx, t):
    vgrad(ctx, ((0, "#28407E"), (0.32, "#C87A8A"), (0.52, "#FFD08A"), (1, "#FFE6B0")), 1250)
    glow(ctx, 540, 660, 560, GOLD_A, 0.55)
    for peaks, col in ((((-80, 760), (90, 560), (230, 700), (400, 520), (560, 690), (760, 500), (930, 680), (1160, 560)),
                        "#A890B4"),):
        ctx.move_to(-80, H)
        for p in peaks:
            ctx.line_to(*p)
        ctx.line_to(W + 80, H)
        ctx.close_path()
        rgba(ctx, hexc(col), 0.85)
        ctx.fill()
        for (px, py) in peaks[1::2]:                            # snow caps
            _grad_poly(ctx, [(px, py), (px + 46, py + 50), (px + 14, py + 40), (px - 8, py + 62), (px - 44, py + 50)],
                       (1, 1, 1), hexc("#E8D8E8"), 0, py, 0, py + 60, k=0.02, sw=0.5)


def yatra_front(ctx):
    _grad_poly(ctx, [(-140, H + 60), (-140, 960), (180, 900), (430, 985), (700, 930), (960, 860), (1220, 900),
                     (1220, H + 60)], hexc("#7A7A52"), hexc("#3A4230"), 0, 860, 0, 1300, k=0.1)
    _grad_poly(ctx, [(-140, H + 60), (-140, 1140), (300, 1128), (760, 1120), (1220, 1130), (1220, H + 60)],
               hexc("#B89058"), hexc("#3A2A1A"), 0, 1120, 0, 1500, k=0.08)
    for i in range(26):
        x, y = rnd(i, 1) * W, 1200 + 260 * rnd(i, 2)
        ell(ctx, x, y, 10 + 14 * rnd(i, 3), 5 + 5 * rnd(i, 4))
        rgba(ctx, hexc("#5A4226"), 0.5)
        ctx.fill()


# =============================================================================
# Scenes
# =============================================================================
class Mannat(Cued):
    def beats(self, d):
        return {"m": self.cue("MANNAT", d * 0.35), "p": self.cue("MAA", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "ghanti"), (b["p"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_in_out(clamp((t - b["p"]) / 0.6))
        mandir_bg(ctx, t)
        ring = max(0.0, 1 - t / 2.2)
        bell(ctx, 350, 500, t, ring=ring)
        _contact_shadow(ctx, 830, FEET, a=0.4)
        adult_krishna(ctx, 830, FY, 0.73, t, pose="bless", flip=True)
        cast(ctx, 110, 0.71, t, "papa", pose="namaste")
        cast(ctx, 290, 0.69, t + 0.4, "maa", pose="namaste")
        cast(ctx, 478, 0.74, t, "beta", pose="namaste")
        if u > 0:                                               # blessing light reaches the parents
            for i in range(16):
                q = (t * 0.6 + i / 16) % 1
                circle(ctx, lerp(760, 200, q), lerp(650, 600, q) - 130 * math.sin(math.pi * q) + 16 * math.sin(i * 3),
                       5 + 4 * rnd(i, 2), GOLD_A, 0.9 * u * math.sin(math.pi * q))
        dv.petals(ctx, t, n=22, seed=5, a=0.8)
        _film_grain(ctx, t)
        hook_text(ctx, t, "MAA PAPA KO", "HAR MANDIR!", y=196)


class Jeb(Cued):
    def beats(self, d):
        return {"k": self.cue("KHAALI", 0.4), "b": self.cue("BHAGWAN", d * 0.45), "s": self.cue("KAHANIYAN", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["k"], "soft_thud"), (b["b"], "whoosh"), (b["s"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        hope = ease_in_out(clamp((t - b["b"]) / 0.5))
        lit = ease_in_out(clamp((t - b["s"]) / 0.5))
        room(ctx, t, 1.0, altar_x=820, win_x=70)
        table(ctx, 800, 960)
        laptop_side(ctx, 800, 944, 1.05, lit)
        cast(ctx, 370, 0.80, t, "beta", pose="heart" if hope > 0.5 else "pockets", mood="calm" if hope > 0.5 else "sad")
        if t < b["b"]:                                          # last coin drops out
            q = clamp((t - b["k"]) / 0.5)
            if q > 0:
                circle(ctx, 470, lerp(870, FEET + 4, q * q), 11, GOLD_A)
        if hope > 0:                                            # light pours from the altar into the laptop
            for i in range(26):
                q = (t * 0.9 + i / 26) % 1
                circle(ctx, 820 - 10 * math.sin(q * 9 + i), lerp(650, 860, q), 5 + 5 * rnd(i, 1), GOLD_A, 0.9 * hope * (1 - q * 0.5))
        sparkle_burst(ctx, 800, 850, clamp((t - b["s"]) / 0.8), n=18, r=230)
        _film_grain(ctx, t)


class Roz(Cued):
    def beats(self, d):
        return {"n": self.cue("NAHI", d * 0.25), "r": self.cue("ROZ", d * 0.55), "k": self.cue("NAYI", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(b["n"], "tick"), (b["n"] + 0.25, "tick"), (b["n"] + 0.5, "tick"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        night = 1.0 if t < b["r"] or int((t - b["r"]) / 0.45) % 2 == 1 else 0.0     # days and nights pass
        room(ctx, t, night, altar_x=None, win_x=70)
        golden_krishna(ctx, 850, 0.78, t, a=0.62 + 0.25 * clamp((t - b["k"]) / 0.5), flip=True)
        for k in range(3):                                      # his finished videos go grey one after another
            video_tile(ctx, 372 + 98 * k, 318, 84, 132, ease_in_out(clamp((t - b["n"] - 0.22 * k) / 0.3)), k)
        person(ctx, 480, FY + 95, 0.82, t, who="beta", pose="type", mood="sad" if t < b["r"] else "calm", legs=False)
        glow(ctx, 480, 720, 190, hexc("#9CC8FF"), 0.22)
        _grad_poly(ctx, [(246, 925), (714, 925), (714, FEET + 12), (246, FEET + 12)], hexc("#7A4A2A"), hexc("#3A2212"),
                   0, 925, 0, FEET, k=0.005)
        table(ctx, 480, 925, 520)
        laptop_side(ctx, 480, 910, 1.15, 1.0, back=True)
        for k in range(3):                                      # empty tea glasses pile up
            if t > b["r"] + 0.35 * k - 0.35:
                _grad_poly(ctx, [(264 + 34 * k, 868), (290 + 34 * k, 868), (286 + 34 * k, 910), (268 + 34 * k, 910)],
                           hexc("#E8D8C0"), hexc("#A86A3A"), 0, 868, 0, 910, k=0.03)
        u = ease_in_out(clamp((t - b["k"]) / 0.45))
        if u > 0:                                               # a new story rises from the laptop, glowing
            video_tile(ctx, lerp(438, 672, u), lerp(720, 318, u), 84, 132, 0.0, 4, pop=0.4 + 0.75 * u)
            sparkle_burst(ctx, 714, 384, clamp((t - b["k"] - 0.3) / 0.8), n=14, r=170)
        _film_grain(ctx, t)


def _cell(ctx, k, w, h, t):
    """Small living scenes from this channel's kathas (drawn here, not screenshots)."""
    skies = (("#2A2A6A", "#E88A5A"), ("#0E2A4A", "#4A9AC8"), ("#5A1A2A", "#F2A03A"), ("#1A3A2A", "#A8C86A"),
             ("#2A1A4A", "#B86AA8"), ("#7A3A1A", "#FFD07A"))[k]
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgb(0, *hexc(skies[0]))
    g.add_color_stop_rgb(1, *hexc(skies[1]))
    ctx.set_source(g)
    ctx.paint()
    cx = w / 2
    if k == 0:
        dv.krishna(ctx, cx, h - 8, 0.25, t, pose="flute", aura=False)
    elif k == 1:
        glow(ctx, cx, h * 0.4, 110, (1, 1, 1), 0.4)
        _grad_poly(ctx, [(cx - 120, h), (cx, h * 0.3), (cx + 120, h)], (1, 1, 1), hexc("#6A8AB0"), 0, h * 0.3, 0, h, k=0.02)
        dv.trishul(ctx, cx, h - 10, 0.36, t)
    elif k == 2:
        adult_krishna(ctx, cx, h + 6, 0.25, t, pose="bless")
    elif k == 3:
        dv.peepal(ctx, cx, h - 4, 0.28, t)
    elif k == 4:
        dv.karna(ctx, cx, h + 2, 0.26, t)
    else:
        glow(ctx, cx, h * 0.6, 110, GOLD_A, 0.7)
        dv.petals(ctx, t, n=14, seed=3, a=0.7)


class Channel(Cued):
    def beats(self, d):
        return {"n": self.cue("NAHI", d * 0.35), "c": self.cue("CHANNEL", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        c = ease_in_out(clamp((t - b["c"]) / 0.5))
        vgrad(ctx, ((0, "#171A38"), (0.6, "#2A1E3E"), (1, "#100C18")))
        ctx.rectangle(-80, FEET - 24, W + 160, H)
        rgba(ctx, hexc("#2A1C1A"))
        ctx.fill()
        glow(ctx, 540, 620, 640, GOLD_A, 0.25 + 0.3 * c)
        x0, y0, cw, ch = 96, 330, 286, 268
        rrect(ctx, x0 - 22, y0 - 22, 3 * cw + 2 * 14 + 44, 2 * ch + 14 + 44, 22)
        rgba(ctx, hexc("#0A0B12"))
        ctx.fill_preserve()
        rgba(ctx, GOLD_A, 0.4 + 0.6 * c)
        ctx.set_line_width(7)
        ctx.stroke()
        for k in range(6):
            on = ease_in_out(clamp((t + 0.25 - 0.12 * k) / 0.3))
            ctx.save()
            ctx.translate(x0 + (k % 3) * (cw + 14), y0 + (k // 3) * (ch + 14))
            rrect(ctx, 0, 0, cw, ch, 12)
            ctx.clip()
            group(ctx, on, lambda k=k: _cell(ctx, k, cw, ch, t))
            ctx.restore()
        _contact_shadow(ctx, 860, FEET, a=0.3)
        golden_krishna(ctx, 860, 0.72, t, a=0.35 + 0.6 * c, flip=True)
        # he looks at his work, then steps forward and puts his hand on his heart
        cast(ctx, lerp(270, 330, c), lerp(0.72, 0.80, c), t, "beta", pose="heart" if c > 0.4 else "stand")
        sparkle_burst(ctx, 330, 640, clamp((t - b["c"] - 0.1) / 0.8), n=16, r=240)
        _film_grain(ctx, t)


class Baaki(Cued):
    def beats(self, d):
        return {"m": self.cue("MANNAT", 0.15), "b": self.cue("BHAROSA", d * 0.6)}

    def events(self, d):
        return [(self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_in_out(clamp((t - b["b"]) / 0.5))
        room(ctx, t, 0.0, altar_x=822, win_x=None)
        glow(ctx, 230, 700, 460, GOLD_A, 0.35 + 0.3 * u)
        golden_krishna(ctx, 190, 0.76, t, a=0.62 + 0.36 * u)
        cast(ctx, 950, 0.74, t, "papa", pose="heart" if u > 0.3 else "stand", flip=True)
        cast(ctx, 470, 0.75, t, "beta", pose="namaste", mood="sad" if u < 0.4 else "calm")
        cast(ctx, 690, 0.72, t, "maa", pose="bless" if t > 0.35 else "stand", flip=True)
        for i in range(18):
            q = (t * 0.5 + i / 18) % 1
            circle(ctx, 470 + 90 * math.sin(i * 2.3 + q * 4), lerp(1100, 480, q), 4 + 4 * rnd(i, 1), GOLD_A,
                   0.85 * u * math.sin(math.pi * q))
        _film_grain(ctx, t)


TEMPLES = [(150, 905, 0.66, "nagara"), (405, 985, 0.62, "gopuram"), (665, 945, 0.66, "stone"), (945, 872, 0.80, "nagara")]


class Mandir(Cued):
    def beats(self, d):
        return {"p": self.cue("PEHLE", d * 0.3), "k": self.cue("KIS", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        step = (b["k"] - b["p"] + 0.5) / 4
        return [(0.05, "whoosh")] + [(b["p"] + step * k, "ghanti") for k in range(0, 4, 2)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        step = (b["k"] - b["p"] + 0.5) / 4
        yatra_bg(ctx, t)
        glow(ctx, 540, 560, 380, GOLD_A, 0.5)                   # Shri Krishna smiles over the whole yatra
        group(ctx, 0.80, lambda: adult_krishna(ctx, 540, 1010, 0.74, t, pose="bless"))
        yatra_front(ctx)
        for k, (x, y, s, kind) in enumerate(TEMPLES):
            shikhar(ctx, x, y + 24, s, kind, ease_in_out(clamp((t - b["p"] - step * k + 0.1) / 0.4)), t)
        k = clamp(t / max(d, 0.5))
        for who, dx, s in (("papa", 0, 0.58), ("maa", 150, 0.56), ("beta", 300, 0.60)):
            x = lerp(90, 250, k) + dx
            _contact_shadow(ctx, x, FEET + 4, rx=72, a=0.4)
            person(ctx, x, FEET + 12, s, t, who=who, walk=1.0)
        dv.petals(ctx, t, n=26, seed=9, a=0.8)
        _film_grain(ctx, t)
        if t > d - 0.4:
            ctx.push_group()
            SCENE_CLASSES["mannat"]().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.4)) / 0.4))


SCENES = [Mannat, Jeb, Roz, Channel, Baaki, Mandir]
SCENE_CLASSES = {"mannat": Mannat, "jeb": Jeb, "roz": Roz, "channel": Channel, "baaki": Baaki, "mandir": Mandir}

UPLOAD = {
    "titles": [
        "Bhagwan Se Mannat Maangi: Maa Papa Ko Har Mandir Le Jaunga #shorts",
        "Maa Papa Ko Sabse Pehle Kis Mandir Le Jaun? Sachi Kahani #shorts",
        "Jeb Khaali Thi... Phir Bhagwan Ki Kahaniyan Banani Shuru Ki #shorts",
    ],
    "thumb_text": "HAR MANDIR!",
    "queries": ["maa papa tirth yatra", "bhagwan se mannat", "maa papa ke liye"],
    "description": (
        "Ye is channel ki sachi kahani hai. Ek bete ne bhagwan se mannat maangi ki Maa Papa ko har mandir le jaunga. "
        "Jeb khaali thi, to usne bhagwan ki kahaniyan banana shuru kar diya. Mannat abhi baaki hai, par bharosa poora "
        "hai.\n\n"
        "Aap bataiye, Maa Papa ki tirth yatra sabse pehle kis mandir se shuru ho?\n\n"
        "Sachi kahani, kirdaar animation mein banaye gaye hain."
    ),
    "tags": [
        "maa papa tirth yatra", "bhagwan se mannat", "maa papa", "tirth yatra", "mandir darshan", "sachi kahani",
        "kedarnath", "tirupati", "vrindavan", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#MaaPapa", "#TirthYatra"],
    "pinned_comment": (
        "Maa Papa ki yatra sabse pehle kahan se shuru karun: KEDARNATH ya VRINDAVAN? 🙏 Aapke mann mein koi aur mandir ho "
        "to uska naam likho. Aap apne Maa Papa ko kahan le jaana chahte ho?"
    ),
}


def thumbnail(ctx):
    mandir_bg(ctx, 0.5)
    adult_krishna(ctx, 830, FY, 0.80, 0.5, pose="bless", flip=True)
    cast(ctx, 110, 0.74, 0.5, "papa", pose="namaste")
    cast(ctx, 290, 0.72, 0.5, "maa", pose="namaste")
    cast(ctx, 478, 0.78, 0.5, "beta", pose="namaste")
    hook_text(ctx, 0.0, "MAA PAPA KO", "HAR MANDIR!", y=130)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
