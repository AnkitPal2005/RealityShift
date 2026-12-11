"""Bhookhe Sadhu Aur Ram Ji Ke Bhakt Ki Sachchi Pariksha (~24s, 6 scenes, kalpanik prerak katha, loop).

  1. hook    - Moonlit village: Shri Ram's golden form watches over a mud hut, Ramu at the door with a thali
  2. roti    - Inside the hut: chulha fire, two rotis puff on the tava, Ram murti + diya in the wall niche
  3. sadhu   - Hut doorway at night: a hungry old sadhu stands outside, Ramu freezes with the bhog thali
  4. daan    - Ramu hands the thali to the sadhu (thali travels on the words), the Ram murti glows
  5. darshan - The sadhu takes the first bite, golden flash, the sadhu becomes Shri Ram smiling (payoff)
  6. loop    - Shri Ram blessing, Ramu with folded hands; cross-fade into the hook
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back  # noqa: F401
import core.devta as dv
from core.devta import ell, gem, group, ink, smooth  # noqa: F401

import longform.mahabharat_3_shrap as m3
from longform.mahabharat_3_shrap import FIRE_R, _adult_head, _anat_arm, _anat_leg, _grad_poly, _poly_ink
from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, MAN_Y, SAFF, dawn_wash
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "BHOOKHE SADHU AUR RAM JI KE BHAKT KI SACHCHI PARIKSHA"
OUTPUTS = {"edge": "ram_bhakt_pariksha_short.mp4", "files": "ram_bhakt_pariksha_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 80
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Kalpanik prerak katha (fictional inspirational story) in the folk tradition of 'Bhagwan atithi ke roop mein'.",
    "Taittiriya Upanishad 1.11.2 (atithi devo bhava: treat the guest as God).",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Moonlit village: Shri Ram's golden form watches over a mud hut; Ramu at the door holding a thali",
        "vo": [
            ("build", [("राम जी की परीक्षा में,", "RAM JI KI PARIKSHA MEIN,"),
                       ("बड़े बड़े भक्त हार जाते हैं।", "BADE BADE BHAKT HAAR JAATE HAIN.")], 0.04),
        ],
    },
    {
        "key": "roti",
        "text": "",
        "visual": "Inside the hut: chulha fire, two rotis puff on the tava, Ram murti and diya in the wall niche",
        "vo": [
            ("tell", [("दिन भर भूखे रामू ने,", "DIN BHAR BHOOKHE RAMU NE,"),
                      ("भोग के लिए दो रोटी बनाई।", "BHOG KE LIYE DO ROTI BANAYI.")], 0.04),
        ],
    },
    {
        "key": "sadhu",
        "text": "",
        "visual": "Hut doorway at night: a hungry old sadhu stands outside, Ramu freezes holding the bhog thali",
        "vo": [
            ("low", [("थाली उठाई तो दरवाजे पर,", "THAALI UTHAYI TO DARWAZE PAR,"),
                     ("एक भूखा साधु खड़ा मिला।", "EK BHOOKHA SADHU KHADA MILA.")], 0.04),
        ],
    },
    {
        "key": "daan",
        "text": "",
        "visual": "Ramu hands the thali to the sadhu; the Ram murti in the niche glows",
        "vo": [
            ("tell", [("तुम होते तो भोग बचाते,", "TUM HOTE TO BHOG BACHATE,"),
                      ("पर रामू ने रोटी दे दी।", "PAR RAMU NE ROTI DE DI.")], 0.04),
        ],
    },
    {
        "key": "darshan",
        "text": "",
        "visual": "Sadhu takes the first bite, golden flash, the sadhu becomes Shri Ram smiling",
        "vo": [
            ("awe", [("साधु ने पहला कौर खाया,", "SADHU NE PEHLA KAUR KHAYA,"),
                     ("तो सामने राम जी मुस्कुरा रहे थे।", "TO SAAMNE RAM JI MUSKURA RAHE THE.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Shri Ram blessing, Ramu with folded hands; seamless loop into the hook",
        "vo": [
            ("punch", [("जो सेवा को पूजा माने,", "JO SEVA KO POOJA MAANE,"),
                       ("वो जय श्री राम लिखे,", "WO JAI SHRI RAM LIKHE,"),
                       ("क्योंकि", "KYONKI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "RAM": hexc("#82C4FF"), "PARIKSHA": GOLD_A, "HAAR": hexc("#FF8A80"), "BHOOKHE": hexc("#FF8A80"),
    "RAMU": hexc("#69F0AE"), "BHOG": GOLD_A, "ROTI": hexc("#FFCC80"), "SADHU": SAFF, "BHOOKHA": hexc("#FF8A80"),
    "BACHATE": hexc("#FF8A80"), "KAUR": GOLD_A, "MUSKURA": GOLD_A, "SEVA": hexc("#69F0AE"), "POOJA": GOLD_A,
    "JAI": GOLD_A,
})

RAM_SKIN = hexc("#4A86D8")
HUT_WALL = hexc("#8A5A3A")
DHOTI = hexc("#EDE6D6")
KURTA = hexc("#C9B48E")
KURTA_D = hexc("#9C875F")


# =============================================================================
# Characters (7-head realistic rigs)
# =============================================================================
def ramu(ctx, x, y, s, t, pose="stand", mood="calm", flip=False, a=1.0, hold=0.0):
    """Ramu: thin village bhakt in a faded kurta, white dhoti and red gamchha.
    Poses: stand, offer (thali held forward, hold 0..1 extends the arms), cook (hand to the tava), namaste."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        skin = hexc("#B97B52")
        for sx in (-30, 30):
            _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14, skin)
        # Dhoti (knee length) over the legs
        _grad_poly(ctx, [(-66, -450), (66, -450), (78, -250), (20, -236), (0, -300), (-20, -236), (-78, -250)],
                   DHOTI, hexc("#BDB5A2"), 0, -450, 0, -236, k=0.12)
        breathe = 3 * math.sin(t * 2.2)
        _grad_poly(ctx, [(-80, -700 + breathe), (-34, -722 + breathe), (34, -722 + breathe), (80, -700 + breathe),
                         (68, -420), (-68, -420)], KURTA, KURTA_D, -50, -720, 60, -420, k=0.1)
        # Red gamchha over the left shoulder
        line(ctx, [(-60, -716), (-20, -640), (30, -560)], hexc("#C62828"), 16)
        line(ctx, [(-60, -716), (-74, -600)], hexc("#C62828"), 14)
        Ls, Rs = (-80, -688), (80, -688)
        if pose == "offer":
            k = ease_in_out(clamp(hold))
            hx = lerp(70, 170, k)
            _anat_arm(ctx, *Ls, -60, -560, lerp(-10, 90, k), -560, skin, sleeve_col=KURTA)
            _anat_arm(ctx, *Rs, 120, -580, hx, -560, skin, sleeve_col=KURTA)
        elif pose == "cook":
            _anat_arm(ctx, *Ls, -108, -565, -96, -455, skin, sleeve_col=KURTA)
            _anat_arm(ctx, *Rs, 130, -600, 200 + 10 * math.sin(t * 6), -520, skin, sleeve_col=KURTA)
        elif pose == "namaste":
            _anat_arm(ctx, *Ls, -100, -580, -14, -645, skin, sleeve_col=KURTA)
            _anat_arm(ctx, *Rs, 100, -580, 14, -645, skin, sleeve_col=KURTA)
        else:
            _anat_arm(ctx, *Ls, -108, -565, -96, -455, skin, sleeve_col=KURTA)
            _anat_arm(ctx, *Rs, 108, -565, 96, -455, skin, sleeve_col=KURTA)
        _adult_head(ctx, t, skin, hexc("#20170F"), mood=mood, tilak=True)
        # Thin village moustache
        ctx.move_to(-16, -782)
        ctx.curve_to(-8, -788, 8, -788, 16, -782)
        rgba(ctx, hexc("#20170F"), 0.9)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.restore()

    group(ctx, a, draw)


