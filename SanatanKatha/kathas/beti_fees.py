"""Beti Ki Fees (Karm Aur Kripa): a school notice says the daughter's fees must be paid by 12 o'clock or she cannot
sit the exam; her labourer father begs everyone for a loan and every door shuts; crying, he reaches Kanha ji's
mandir and says "beti meri nahi aapki hai"; outside, a little boy says "chacha, your envelope fell" - inside is the
full fee; he turns back and the boy is gone, only a mor-pankh lies on the step (~30 s, 11 scenes).
Kalpanik prerak katha.

Usage (from SanatanKatha/):
  python make.py beti_fees --preview
  python make.py beti_fees --kiki-split --check-voice
  python make.py beti_fees --engine files
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core import engine, katha, upload_kit  # noqa: F401
from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import smooth, ink, ell, limb, eye, shade  # noqa: F401

from kathas.daadi_morpankh import room_bg, home_altar, kanha_light, relatives, bell, GOLDEN, FEET
from kathas.daadi_morpankh import temple_bg as dusk_temple
from kathas.eklavya_krishna import sparkle_burst
from kathas.kanha_chai import morpankh
from kathas.maa_kangan import flute_notes
from longform.rickshaw_bharosa import shambhu, gudiya

TOPIC = "KARM AUR KRIPA BETI KI FEES BARAH BAJE MAZDOOR PITA LIFAFA BAL KANHA MORPANKH"
OUTPUTS = {"edge": "beti_fees_short.mp4"}
MUSIC_STYLE = "ambient"   # devotional; hanuman_cycle ambient 86, kanha_chai pulse 92
MUSIC_BPM = 80            # >= 6 BPM away from 86
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35           # natural breaths (user, 25 Nov)
MAX_GAP = 0.45
SCENE_WHOOSH = False
SFX_SCALE = 0.5

PS = 0.74                 # father (Shambhu rig = labourer, red gamchha)
GS = 0.62                 # daughter (school uniform)
KS = 0.72                 # little boy (Kanha in disguise)
KID_SKIN = hexc("#8E6650")
KID_KURTA = hexc("#F7C531")
RED = hexc("#D8283A")
SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - no scripture or real-event claim; labelled in the description.",
    "Bal Krishna signs (yellow pitambar, bansuri, mor-pankh) follow common bhakti iconography.",
]


# =============================================================================
# Camera
# =============================================================================
def cam_begin(ctx, cx, cy, zoom, tx=W / 2, ty=H * 0.55):
    ctx.save()
    ctx.translate(tx, ty)
    ctx.scale(zoom, zoom)
    ctx.translate(-cx, -cy)


def cam_end(ctx):
    ctx.restore()


# =============================================================================
# Props
# =============================================================================
NOTE_COLS = ("#B8B4A0", "#E8B048", "#B8A0D8", "#B8B4A0", "#E8B048")


def cash(ctx, x, y, ang, s=1.0, col="#B8B4A0", a=1.0):
    """One rupee note (no text): coloured paper, portrait circle, thread line."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    rrect(ctx, -60, -28, 120, 56, 5)
    rgba(ctx, hexc(col), a)
    ctx.fill_preserve()
    rgba(ctx, shade(hexc(col), 0.6), a)
    ctx.set_line_width(2.5)
    ctx.stroke()
    circle(ctx, 24, 0, 15, shade(hexc(col), 0.78), a)
    line(ctx, [(-8, -28), (-8, 28)], shade(hexc(col), 0.55), 3, 0.7 * a)
    ctx.restore()


def lifafa(ctx, x, y, s=1.0, open_=0.0, notes=0.0, glow_a=0.0, a=1.0):
    """Brown envelope; open_ lifts the flap, notes fans the cash out of it."""
    if glow_a > 0:
        glow(ctx, x, y - 40 * s, 190 * s, GOLDEN, 0.6 * glow_a)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(5):
        if notes <= 0:
            break
        u = clamp(notes * 1.4 - k * 0.1)
        cash(ctx, -40 + 20 * k, -10 - 70 * u, (-0.5 + 0.25 * k) * u, 0.85, NOTE_COLS[k], a)
    rrect(ctx, -70, -44, 140, 88, 6)
    rgba(ctx, hexc("#C89A5A"), a)
    ctx.fill_preserve()
    rgba(ctx, hexc("#7A5428"), a)
    ctx.set_line_width(3)
    ctx.stroke()
    fy = lerp(4, -96, open_)
    ctx.move_to(-70, -44)
    ctx.line_to(0, fy)
    ctx.line_to(70, -44)
    ctx.close_path()
    rgba(ctx, hexc("#B88A4A"), a)
    ctx.fill_preserve()
    rgba(ctx, hexc("#7A5428"), a)
    ctx.stroke()
    ctx.restore()


def notice(ctx, x, y, ang, s=1.0, stamp=1.0):
    """School notice: white sheet, ruled lines, a red round stamp (no letters)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    rrect(ctx, -70, -95, 140, 190, 4)
    ink(ctx, hexc("#FAF8F2"), 3)
    for k in range(7):
        line(ctx, [(-50, -64 + 20 * k), (50 - 30 * (k == 6), -64 + 20 * k)], hexc("#7A8AA8"), 3, 0.8)
    if stamp > 0:
        glow(ctx, 28, 62, 50, RED, 0.5 * stamp)
        ctx.arc(28, 62, 22, 0, math.tau)
        rgba(ctx, RED, stamp)
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.restore()


def wall_clock(ctx, x, y, t, minute=0.0, alarm=0.0, r=70):
    """Round wall clock close to twelve: hour hand near 11-12, minute hand at `minute` (0-60)."""
    if alarm > 0:
        glow(ctx, x, y, r * 2.2, RED, 0.45 * alarm * (0.6 + 0.4 * math.sin(t * 12)))
    circle(ctx, x, y, r + 10, hexc("#5A3A22"))
    circle(ctx, x, y, r, hexc("#F6F2E6"))
    for k in range(12):
        ang = k / 12 * math.tau
        line(ctx, [(x + (r - 12) * math.sin(ang), y - (r - 12) * math.cos(ang)),
                   (x + (r - 4) * math.sin(ang), y - (r - 4) * math.cos(ang))], hexc("#3A2A1A"), 4)
    ha = (11 + minute / 60) / 12 * math.tau
    ma = minute / 60 * math.tau
    line(ctx, [(x, y), (x + r * 0.5 * math.sin(ha), y - r * 0.5 * math.cos(ha))], hexc("#2A1A10"), 8)
    line(ctx, [(x, y), (x + r * 0.8 * math.sin(ma), y - r * 0.8 * math.cos(ma))], hexc("#2A1A10"), 5)
    circle(ctx, x, y, 7, RED)


def medals(ctx, x, y, t):
    """Topper daughter's wall: two framed certificates and a hanging gold medal."""
    for k, (dx, dy) in enumerate(((0, 0), (150, 30))):
        rrect(ctx, x + dx - 55, y + dy - 70, 110, 140, 4)
        ink(ctx, hexc("#F4EEDC"), 6)
        rrect(ctx, x + dx - 55, y + dy - 70, 110, 140, 4)
        rgba(ctx, hexc("#7A4A1E"))
        ctx.set_line_width(8)
        ctx.stroke()
        circle(ctx, x + dx, y + dy + 20, 22, GOLD)
        for j in range(3):
            line(ctx, [(x + dx - 34, y + dy - 44 + 14 * j), (x + dx + 34, y + dy - 44 + 14 * j)],
                 hexc("#8A7A60"), 3, 0.7)
    mx, my = x + 75, y + 150
    line(ctx, [(mx - 20, my - 60), (mx, my), (mx + 20, my - 60)], RED, 6)
    glow(ctx, mx, my + 20, 50, GOLD_HI, 0.35 + 0.1 * math.sin(t * 3))
    circle(ctx, mx, my + 20, 22, GOLD)
    circle(ctx, mx, my + 20, 12, GOLD_HI)


def school_bag(ctx, x, y):
    rrect(ctx, x - 60, y - 120, 120, 120, 18)
    ink(ctx, hexc("#C8322A"), 4)
    rrect(ctx, x - 44, y - 70, 88, 44, 8)
    ink(ctx, hexc("#A82A22"), 3)


# =============================================================================
# Places
# =============================================================================
def home_bg(ctx, t, lit=1.0):
    """The family's small room by day: Kanha ji's wall altar with a diya, the topper's medals, a wall clock."""
    room_bg(ctx, t, night=0.0)
    medals(ctx, 600, 470, t)
    home_altar(ctx, 900, 760, t, lit=lit)