def thali(ctx, x, y, s=1.0, rotis=2, a=1.0, steam=0.0, t=0.0):
    """Brass thali with rotis, a little gur and a tulsi leaf (bhog)."""
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ell(ctx, 0, 0, 92, 24)
    rgba(ctx, hexc("#C8962E"), a)
    ctx.fill()
    ell(ctx, 0, -4, 80, 18)
    rgba(ctx, hexc("#E8C25A"), a)
    ctx.fill()
    for i in range(rotis):
        ell(ctx, -22 + i * 28, -14 - i * 6, 46, 14)
        rgba(ctx, hexc("#E0B070"), a)
        ctx.fill()
        ell(ctx, -22 + i * 28, -16 - i * 6, 30, 7)
        rgba(ctx, hexc("#B9844A"), 0.6 * a)
        ctx.fill()
    ell(ctx, 52, -8, 12, 8)
    rgba(ctx, hexc("#8A4B1E"), a)
    ctx.fill()
    ell(ctx, -56, -10, 10, 5)
    rgba(ctx, hexc("#3E8E41"), a)
    ctx.fill()
    for i in range(3):
        if steam > 0:
            k = (t * 0.8 + i * 0.33) % 1.0
            ctx.move_to(-20 + i * 20, -30 - 80 * k)
            ctx.curve_to(-30 + i * 20, -50 - 80 * k, -10 + i * 20, -70 - 80 * k, -20 + i * 20, -90 - 80 * k)
            rgba(ctx, (1, 1, 1), 0.35 * steam * (1 - k) * a)
            ctx.set_line_width(4)
            ctx.stroke()
    ctx.restore()


def sadhu_r(ctx, x, y, s, t, pose="beg", flip=False, a=1.0, divine=0.0):
    """Old sadhu (realistic): saffron robe, white beard and jata, rudraksha, wooden danda.
    Poses: beg (palm forward), receive (both hands forward), eat (hand to mouth)."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        skin = hexc("#A8714A")
        if divine > 0:
            glow(ctx, 0, -560, 320, GOLD_A, 0.5 * divine)
        for sx in (-28, 28):
            _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14, skin)
        # Long saffron robe
        _grad_poly(ctx, [(-84, -702), (-34, -724), (34, -724), (84, -702), (90, -90), (-90, -90)],
                   hexc("#E8792A"), hexc("#A84A12"), 0, -724, 0, -90, k=0.1)
        line(ctx, [(-70, -706), (60, -420)], hexc("#C85A16"), 22)
        # Rudraksha mala
        for i in range(11):
            ang = 0.35 + i * (math.pi - 0.7) / 10
            circle(ctx, 40 * math.cos(ang), -716 + 70 * math.sin(ang), 5, hexc("#6B3A1E"))
        Ls, Rs = (-84, -688), (84, -688)
        # Wooden danda in the left hand
        line(ctx, [(-112, -980), (-112, -20)], hexc("#7A4E2A"), 10)
        _anat_arm(ctx, *Ls, -120, -600, -112, -520, skin, sleeve_col=hexc("#D9692A"))
        if pose == "receive":
            _anat_arm(ctx, *Rs, 130, -600, 150, -560, skin, sleeve_col=hexc("#D9692A"))
        elif pose == "eat":
            _anat_arm(ctx, *Rs, 120, -620, 22, -760, skin, sleeve_col=hexc("#D9692A"))
        else:
            _anat_arm(ctx, *Rs, 130, -590, 170, -640, skin, sleeve_col=hexc("#D9692A"))
        _adult_head(ctx, t, skin, hexc("#E8E4DC"), mood="calm", tilak=True)
        # White flowing beard + moustache
        smooth(ctx, [(-44, -796), (-38, -752), (-20, -700), (0, -680), (20, -700), (38, -752), (44, -796),
                     (24, -774), (0, -770), (-24, -774)], k=0.16)
        rgba(ctx, hexc("#F2EFE8"))
        ctx.fill_preserve()
        ink(ctx, hexc("#C9C3B8"), 1.6)
        # Jata bun on top
        ell(ctx, 0, -900, 34, 26)
        rgba(ctx, hexc("#DAD5CB"))
        ctx.fill_preserve()
        ink(ctx, hexc("#B8B2A6"), 1.6)
        # Tripundra (three white lines)
        for k in range(3):
            line(ctx, [(-22, -846 + k * 7), (22, -846 + k * 7)], (1, 1, 1), 2.4)
        ctx.restore()

    group(ctx, a, draw)


def _ram_head(ctx, t):
    """Shri Ram's face: the gentle 7-head face without the peacock feather, with a tall Raghuvanshi mukut."""
    orig = m3._mor_pankh
    m3._mor_pankh = lambda *a, **k: None
    try:
        m3._sundar_krishna_head(ctx, t, hexc("#14192E"))
    finally:
        m3._mor_pankh = orig
    ctx.save()
    ctx.translate(0, -744)
    ctx.scale(1.12, 1.12)
    ctx.translate(0, 744)
    # Tall layered Raghuvanshi mukut (covers the smaller crown) - sun emblem, no peacock feather
    _grad_poly(ctx, [(-50, -856), (-46, -930), (-30, -960), (-20, -1010), (0, -1040), (20, -1010), (30, -960),
                     (46, -930), (50, -856)], GOLD_HI, GOLD, 0, -1040, 0, -856, k=0.05)
    rrect(ctx, -52, -870, 104, 18, 5)
    ink(ctx, GOLD_HI, 2)
    for k in range(3):
        rrect(ctx, -40 + k * 4, -912 - k * 40, 80 - k * 8, 8, 3)
        rgba(ctx, GOLD_DK, 0.6)
        ctx.fill()
    circle(ctx, 0, -930, 16, hexc("#FF8F00"))
    for k in range(8):
        ang = k * math.pi / 4 + t * 0.6
        line(ctx, [(16 * math.cos(ang), -930 + 16 * math.sin(ang)),
                   (24 * math.cos(ang), -930 + 24 * math.sin(ang))], GOLD_HI, 2.4)
    gem(ctx, 0, -1000, 7, FIRE_R)
    for side in (-1, 1):
        gem(ctx, side * 30, -892, 5, hexc("#2BB673"))
    ctx.restore()