def lane_bg(ctx, t):
    """Narrow mohalla lane at noon: house fronts, a wall niche with Kanha ji, dusty road."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#7FB8E8"), (0.3, "#CFE4F2"), (0.5, "#F2D9A8"), (1.0, "#C8A070")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-120, -120, W + 240, H + 240)
    ctx.fill()
    dv.sun_disc(ctx, 880, 210, 60, t, a=0.7, rays=14)
    for i, (x0, w, top, col) in enumerate(((-120, 400, 360, "#D8A878"), (270, 260, 300, "#C88A6A"),
                                           (520, 620, 330, "#E0B888"))):
        ctx.rectangle(x0, top, w, GROUND - top)
        rgba(ctx, hexc(col))
        ctx.fill()
        line(ctx, [(x0, top), (x0 + w, top)], shade(hexc(col), 0.7), 14)
        for j in range(2):
            wx = x0 + 60 + j * (w - 180)
            if 0 < wx < W - 60 and not (650 < wx < 990):
                rrect(ctx, wx, top + 70, 90, 110, 6)
                rgba(ctx, hexc("#4A6A8A"))
                ctx.fill()
                line(ctx, [(wx + 45, top + 70), (wx + 45, top + 180)], hexc("#5A3A22"), 5)
    # Kanha ji niche on the left wall
    rrect(ctx, 50, 560, 180, 230, 80)
    rgba(ctx, hexc("#7A4A2E"))
    ctx.fill()
    home_altar(ctx, 140, 770, t, lit=0.9)
    for k in range(4):                                       # electric wires
        line(ctx, [(-120, 250 + 18 * k), (W + 120, 290 + 10 * k)], hexc("#2A2A2A"), 2, 0.6)
    ctx.rectangle(-120, GROUND - 30, W + 240, H)
    rgba(ctx, hexc("#B8946A"))
    ctx.fill()
    for i in range(14):
        circle(ctx, (rnd(i, 3) * W + t * 20) % W, GROUND + 40 + 300 * rnd(i, 4), 3, hexc("#E8D0A8"), 0.4)


def house_door(ctx, x, open_=1.0, light=True):
    """Doorway light (drawn before the people inside)."""
    rrect(ctx, x - 150, FEET - 700, 300, 700, 6)
    rgba(ctx, hexc("#FFE0A8") if light else hexc("#2A2030"), 0.95)
    ctx.fill()


def door_panel(ctx, x, open_=1.0):
    """Door leaf sliding shut (drawn after the people inside) plus the frame."""
    w = 300 * (1 - open_)
    if w > 2:
        ctx.rectangle(x - 150, FEET - 700, w, 700)
        rgba(ctx, hexc("#7A5034"))
        ctx.fill()
        line(ctx, [(x - 150 + w, FEET - 700), (x - 150 + w, FEET)], hexc("#4A2E1A"), 6)
    rrect(ctx, x - 160, FEET - 710, 320, 720, 6)
    rgba(ctx, hexc("#5A3A22"))
    ctx.set_line_width(18)
    ctx.stroke()


def steps_bg(ctx, t, glow_a=0.0, ring=0.0):
    """Kanha ji's mandir from the road: morning sky, shikhara, glowing sanctum with the murti, wide stone steps."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#4A7AC8"), (0.28, "#9CC4E8"), (0.48, "#FFE0B0"), (0.62, "#F2B878"), (1.0, "#8A5A3A")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-120, -120, W + 240, H + 240)
    ctx.fill()
    dv.sun_disc(ctx, 170, 330, 62, t, a=0.75, rays=14)
    for k in range(3):                                       # soft clouds
        cx = (180 + 360 * k + t * 8) % (W + 300) - 150
        for j in range(3):
            ell(ctx, cx + 60 * j, 200 + 50 * k - 14 * (j == 1), 80, 34)
            rgba(ctx, (1, 1, 1), 0.5)
            ctx.fill()
    smooth(ctx, [(-120, 760), (200, 690), (480, 740), (820, 670), (W + 120, 730), (W + 120, 900), (-120, 900)],
           k=0.3)
    rgba(ctx, hexc("#7A8A6A"), 0.8)
    ctx.fill()
    # Temple body + shikhara
    smooth(ctx, [(380, 610), (400, 440), (470, 330), (540, 230), (610, 330), (680, 440), (700, 610)], k=0.08)
    ink(ctx, hexc("#F0D2A0"), 5)
    for k in range(5):
        line(ctx, [(420 + 12 * k, 430 + 36 * k), (660 - 12 * k, 430 + 36 * k)], hexc("#C89A62"), 4, 0.7)
    line(ctx, [(540, 230), (540, 150)], hexc("#7A4A1E"), 6)
    wave = 7 * math.sin(t * 5)
    smooth(ctx, [(540, 150), (612, 168 + wave), (540, 192)], k=0.2)
    rgba(ctx, SAFF)
    ctx.fill()
    circle(ctx, 540, 228, 14, GOLD)
    rrect(ctx, 250, 600, 580, 340, 8)
    ink(ctx, hexc("#EAC898"), 5)
    for px in (290, 400, 680, 790):                          # pillars
        rrect(ctx, px - 18, 640, 36, 300, 6)
        ink(ctx, hexc("#D8B07A"), 3)
    # Sanctum with Kanha ji's murti
    rrect(ctx, 460, 700, 160, 240, 70)
    rgba(ctx, hexc("#FFD27A"), 0.95)
    ctx.fill()
    glow(ctx, 540, 830, 220 + 60 * glow_a, GOLDEN, 0.45 + 0.4 * glow_a)
    dv.krishna(ctx, 540, 935, 0.22, t, pose="flute", aura=False)
    for k in range(9):                                       # marigold toran
        ang = math.pi * k / 8
        circle(ctx, 540 - 95 * math.cos(ang), 700 + 26 * math.sin(ang), 10,
               hexc("#FF8A1E") if k % 2 else hexc("#FFC21E"))
    bell(ctx, 420, 720, t, ring=ring)
    # Steps
    for k in range(4):
        y0 = 940 + 60 * k
        rrect(ctx, 200 - 70 * k, y0, 680 + 140 * k, 62, 4)
        ink(ctx, shade(hexc("#D8C0A0"), 1 - 0.07 * k), 3)
    for k in range(5):
        dv.diya(ctx, 240 + 150 * k, 940, 0.42, t + k, a=1.0)
    ctx.rectangle(-120, GROUND - 4, W + 240, H)
    rgba(ctx, hexc("#9A7454"))
    ctx.fill()