def shri_ram_r(ctx, x, y, s, t, pose="bless", flip=False, a=1.0):
    """7-head Shri Ram: blue skin, deep saffron pitambar, Kodanda bow on the shoulder, quiver, tall mukut."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        skin, skin_d = RAM_SKIN, hexc("#26569E")
        glow(ctx, 0, -560, 280, GOLD_HI, 0.32)
        # Long hair behind
        _grad_poly(ctx, [(-54, -845), (-70, -735), (-74, -630), (74, -630), (70, -735), (54, -845)],
                   hexc("#14192E"), hexc("#0A0D1A"), 0, -845, 0, -630, k=0.16)
        # Quiver behind the right shoulder
        _grad_poly(ctx, [(40, -790), (78, -800), (98, -560), (62, -550)], hexc("#8D5A2B"), hexc("#5D3A1A"),
                   60, -800, 80, -550, k=0.05)
        for k in range(4):
            line(ctx, [(52 + k * 8, -800), (46 + k * 8, -850)], hexc("#E0C080"), 3)
        for sx in (-32, 32):
            _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14, skin)
            rrect(ctx, sx - 14, -30, 28, 10, 4)
            ink(ctx, GOLD_HI, 2)
        _grad_poly(ctx, [(-64, -445), (64, -445), (76, -85), (12, -75), (0, -135), (-12, -75), (-76, -85)],
                   hexc("#FF9800"), hexc("#D35400"), 0, -445, 0, -75, k=0.1)
        rrect(ctx, -64, -456, 128, 22, 6)
        ink(ctx, GOLD_HI, 2.5)
        _grad_poly(ctx, [(-86, -700), (-36, -724), (36, -724), (86, -700), (58, -445), (-58, -445)],
                   skin, skin_d, -50, -720, 60, -445, k=0.1)
        line(ctx, [(-56, -714), (52, -455)], hexc("#FFB300"), 12)
        rgba(ctx, GOLD_HI)
        ctx.set_line_width(7)
        ctx.arc(0, -722, 50, 0.25, math.pi - 0.25)
        ctx.stroke()
        Ls, Rs = (-86, -688), (86, -688)
        # Kodanda bow held upright in the left hand
        ctx.save()
        ctx.move_to(-150, -1000)
        ctx.curve_to(-60, -820, -60, -300, -150, -120)
        rgba(ctx, hexc("#6D4C2A"))
        ctx.set_line_width(12)
        ctx.stroke()
        line(ctx, [(-150, -1000), (-150, -120)], hexc("#E8E0C8"), 2)
        ctx.restore()
        _anat_arm(ctx, *Ls, -120, -580, -92, -560, skin)
        if pose == "bless":
            _anat_arm(ctx, *Rs, 128, -610, 124, -735, skin)
        elif pose == "smile_hand":
            _anat_arm(ctx, *Rs, 130, -600, 150, -560, skin)
        else:
            _anat_arm(ctx, *Rs, 114, -565, 102, -455, skin)
        for bx in (-104, 104):
            rrect(ctx, bx - 14, -635, 28, 10, 4)
            ink(ctx, GOLD_HI, 2)
        _ram_head(ctx, t)
        ctx.restore()

    group(ctx, a, draw)


# =============================================================================
# Backgrounds / props
# =============================================================================
def _village_night_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#070B1E"), (0.45, "#1B2550"), (0.7, "#2E3A66"), (1.0, "#16131C")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    for i in range(40):
        sx = (i * 137) % W
        sy = 120 + (i * 89) % 600
        circle(ctx, sx, sy, 2, (1, 1, 1), 0.3 + 0.3 * math.sin(t * 2 + i))
    glow(ctx, 860, 300, 160, hexc("#E8EEFF"), 0.35)
    circle(ctx, 860, 300, 52, hexc("#F4F1E6"))
    for i, (col, base, amp) in enumerate((("#1E2440", 900, 70), ("#171B30", 950, 50))):
        ctx.set_source_rgb(*hexc(col))
        ctx.move_to(-80, H)
        for x in range(-80, W + 100, 40):
            ctx.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x * 0.007 + i * 2.1)))
        ctx.line_to(W + 80, H)
        ctx.close_path()
        ctx.fill()
    ctx.set_source_rgb(*hexc("#2A2118"))
    ctx.rectangle(-80, 1000, W + 160, H)
    ctx.fill()


def mud_hut(ctx, x, y, s=1.0, lit=1.0):
    """Mud hut with a thatched roof and a lit doorway."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rgba(ctx, HUT_WALL)
    ctx.rectangle(-220, -300, 440, 300)
    ctx.fill()
    ctx.move_to(-280, -290)
    ctx.line_to(0, -520)
    ctx.line_to(280, -290)
    ctx.close_path()
    rgba(ctx, hexc("#7A6234"))
    ctx.fill()
    for k in range(12):
        line(ctx, [(-260 + k * 45, -300), (-120 + k * 20, -480)], hexc("#5E4A24"), 3, a=0.6)
    glow(ctx, 0, -130, 170, GOLD_A, 0.45 * lit)
    rgba(ctx, hexc("#FFB74D"), 0.85 * lit)
    rrect(ctx, -60, -240, 120, 240, 50)
    ctx.fill()
    ctx.restore()


def _hut_inside_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#2A170E"), (0.6, "#5A3420"), (1.0, "#24150E")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    # Mud wall texture
    for i in range(30):
        ell(ctx, (i * 173) % W, 420 + (i * 97) % 600, 40, 14)
        rgba(ctx, hexc("#3A2216"), 0.35)
        ctx.fill()
    ctx.set_source_rgb(*hexc("#3A2618"))
    ctx.rectangle(-80, FEET - 30, W + 160, H)
    ctx.fill()


def ram_niche(ctx, x, y, t, lit=0.6):
    """Wall niche with a small golden Ram murti silhouette (with bow) and a diya."""
    rgba(ctx, hexc("#1C100A"))
    rrect(ctx, x - 80, y - 200, 160, 210, 70)
    ctx.fill()
    glow(ctx, x, y - 90, 150, GOLD_A, 0.35 + 0.45 * lit)
    shri_ram_r(ctx, x + 6, y - 14, 0.19, t, pose="bless")
    dv.diya(ctx, x, y + 2, 0.55, t)


def chulha(ctx, x, y, t, fire=1.0):
    rgba(ctx, hexc("#6B4A32"))
    rrect(ctx, x - 110, y - 90, 220, 90, 26)
    ctx.fill()
    glow(ctx, x, y - 60, 120, hexc("#FF7A1A"), 0.6 * fire)
    for i in range(5):
        fx = x - 50 + i * 25
        h = 40 + 18 * math.sin(t * 9 + i * 1.7)
        ctx.move_to(fx - 12, y - 60)
        ctx.curve_to(fx - 10, y - 60 - h * 0.6, fx + 4, y - 60 - h, fx, y - 60 - h)
        ctx.curve_to(fx + 8, y - 60 - h * 0.5, fx + 12, y - 70, fx + 12, y - 60)
        rgba(ctx, hexc("#FFB300") if i % 2 else hexc("#FF6D00"), 0.9 * fire)
        ctx.fill()
    ell(ctx, x, y - 100, 100, 18)
    rgba(ctx, hexc("#2A2A2A"))
    ctx.fill()