def sanctum_bg(ctx, t, lit=0.0):
    """Inside the mandir: Kanha ji's murti on a pedestal under a carved arch, diyas and flowers."""
    dusk_temple(ctx, t)
    ctx.rectangle(-120, -120, W + 240, H + 240)
    rgba(ctx, hexc("#2A1414"), 0.55)
    ctx.fill()
    smooth(ctx, [(560, GROUND - 40), (560, 520), (760, 380), (960, 520), (960, GROUND - 40)], k=0.1)
    rgba(ctx, hexc("#6A2A1E"))
    ctx.fill()
    glow(ctx, 760, 700, 300 + 80 * lit, GOLDEN, 0.45 + 0.4 * lit)
    rrect(ctx, 640, 960, 240, 120, 8)                        # pedestal
    ink(ctx, hexc("#E8C49A"), 4)
    dv.krishna(ctx, 760, 965, 0.42, t, pose="flute", aura=False)
    for k in range(9):                                       # garland arc
        ang = math.pi * k / 8
        circle(ctx, 760 - 130 * math.cos(ang), 600 - 60 * math.sin(ang), 11,
               hexc("#FF8A1E") if k % 2 else hexc("#FFC21E"))
    for k in range(3):
        dv.diya(ctx, 660 + 100 * k, 1095, 0.55, t + k, a=1.0)


# =============================================================================
# Little boy = Bal Kanha in disguise (yellow kurta, curls, bansuri tucked in a red sash, tiny tilak)
# =============================================================================
def bal_kanha(ctx, x, y, s, t, pose="stand", flip=False, a=1.0, divine=0.0, envelope=True):
    def draw():
        if divine > 0:
            glow(ctx, x, y - 260 * s, 240 * s, GOLDEN, 0.55 * divine)
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        bob = 3 * math.sin(t * 3)
        for side in (-1, 1):                                 # legs + sandals
            limb(ctx, [(side * 24, -150), (side * 26, -16)], hexc("#F4F0E6"), 34)
            ell(ctx, side * 30, -10, 26, 11)
            ink(ctx, hexc("#6A3A1E"), 2)
        smooth(ctx, [(-62, -330 + bob), (62, -330 + bob), (78, -140), (-78, -140)], k=0.12)   # kurta
        ink(ctx, KID_KURTA, 4)
        line(ctx, [(-74, -200), (74, -200)], RED, 12)        # sash
        line(ctx, [(-44, -232), (52, -168)], hexc("#7A4A1E"), 9)  # bansuri
        for k in range(3):
            circle(ctx, -20 + 22 * k, -216 + 15 * k, 2.6, hexc("#2A1A10"))
        # arms
        limb(ctx, [(-58, -318 + bob), (-84, -250), (-76, -186)], KID_KURTA, 26)
        circle(ctx, -76, -180, 13, KID_SKIN)
        if pose == "hold":
            limb(ctx, [(58, -318 + bob), (120, -322), (172, -360)], KID_KURTA, 26)
            circle(ctx, 176, -362, 13, KID_SKIN)
            if envelope:
                lifafa(ctx, 200, -372, 0.62)
        elif pose == "wave":
            limb(ctx, [(58, -318 + bob), (110, -380), (126, -450 + 8 * math.sin(t * 8))], KID_KURTA, 26)
            circle(ctx, 128, -456 + 8 * math.sin(t * 8), 13, KID_SKIN)
        else:
            limb(ctx, [(58, -318 + bob), (84, -250), (76, -186)], KID_KURTA, 26)
            circle(ctx, 76, -180, 13, KID_SKIN)
        rrect(ctx, -14, -352 + bob, 28, 28, 8)                # neck
        ink(ctx, KID_SKIN, 2)
        hy = -412 + bob
        for side in (-1, 1):
            ell(ctx, side * 60, hy + 4, 11, 16)
            ink(ctx, KID_SKIN, 2)
        ell(ctx, 0, hy, 60, 66)
        ink(ctx, KID_SKIN, 3)
        for k in range(9):                                   # curls
            ang = math.pi * (1.05 + 0.9 * k / 8)
            circle(ctx, 58 * math.cos(ang), hy - 14 + 52 * math.sin(ang), 20, hexc("#16100C"))
        eye(ctx, -22, hy + 4, 11, 13, t, look=(-0.5 if flip else 0.5, 0.0))
        eye(ctx, 22, hy + 4, 11, 13, t, look=(-0.5 if flip else 0.5, 0.0))
        ctx.arc(0, hy + 28, 16, 0.15 * math.pi, 0.85 * math.pi)   # smile
        rgba(ctx, hexc("#6A2A1A"))
        ctx.set_line_width(4)
        ctx.stroke()
        line(ctx, [(-6, hy - 44), (0, hy - 26), (6, hy - 44)], hexc("#F2C23A"), 4)    # tiny tilak
        circle(ctx, 0, hy - 30, 3.5, RED)
        ctx.restore()
    dv.group(ctx, a, draw)