def _doorway_bg(ctx, t):
    """Inside looking out: warm hut wall framing a moonlit doorway."""
    _village_night_bg(ctx, t)
    rgba(ctx, hexc("#4A2C1C"))
    ctx.rectangle(-80, -80, 380, H + 160)
    ctx.fill()
    ctx.rectangle(780, -80, 380, H + 160)
    ctx.fill()
    ctx.rectangle(-80, -80, W + 160, 420)
    ctx.fill()
    rgba(ctx, hexc("#6B4226"))
    ctx.set_line_width(26)
    ctx.rectangle(300, 420, 480, FEET + 20 - 420)
    ctx.stroke()


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def beats(self, d):
        return {"h": self.cue("HAAR", d * 0.6)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["h"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _village_night_bg(ctx, t)
        # Shri Ram's golden form watching from the sky
        glow(ctx, 540, 520, 420, GOLD_A, 0.30)
        dv.group(ctx, 0.40 + 0.06 * math.sin(t * 2), lambda: shri_ram_r(ctx, 560, 930, 0.70, t, pose="bless"))
        mud_hut(ctx, 250, FEET - 10, 0.9)
        _contact_shadow(ctx, 790, FEET, rx=95, a=0.5)
        look_up = clamp((t - b["h"]) / 0.6)
        ramu(ctx, 790, FEET + 10, 0.74, t, pose="offer", mood="sad" if look_up > 0.5 else "calm", hold=0.2,
             flip=True)
        thali(ctx, 790 - 0.74 * 120, FEET + 10 - 0.74 * 560, 0.8, t=t, steam=1.0)
        _film_grain(ctx, t)


class Roti(Cued):
    def beats(self, d):
        return {"r": self.cue("ROTI", d * 0.6)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["r"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _hut_inside_bg(ctx, t)
        ram_niche(ctx, 820, 760, t, lit=0.5)
        chulha(ctx, 600, FEET - 40, t)
        # Two rotis puff on the tava on the word
        for i in range(2):
            u = clamp((t - b["r"] - i * 0.35) / 0.4)
            puff = 1.0 + 0.35 * ease_out_back(u)
            ell(ctx, 560 + i * 80, FEET - 150 - 10 * u, 44 * puff, 13 * puff)
            rgba(ctx, hexc("#E0B070"), 1.0 if u > 0 else 0.0)
            ctx.fill()
        _contact_shadow(ctx, 330, FEET, rx=95, a=0.5)
        ramu(ctx, 330, FEET + 10, 0.76, t, pose="cook", mood="sad")
        _film_grain(ctx, t)


class Sadhu(Cued):
    def beats(self, d):
        return {"s": self.cue("SADHU", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["s"], "dingdong")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _doorway_bg(ctx, t)
        appear = clamp((t - b["s"] + 0.3) / 0.6)
        _contact_shadow(ctx, 600, FEET, rx=90, a=0.45 * appear)
        sadhu_r(ctx, 600, FEET + 10, 0.74, t, pose="beg", flip=True, a=appear)
        _contact_shadow(ctx, 230, FEET, rx=95, a=0.5)
        ramu(ctx, 230, FEET + 10, 0.76, t, pose="offer", mood="sad", hold=0.1)
        thali(ctx, 230 + 0.76 * 100, FEET + 10 - 0.76 * 560, 0.8, t=t, steam=1.0)
        ram_niche(ctx, 900, 820, t, lit=0.4)
        _film_grain(ctx, t)


class Daan(Cued):
    def beats(self, d):
        return {"p": self.cue("PAR RAMU", d * 0.5), "g": self.cue("DE DI", d * 0.75)}

    def events(self, d):
        return [(self.beats(d)["g"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        give = ease_in_out(clamp((t - b["p"] - 0.25) / max((d - b["p"]) * 0.55, 0.5)))
        _doorway_bg(ctx, t)
        ram_niche(ctx, 900, 820, t, lit=0.4 + 0.6 * give)
        _contact_shadow(ctx, 650, FEET, rx=90, a=0.45)
        sadhu_r(ctx, 650, FEET + 10, 0.74, t, pose="receive" if give > 0.6 else "beg", flip=True)
        rx = lerp(260, 400, give)
        _contact_shadow(ctx, rx, FEET, rx=95, a=0.5)
        ramu(ctx, rx, FEET + 10, 0.76, t, pose="offer", mood="calm", hold=0.3 + 0.7 * give)
        tx = lerp(rx + 0.76 * 110, 650 - 0.74 * 150, give)
        thali(ctx, tx, FEET + 10 - 0.76 * 560, 0.8, t=t, steam=1.0)
        sparkle_burst(ctx, 900, 700, clamp((t - b["g"]) / 0.6), n=10, r=160)
        _film_grain(ctx, t)


class Darshan(Cued):
    def beats(self, d):
        return {"k": self.cue("KAUR", 0.3), "r": self.cue("RAM JI", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(b["r"], "shimmer"), (b["r"] + 0.15, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        m = ease_in_out(clamp((t - b["r"]) / 0.7))
        _village_night_bg(ctx, t)
        dawn_wash(ctx, m, GOLD_A, 0.28)
        mud_hut(ctx, 160, FEET - 10, 0.7, lit=1.0)
        _rim_edge(ctx, 620, 720, 360, GOLD_A, 0.25 + 0.3 * m)
        _contact_shadow(ctx, 620, FEET, rx=100, a=0.45)
        if m < 1.0:
            sadhu_r(ctx, 620, FEET + 10, 0.74, t, pose="eat" if t > b["k"] else "receive", flip=True,
                    a=1.0 - m, divine=m)
            thali(ctx, 620 - 0.74 * 120, FEET + 10 - 0.74 * 520, 0.75, rotis=1, a=1.0 - m)
        if m > 0.0:
            shri_ram_r(ctx, 620, FEET + 10, 0.76, t, pose="bless", flip=True, a=m)
        flash(ctx, clamp((t - b["r"]) / 0.6), dur=1.0)
        _contact_shadow(ctx, 300, FEET, rx=95, a=0.5)
        ramu(ctx, 300, FEET + 10, 0.74, t, pose="namaste" if m > 0.3 else "stand", mood="calm")
        sparkle_burst(ctx, 620, 600, m, n=18, r=300)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"j": self.cue("JAI", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["j"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _village_night_bg(ctx, t)
        dawn_wash(ctx, 1.0, GOLD_A, 0.22)
        _rim_edge(ctx, 540, 720, 380, GOLD_A, 0.45)
        _contact_shadow(ctx, 540, FEET, rx=110, a=0.42)
        z = 1.0 + 0.08 * ease_in_out(clamp(t / max(d, 0.1)))
        ctx.save()
        ctx.translate(540, FEET)
        ctx.scale(z, z)
        ctx.translate(-540, -FEET)
        shri_ram_r(ctx, 540, FEET + 10, 0.80, t, pose="bless")
        ctx.restore()
        ramu(ctx, 200, FEET + 10, 0.66, t, pose="namaste", mood="calm")
        sparkle_burst(ctx, 540, 520, clamp((t - b["j"]) / 0.7), n=14, r=260)
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Hook, Roti, Sadhu, Daan, Darshan, Loop]
SCENE_CLASSES = {"hook": Hook, "roti": Roti, "sadhu": Sadhu, "daan": Daan, "darshan": Darshan, "loop": Loop}

UPLOAD = {
    "titles": [
        "Bhookhe Sadhu Ko Bhog Ki Roti De Di... Phir Ram Ji Saamne The #shorts",
        "Ram Ji Ki Pariksha: Bhog Bada Ya Bhookhe Ki Seva? #shorts",
        "Ramu Ne Bhog Ki Roti Sadhu Ko Kyun Di? Ram Ji Ki Sachchi Pariksha #shorts",
    ],
    "thumb_text": "BHOG YA SEVA?",
    "queries": ["ram ji ki pariksha", "ram bhakt kahani", "bhookha sadhu ram ji"],
    "description": (
        "Din bhar bhookhe Ramu ne Ram ji ke bhog ke liye do roti banayi. Thaali uthayi to darwaze par ek bhookha "
        "sadhu khada tha. Ramu ne bhog ki roti sadhu ko de di... aur pehla kaur khate hi saamne Ram ji muskura rahe "
        "the. 'Atithi devo bhava' - bhookhe ki seva bhi Bhagwan ki pooja hai.\n\n"
        "Kalpanik prerak katha (fictional inspirational story).\n\n"
        "Aap kya maante ho: bhog pehle ya bhookhe ki seva? Comment mein batao.\n\n"
        "#Shorts #JaiShriRam #RamBhakt #DivyaRahasya #Bhakti"
    ),
    "tags": [
        "ram ji ki pariksha", "ram bhakt kahani", "jai shri ram", "bhakti kahani", "prerak katha",
        "atithi devo bhava", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#JaiShriRam", "#DivyaRahasya"],
    "pinned_comment": (
        "Sachchi baat batao: tum Ramu ki jagah hote to bhog ki roti bachate ya bhookhe sadhu ko de dete? "
        "Bhog pehle ya seva pehle? Comment mein likho, aur 'Jai Shri Ram' likhna mat bhoolna 🙏"
    ),
}


def thumbnail(ctx):
    _village_night_bg(ctx, 0.5)
    dawn_wash(ctx, 1.0, GOLD_A, 0.2)
    glow(ctx, 760, 760, 420, GOLD_A, 0.4)
    shri_ram_r(ctx, 760, FEET + 60, 0.84, 0.5, pose="bless", flip=True)
    ramu(ctx, 300, FEET + 60, 0.84, 0.5, pose="offer", mood="sad", hold=0.6)
    thali(ctx, 300 + 0.84 * 150, FEET + 60 - 0.84 * 560, 0.95, t=0.5, steam=1.0)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("BHOG YA SEVA?", 230, 130, GOLD_A, 18)
    big("RAM JI KI PARIKSHA", 1420, 92, (1, 1, 1), 14)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