# =============================================================================
# Script v2 (27 Nov, user-pasted review merged): urgency hook, KikiVoice rules - every line action -> "to/ki" -> result, no nukta, no 1-2 word lines,
# the mor-pankh reveal is the last story beat. 10 scenes, ~81 words. A sentence that spans two scenes has no
# purnaviram at the break (hook -> notice, udhar -> munh, daud -> prarthana).
# =============================================================================
SPEC = [
    {"key": "hook", "text": "AAKHIRI NOTICE",
     "visual": "Close-up: daughter in uniform cries, wall clock near 12 glows red, stamped notice; Kanha altar diya",
     "vo": [("low", [("आखिरी नोटिस आया कि", "AAKHIRI NOTICE AAYA KI"),
                     ("बारह बजे तक", "BAARAH BAJE TAK"),
                     ("फीस नहीं भरी", "FEES NAHI BHARI")], 0.0)]},

    {"key": "notice", "text": "PARIKSHA",
     "visual": "Home: daughter hands the stamped notice to her shocked father; Kanha altar on the wall",
     "vo": [("build", [("तो बेटी परीक्षा", "TO BETI PARIKSHA"),
                       ("नहीं दे पाएगी।", "NAHI DE PAAYEGI.")], 0.04)]},

    {"key": "udhar", "text": "HAATH JODE",
     "visual": "Lane at noon: father with folded hands begs at a lit doorway; Kanha niche on the wall",
     "vo": [("tell", [("लाचार पिता ने", "LAACHAAR PITA NE"),
                      ("सबके आगे हाथ जोड़े", "SABKE AAGE HAATH JODE")], 0.0)]},

    {"key": "munh", "text": "SABNE MUNH PHERA",
     "visual": "The people turn their backs, the door slams shut, father wipes his tears",
     "vo": [("tell", [("पर सबने मुंह फेर लिया।", "PAR SABNE MUNH PHER LIYA.")], 0.04)]},

    {"key": "daud", "text": "MANDIR",
     "visual": "Father runs crying to Kanha ji's mandir, the temple bell swings",
     "vo": [("build", [("रोते हुए वो", "ROTE HUE WO"),
                       ("मंदिर पहुंचा", "MANDIR PAHUNCHA")], 0.0)]},

    {"key": "prarthana", "text": "BETI AAPKI HAI",
     "visual": "Inside: father kneels crying before the murti; murti glows and a golden Kanha form appears",
     "vo": [("awe", [("और बोला कान्हा", "AUR BOLA KANHA"),
                     ("बेटी मेरी नहीं", "BETI MERI NAHI"),
                     ("आपकी है।", "AAPKI HAI.")], 0.04)]},

    {"key": "bachha", "text": "EK BACHCHA",
     "visual": "Temple steps: a little boy in yellow runs up holding an envelope, father turns",
     "vo": [("tell", [("बाहर निकलते ही", "BAAHAR NIKALTE HI"),
                      ("एक बच्चा दौड़ा आया", "EK BACHCHA DAUDA AAYA"),
                      ("और बोला चाचा", "AUR BOLA CHACHA"),
                      ("आपका लिफाफा गिर गया।", "AAPKA LIFAFA GIR GAYA.")], 0.04)]},

    {"key": "lifafa", "text": "POORI FEES",
     "visual": "Close-up: the envelope opens, notes fan out in golden light, father's tears",
     "vo": [("awe", [("खोलकर देखा तो उसमें", "KHOLKAR DEKHA TO USMEIN"),
                     ("स्कूल की पूरी फीस थी।", "SCHOOL KI POORI FEES THI.")], 0.04)]},

    {"key": "gayab", "text": "MORPANKH",
     "visual": "Father turns: the boy is gone, golden sparkles, a glowing mor-pankh on the step, flute notes",
     "vo": [("awe", [("पलटकर देखा तो", "PALATKAR DEKHA TO"),
                     ("बच्चा गायब था", "BACHCHA GAAYAB THA"),
                     ("और वहां बस एक मोरपंख", "AUR WAHAN BAS EK MORPANKH"),
                     ("पड़ा था।", "PADA THA.")], 0.04)]},

    {"key": "radhe", "text": "RADHE RADHE",
     "visual": "Golden Kanha ji blesses, father bows, petals; loop into the hook",
     "vo": [("punch", [("जो सच्चे दिल से मानता है", "JO SACHCHE DIL SE MAANTA HAI"),
                       ("वो लिखे राधे राधे।", "WO LIKHE RADHE RADHE.")], 0.0)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KANHA": SAFF, "FEES": GOLD_HI, "BETI": hexc("#9AD0FF"), "BAARAH": hexc("#FF5A5A"),
    "PARIKSHA": hexc("#FF5A5A"), "NAHI": hexc("#FF5A5A"), "UDHAAR": GOLD_HI, "PHER": hexc("#FF5A5A"),
    "MANDIR": SAFF, "AAPKI": GOLD_HI, "BACHCHA": KID_KURTA, "LIFAFA": GOLD_HI, "POORI": hexc("#9BE07A"),
    "GAAYAB": GOLD_HI, "MORPANKH": hexc("#5AD0A0"), "RADHE": SAFF, "AAKHIRI": hexc("#FF5A5A"),
    "LAACHAAR": GOLD_HI, "HAATH": GOLD_HI, "SACHCHE": GOLD_HI, "SCHOOL": GOLD_HI,
})


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def events(self, d):
        return [(0.05, "tick"), (min(1.0, d * 0.4), "tock"), (min(1.8, d * 0.7), "tick")]

    def draw(self, ctx, t, d):
        cam_begin(ctx, 680, FEET - 420, 1.3 + 0.06 * clamp(t / max(d, 0.1)), W / 2, H * 0.5)
        home_bg(ctx, t, lit=0.8)
        wall_clock(ctx, 400, 560, t, minute=lerp(48, 56, clamp(t / max(d, 0.1))), alarm=1.0, r=90)
        gudiya(ctx, 700, FEET, GS, t, pose="cry", mood="cry", uniform=True)
        notice(ctx, 560, FEET - 130, 0.4, 0.8, stamp=1.0)
        cam_end(ctx)


class Notice(Cued):
    def beats(self, d):
        return {"baarah": self.cue("PARIKSHA", d * 0.3)}

    def events(self, d):
        return [(0.15, "pick"), (self.beats(d)["baarah"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        give = ease_out_cubic(clamp(t / 0.9))
        zp = ease_out_cubic(clamp((t - b["baarah"]) / 0.8))
        z = lerp(1.0, 1.35, zp)
        cam_begin(ctx, lerp(W / 2, 580, zp), lerp(H * 0.5, FEET - 380, zp), z, W / 2, H * 0.5)
        home_bg(ctx, t)
        school_bag(ctx, 980, FEET)
        shambhu(ctx, 290, FEET, PS, t, pose="stand", mood="shock" if t > b["baarah"] else "neutral",
                look=(0.8, 0.1))
        gx = lerp(900, 760, give)
        gudiya(ctx, gx, FEET, GS, t, pose="talk", mood="sad", look=(-0.8, 0.0), flip=True, uniform=True)
        notice(ctx, gx - 220 * GS - 10, FEET - 540 * GS + 20, -0.15, 0.9,
               stamp=0.4 + 0.6 * clamp((t - b["baarah"]) / 0.4))
        cam_end(ctx)


class Udhar(Cued):
    def events(self, d):
        return [(0.2, "soft_thud")]

    def draw(self, ctx, t, d):
        lane_bg(ctx, t)
        house_door(ctx, 820)
        relatives(ctx, 760, 2, t, laugh=0.0)
        door_panel(ctx, 820, 1.0)
        step = ease_out_cubic(clamp(t / 0.8))
        shambhu(ctx, lerp(300, 420, step), FEET, PS, t, pose="namaste", mood="sad", look=(1.0, 0.0))


class Munh(Cued):
    def beats(self, d):
        return {"pher": self.cue("PHER", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["pher"] + 0.25, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        shut = ease_out_cubic(clamp((t - b["pher"]) / 0.35))
        shk = 8 * math.exp(-max(0.0, t - b["pher"] - 0.3) * 6) if t > b["pher"] + 0.3 else 0
        cam_begin(ctx, 640 + shk * math.sin(t * 60), FEET - 360, 1.18, W / 2, H * 0.53)
        lane_bg(ctx, t)
        house_door(ctx, 820)
        relatives(ctx, 760, 2, t, laugh=0.0, a=1.0 - 0.5 * shut)
        door_panel(ctx, 820, 1.0 - shut)
        shambhu(ctx, 430, FEET, PS, t, pose="namaste" if shut < 0.5 else "wipe",
                mood="sad" if shut < 0.5 else "cry", look=(1.0, 0.1) if shut < 0.5 else (-0.4, 0.3))
        cam_end(ctx)


class Daud(Cued):
    def beats(self, d):
        return {"pahuncha": self.cue("PAHUNCHA", d * 0.6)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["pahuncha"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_out_cubic(clamp(t / max(b["pahuncha"] + 0.2, 0.3)))
        steps_bg(ctx, t, glow_a=0.3, ring=1.0 if t > b["pahuncha"] else 0.0)
        shambhu(ctx, lerp(-120, 360, u), FEET, PS, t, pose="run" if u < 0.97 else "namaste", mood="cry",
                look=(0.8, -0.3))


class Prarthana(Cued):
    def beats(self, d):
        return {"aapki": self.cue("AAPKI", d * 0.75)}

    def events(self, d):
        return [(0.1, "ghanti"), (self.beats(d)["aapki"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        lit = ease_out_cubic(clamp((t - b["aapki"]) / 0.6))
        cam_begin(ctx, 600, FEET - 330, 1.1 + 0.06 * clamp(t / max(d, 0.1)), W / 2, H * 0.53)
        sanctum_bg(ctx, t, lit=lit)
        kanha_light(ctx, 520, 0.66, t, a=0.12 + 0.4 * lit, pose="bless")
        shambhu(ctx, 400, FEET, PS, t, pose="kneelcry" if t < b["aapki"] else "kneel", mood="cry",
                look=(0.9, -0.4))
        cam_end(ctx)


class Bachha(Cued):
    def beats(self, d):
        return {"lifafa": self.cue("LIFAFA", d * 0.65), "bachcha": self.cue("BACHCHA", d * 0.3)}

    def events(self, d):
        b = self.beats(d)
        return [(b["bachcha"], "pop"), (b["lifafa"], "pick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        enter = ease_out_cubic(clamp((t - b["bachcha"] + 0.5) / 0.9))
        steps_bg(ctx, t, glow_a=0.35)
        turned = t > b["bachcha"]
        shambhu(ctx, 290, FEET, PS, t, pose="stand", mood="sad" if not turned else "shock",
                look=(-0.6, 0.3) if not turned else (1.0, 0.1))
        bal_kanha(ctx, lerp(1100, 780, enter), FEET, KS, t, pose="hold" if t > b["lifafa"] - 0.3 else "wave",
                  flip=True, a=1.0, divine=0.15)


class Lifafa(Cued):
    def beats(self, d):
        return {"khola": self.cue("KHOLKAR", 0.2), "poori": self.cue("POORI", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["khola"] + 0.2, "pick"), (self.beats(d)["poori"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        op = ease_out_cubic(clamp((t - b["khola"]) / 0.5))
        notes = ease_out_back(clamp((t - b["poori"]) / 0.6))
        cam_begin(ctx, 420, FEET - 420, 1.55, W / 2, H * 0.52)
        steps_bg(ctx, t, glow_a=0.5)
        shambhu(ctx, 420, FEET, PS, t, pose="count" if notes > 0.2 else "stand",
                mood="shock" if notes < 0.5 else "cry", look=(0.0, 0.5))
        lifafa(ctx, 420, FEET - 300, 1.5, open_=op, notes=notes, glow_a=notes)
        if notes > 0:
            sparkle_burst(ctx, 420, FEET - 380, clamp((t - b["poori"]) / 0.6), c=GOLDEN, n=14, r=150)
        cam_end(ctx)


class Gayab(Cued):
    def beats(self, d):
        return {"gaayab": self.cue("GAAYAB", d * 0.35), "pankh": self.cue("MORPANKH", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh"), (b["gaayab"], "shimmer"), (b["pankh"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        gone = ease_out_cubic(clamp((t - b["gaayab"] + 0.2) / 0.5))
        rev = ease_out_cubic(clamp((t - b["pankh"] + 0.1) / 0.7))
        steps_bg(ctx, t, glow_a=0.4 + 0.5 * rev)
        kanha_light(ctx, 780, 0.74, t, a=0.85 * rev, pose="flute")
        if gone < 1:
            bal_kanha(ctx, 780, FEET, KS, t, pose="stand", flip=True, a=1.0 - gone, divine=0.8)
        if gone > 0:
            sparkle_burst(ctx, 780, FEET - 220, clamp((t - b["gaayab"]) / 0.8), c=GOLDEN, n=16, r=180)
        if rev > 0:
            glow(ctx, 760, FEET - 20, 120, GOLDEN, 0.8 * rev)
            dv.group(ctx, rev, lambda: morpankh(ctx, 740, FEET - 18, 2.6, -1.35, t))
        if rev > 0:
            flute_notes(ctx, 700, FEET - 520, t, a=rev)
        shambhu(ctx, 300, FEET, PS, t, pose="count" if rev < 0.5 else "namaste", mood="shock",
                look=(1.0, 0.0))


class Radhe(Cued):
    def events(self, d):
        return [(0.1, "ghanti")]

    def draw(self, ctx, t, d):
        rise = ease_out_cubic(clamp(t / 0.8))
        steps_bg(ctx, t, glow_a=0.9)
        kanha_light(ctx, 770, 0.76, t, a=0.95 * rise, pose="bless")
        dv.petals(ctx, t, n=24, seed=17, a=0.85)
        shambhu(ctx, 300, FEET, PS, t, pose="namaste", mood="smile", look=(0.9, -0.4))
        glow(ctx, 300, FEET - 360, 60, GOLDEN, 0.5)
        x = clamp((t - (d - 0.45)) / 0.45)
        if x > 0:
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(x)


SCENE_CLASSES = {"hook": Hook, "notice": Notice, "udhar": Udhar, "munh": Munh, "daud": Daud,
                 "prarthana": Prarthana, "bachha": Bachha, "lifafa": Lifafa, "gayab": Gayab, "radhe": Radhe}

UPLOAD = {
    "titles": [
        "12 Baje Tak Fees Nahi Bhari To... Kanha Khud Bachha Banke Aaye #shorts",
        "Beti Ki Fees Ke Liye Pita Roya... Mandir Ke Bahar Wo Bachha Kaun Tha? #shorts",
        "Sabne Udhaar Dene Se Mana Kiya... Phir Kanha Ne Bhari Beti Ki Fees #shorts",
    ],
    "thumb_text": "KAUN THA?",
    "queries": [
        "krishna ki kahani",
        "kanha ji ka chamatkar",
        "emotional story hindi",
    ],
    "description": """
Barah baje tak fees nahi bhari to beti pariksha nahi de paayegi... Mazdoor pita ne sabse udhaar maanga, par har
darwaza band ho gaya. Rote hue wo Kanha ji ke mandir pahuncha aur bola - beti meri nahi, aapki hai. Bahar nikla to
ek chhota bachha lifafa lekar khada tha... aur phir jo hua, wo aap khud dekhiye. Radhe Radhe.

Kalpanik prerak katha. Mehnat aur imaandari ke saath bharosa kabhi khaali nahi jaata.

Wo bachha kaun tha - khud Kanha ji ya Kanha ji ka bheja koi insaan? Comment mein likhiye.
""",
    "tags": [
        "krishna ki kahani", "kanha ji ka chamatkar", "radhe radhe", "banke bihari", "karm aur kripa",
        "emotional story hindi", "beti ki fees", "pita ki kahani", "divya rahasya", "prerak katha", "shorts",
    ],
    "hashtags": ["#Shorts", "#RadheRadhe", "#KanhaJi"],
    "pinned_comment": "Wo bachha kaun tha - khud Kanha ji, ya Kanha ji ka bheja koi insaan? 🙏 Aap kya maante ho, "
                      "neeche likho. Aur agar aapke ghar mein bhi kisi ki padhai ke liye mushkil chal rahi hai to wo "
                      "bhi likho, hum sab milke Kanha ji se prarthana karenge. Radhe Radhe",
}


def thumbnail(ctx):
    steps_bg(ctx, 0.5, glow_a=0.7)
    kanha_light(ctx, 780, 0.74, 0.5, a=0.85, pose="bless")
    glow(ctx, 600, FEET - 20, 130, GOLDEN, 0.8)
    morpankh(ctx, 600, FEET - 18, 2.8, -1.35, 0.5)
    shambhu(ctx, 290, FEET, PS, 0.5, pose="stand", mood="cry", look=(0.8, -0.3))
    lifafa(ctx, 300, FEET - 250, 1.3, open_=1.0, notes=1.0, glow_a=1.0)
    text(ctx, "BETI KI FEES", 540, 1330, 118, hexc("#FFFFFF"), font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "KAUN DE GAYA?", 540, 1470, 128, SAFF, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
