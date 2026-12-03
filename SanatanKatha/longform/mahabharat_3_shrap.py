"""Divya Rahasya long-form (16:9, ~3 min): Mahabharat Ke Wo 3 Shrap Jo Aaj Bhi Sach Ho Rahe Hain!

5 Chapters:
  1. hook        - 3 curses from Mahabharat whose effects are still seen in Kali Yuga
  2. yudhishthir - Shrap #1: Kunti reveals Karna's truth; Yudhishthir's curse
  3. gandhari    - Shrap #2: Gandhari curses Shri Krishna; Yaduvansh & Dwarka under the sea
  4. ashwatthama - Shrap #3: Shri Krishna curses Ashwatthama; eternal wanderer & Asirgarh Shivling
  5. cta         - Which curse shocked you most? Yudhishthir, Gandhari, or Ashwatthama? + Jai Shri Krishna
"""

import math
import cairo

import core.devta as dv
from core.devta import ell, eye, gem, group, ink, limb, sheen, smooth  # noqa: F401
from core.engine import circle, clamp, glow, hexc, lerp, line, rgba, rrect, text  # noqa: F401
from core.longform import H, W
from longform import arjun_rath_katha as ark
from longform.arjun_rath_katha import (
    BLUE_GLOW, C, FIRE_O, FIRE_R, GOLD, GOLD_HI, GROUND, L, R, SAFF, WHITE, line_,
)
from kathas import arjun_rath as ar
from kathas.kanha_aakhri_bus import human_hand

TITLE = "महाभारत के वो 3 श्राप जो आज भी सच हो रहे हैं!"
CHROME = False
MUSIC_STYLE = "tension"
MUSIC_BPM = 82
MUSIC_SEED = 212
MUSIC_LO, MUSIC_HI = 0.07, 0.15
KIKI_TEMPO = 1.0

HOT = {
    "MAHABHARAT": FIRE_O, "3": GOLD_HI, "SHRAP": FIRE_R, "KALYUG": FIRE_O,
    "YUDHISHTHIR": GOLD_HI, "KUNTI": GOLD_HI, "KARNA": SAFF, "GANDHARI": FIRE_O,
    "KRISHNA": BLUE_GLOW, "DWARKA": GOLD_HI, "36": GOLD_HI, "ASHWATTHAMA": FIRE_R,
    "MANI": GOLD_HI, "ASIRGARH": SAFF, "SHIVLING": BLUE_GLOW, "JAI": GOLD_HI,
}


# ============================================================ Realistic 7-head human characters
def _poly_ink(ctx, pts, fill_col, stroke_col=None, w=2.0, k=0.14):
    smooth(ctx, pts, k=k)
    rgba(ctx, fill_col)
    ctx.fill_preserve()
    rgba(ctx, stroke_col or hexc("#1A1210"), 0.55)
    ctx.set_line_width(w)
    ctx.stroke()


def _grad_poly(ctx, pts, top_col, bot_col, x1, y1, x2, y2, k=0.14, sw=2.0):
    smooth(ctx, pts, k=k)
    g = cairo.LinearGradient(x1, y1, x2, y2)
    g.add_color_stop_rgb(0, *top_col)
    g.add_color_stop_rgb(1, *bot_col)
    ctx.set_source(g)
    ctx.fill_preserve()
    rgba(ctx, hexc("#1A1210"), 0.45)
    ctx.set_line_width(sw)
    ctx.stroke()


def _human_eye(ctx, x, y, w, h, iris_col, look=0.0):
    """Realistic almond-shaped human eye (no giant cartoon circles)."""
    ctx.move_to(x - w, y)
    ctx.curve_to(x - w * 0.4, y - h, x + w * 0.4, y - h, x + w, y)
    ctx.curve_to(x + w * 0.4, y + h * 0.75, x - w * 0.4, y + h * 0.75, x - w, y)
    ctx.close_path()
    rgba(ctx, (0.97, 0.96, 0.94))
    ctx.fill_preserve()
    rgba(ctx, hexc("#2A1B16"), 0.85)
    ctx.set_line_width(2.2)
    ctx.stroke()
    ix = x + look * w * 0.25
    circle(ctx, ix, y, h * 0.62, iris_col)
    circle(ctx, ix, y, h * 0.30, hexc("#0D0A09"))
    circle(ctx, ix - 2, y - 2, h * 0.16, WHITE, 0.9)
    ctx.move_to(x - w - 1, y + 1)
    ctx.curve_to(x - w * 0.4, y - h - 1, x + w * 0.4, y - h - 1, x + w + 1, y + 1)
    rgba(ctx, hexc("#140D0B"))
    ctx.set_line_width(3.0)
    ctx.stroke()


def _adult_head(ctx, t, skin, hair_c, mood="calm", blindfold=False, tilak=False, beard=False, iris=None):
    """Realistic adult head (~105 units tall, 1/7th of body) with sculpted jaw, cheekbones, almond eyes."""
    skin_d = hexc("#A87352") if skin[0] > 0.5 else hexc("#26569E")
    _grad_poly(ctx, [(-20, -768), (-16, -716), (16, -716), (20, -768)], skin_d, skin, 0, -768, 0, -716, k=0.1)
    for side in (-1, 1):
        _poly_ink(ctx, [(side * 44, -812), (side * 54, -818), (side * 52, -782), (side * 42, -778)], skin_d, w=1.8)
        circle(ctx, side * 48, -774, 4.5, GOLD)
    _grad_poly(ctx, [
        (-45, -832), (-46, -792), (-30, -756), (0, -744),
        (30, -756), (46, -792), (45, -832), (30, -866), (-30, -866),
    ], skin, skin_d, -20, -860, 35, -750, k=0.14)

    if beard:
        smooth(ctx, [(-42, -794), (-30, -756), (0, -740), (30, -756), (42, -794), (24, -772), (0, -768), (-24, -772)], k=0.14)
        rgba(ctx, hexc("#1E1614"), 0.72)
        ctx.fill()

    _poly_ink(ctx, [
        (-48, -824), (-52, -858), (-24, -882), (8, -886), (42, -868), (50, -830),
        (42, -838), (18, -850), (-14, -848), (-36, -838),
    ], hair_c, w=2.0)

    if blindfold:
        _poly_ink(ctx, [(-48, -822), (48, -822), (48, -796), (-48, -796)], WHITE, w=2.0, k=0.05)
        line(ctx, [(-46, -809), (46, -809)], hexc("#D0CBC0"), 2)
    else:
        ic = iris or hexc("#2B1C14")
        for side in (-1, 1):
            ex, ey = side * 18, -808
            _human_eye(ctx, ex, ey, 11, 5.5, ic)
            if mood == "angry":
                line(ctx, [(ex - 12, ey - 13), (ex + 10, ey - 8)], hair_c, 3.2)
            elif mood == "sad":
                line(ctx, [(ex - 12, ey - 9), (ex + 10, ey - 14)], hair_c, 3.2)
            else:
                line(ctx, [(ex - 12, ey - 11), (ex + 11, ey - 11)], hair_c, 3.0)
    if tilak:
        line(ctx, [(0, -842), (0, -820)], SAFF, 4)
        circle(ctx, 0, -820, 2.8, FIRE_R)
    line(ctx, [(0, -810), (-3, -782), (4, -779)], hexc("#8F5B3D") if skin[0] > 0.5 else hexc("#1E4682"), 2.2)
    if mood == "sad":
        line(ctx, [(-11, -764), (0, -768), (11, -764)], hexc("#7A3430"), 2.8)
    elif mood == "angry":
        line(ctx, [(-12, -765), (0, -763), (12, -765)], hexc("#5E1E1C"), 3.2)
    else:
        smooth(ctx, [(-13, -766), (0, -760), (13, -766)], k=0.2)
        rgba(ctx, hexc("#7A3430"))
        ctx.set_line_width(2.8)
        ctx.stroke()


def _lotus_eye(ctx, x, y, side, look=0.0):
    """Big lotus-shaped eye (kamal nayan): kajal line with a lifted outer wing, lashes, dark iris, two highlights."""
    w, h = 13.5, 8.0
    ix_, iy_ = x - side * w, y + 1.5                       # inner corner (towards the nose)
    ox_, oy_ = x + side * w, y - 3.0                       # outer corner, lifted
    ctx.move_to(ix_, iy_)
    ctx.curve_to(x - side * w * 0.35, y - h * 1.35, x + side * w * 0.55, y - h * 1.25, ox_, oy_)
    ctx.curve_to(x + side * w * 0.4, y + h * 0.85, x - side * w * 0.45, y + h * 0.95, ix_, iy_)
    ctx.close_path()
    path = ctx.copy_path()
    rgba(ctx, (0.98, 0.97, 0.95))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    ix = x + look * w * 0.3
    circle(ctx, ix, y - 1, h * 1.0, hexc("#2A1630"))
    circle(ctx, ix, y - 1, h * 0.55, hexc("#0B0710"))
    circle(ctx, ix - 2.6, y - 3.8, h * 0.28, WHITE, 0.95)
    circle(ctx, ix + 2.4, y + 1.6, h * 0.13, WHITE, 0.8)
    ctx.restore()
    ctx.move_to(ix_, iy_)                                  # kajal on the upper lid + wing
    ctx.curve_to(x - side * w * 0.35, y - h * 1.35, x + side * w * 0.55, y - h * 1.25, ox_, oy_)
    ctx.line_to(ox_ + side * 6, oy_ - 5)
    rgba(ctx, hexc("#0E0A14"))
    ctx.set_line_width(3.4)
    ctx.stroke()
    ctx.move_to(ox_, oy_)                                  # soft lower lid
    ctx.curve_to(x + side * w * 0.4, y + h * 0.85, x - side * w * 0.45, y + h * 0.95, ix_, iy_)
    rgba(ctx, hexc("#0E0A14"), 0.7)
    ctx.set_line_width(1.6)
    ctx.stroke()
    for k in range(3):                                     # lashes at the outer half
        u = 0.55 + 0.18 * k
        lx = lerp(x, ox_, u)
        ly = y - h * (1.05 - 0.5 * u)
        line(ctx, [(lx, ly), (lx + side * 3.5, ly - 4.5)], hexc("#0E0A14"), 1.6)
    ctx.move_to(x - side * w * 0.7, y - h * 1.35)          # eyelid crease
    ctx.curve_to(x - side * w * 0.1, y - h * 2.0, x + side * w * 0.6, y - h * 1.8, x + side * w * 1.05, y - h * 0.9)
    rgba(ctx, hexc("#1E3F7A"), 0.45)
    ctx.set_line_width(1.4)
    ctx.stroke()


def _mor_pankh(ctx, x, y, ang, s=1.0):
    """Mor-pankh: thin quill, feathery green vane, the blue-teal-gold eye."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    line(ctx, [(0, 70), (0, -40)], hexc("#C8B070"), 3)
    for k in range(14):                                    # barbs
        yy = 60 - k * 7
        spread = 10 + 14 * math.sin(math.pi * k / 13)
        for side in (-1, 1):
            line(ctx, [(0, yy), (side * spread, yy - 10)], hexc("#3FAF5A"), 1.6, 0.85)
    g = cairo.RadialGradient(0, -38, 2, 0, -38, 30)
    g.add_color_stop_rgb(0, *hexc("#2BB673"))
    g.add_color_stop_rgb(1, *hexc("#127A4A"))
    ell(ctx, 0, -38, 22, 30)
    ctx.set_source(g)
    ctx.fill()
    ell(ctx, 0, -40, 15, 20)
    rgba(ctx, hexc("#C9A227"))
    ctx.fill()
    ell(ctx, 0, -41, 11, 15)
    rgba(ctx, hexc("#1FA3A0"))
    ctx.fill()
    ell(ctx, 0, -42, 7, 9.5)
    rgba(ctx, hexc("#0F3D9E"))
    ctx.fill()
    ell(ctx, 0, -43, 3.5, 4.5)
    rgba(ctx, hexc("#0A0A2A"))
    ctx.fill()
    ctx.restore()


def _sundar_krishna_head(ctx, t, hair_k, look=0.0):
    """Beautiful Shri Krishna face (user, 3 Dec 2026: 'sundar shakal'): soft oval face with a luminous blue gradient,
    lotus eyes with kajal, gentle arched brows, rosy cheeks, a warm smile, Vaishnav tilak, makara kundal, curled
    side locks, an ornate jewelled mukut and a full mor-pankh. Drawn ~12% larger around the neck."""
    ctx.save()
    ctx.translate(0, -744)
    ctx.scale(1.12, 1.12)
    ctx.translate(0, 744)
    skin_l, skin, skin_d = hexc("#78AEEE"), hexc("#4A86D8"), hexc("#2C5FAE")
    _grad_poly(ctx, [(-18, -772), (-15, -716), (15, -716), (18, -772)], skin_d, skin, 0, -772, 0, -716, k=0.1)
    for side in (-1, 1):                                   # curled side locks falling past the ears
        _poly_ink(ctx, [(side * 38, -852), (side * 58, -826), (side * 60, -790), (side * 68, -752), (side * 60, -708),
                        (side * 46, -716), (side * 48, -756), (side * 44, -800), (side * 34, -830)], hair_k, w=1.4)
        for k in range(3):                                 # soft wave highlights in the locks
            ctx.move_to(side * 50, -800 + 28 * k)
            ctx.curve_to(side * 58, -806 + 28 * k, side * 62, -794 + 28 * k, side * 56, -786 + 28 * k)
            rgba(ctx, hexc("#3A4A80"), 0.6)
            ctx.set_line_width(1.6)
            ctx.stroke()
    for side in (-1, 1):                                   # ears + makara kundal
        _poly_ink(ctx, [(side * 43, -814), (side * 52, -820), (side * 51, -790), (side * 42, -786)], skin_d, w=1.4)
        circle(ctx, side * 49, -780, 5, GOLD_HI)
        smooth(ctx, [(side * 49, -776), (side * 58, -766), (side * 49, -750), (side * 40, -766)], k=0.2)
        ink(ctx, GOLD, 1.6)
        gem(ctx, side * 49, -765, 3.6, FIRE_R)
    smooth(ctx, [(-44, -832), (-46, -800), (-38, -772), (-20, -753), (0, -748), (20, -753), (38, -772), (46, -800),
                 (44, -832), (30, -864), (-30, -864)], k=0.16)                       # soft oval face
    g = cairo.RadialGradient(-12, -818, 6, 0, -804, 66)
    g.add_color_stop_rgb(0, *skin_l)
    g.add_color_stop_rgb(0.6, *skin)
    g.add_color_stop_rgb(1, *skin_d)
    ctx.set_source(g)
    ctx.fill_preserve()
    rgba(ctx, hexc("#1A2E5A"), 0.5)
    ctx.set_line_width(1.8)
    ctx.stroke()
    for side in (-1, 1):                                   # rosy cheeks
        ell(ctx, side * 26, -786, 11, 6.5)
        rgba(ctx, (1.0, 0.5, 0.62), 0.24)
        ctx.fill()
    _poly_ink(ctx, [(-47, -826), (-50, -860), (-26, -886), (0, -890), (26, -886), (50, -860), (47, -826),
                    (36, -844), (18, -858), (0, -850), (-18, -858), (-36, -844)], hair_k, w=1.4)   # parted fringe
    for side in (-1, 1):                                   # gentle arched brows
        ctx.move_to(side * 7, -823)
        ctx.curve_to(side * 13, -831, side * 27, -832, side * 34, -824)
        rgba(ctx, hair_k)
        ctx.set_line_width(2.6)
        ctx.stroke()
        _lotus_eye(ctx, side * 19, -808, side, look)
    ctx.move_to(-1, -800)                                  # small soft nose
    ctx.curve_to(-3, -793, -4, -789, 0, -788)
    ctx.curve_to(2, -788, 3, -789, 4, -790)
    rgba(ctx, skin_d)
    ctx.set_line_width(1.8)
    ctx.stroke()
    ctx.move_to(-13, -780)                                 # warm smile: corners lifted, soft lower lip
    ctx.curve_to(-7, -778, -3, -777, 0, -777)
    ctx.curve_to(3, -777, 7, -778, 13, -780)
    ctx.curve_to(8, -769, -8, -769, -13, -780)
    ctx.close_path()
    rgba(ctx, hexc("#B8364F"))
    ctx.fill()
    ctx.move_to(-9, -775.5)
    ctx.curve_to(-4, -769.5, 4, -769.5, 9, -775.5)
    ctx.close_path()
    rgba(ctx, hexc("#E27A92"))
    ctx.fill()
    for side in (-1, 1):
        ctx.move_to(side * 13, -780)
        ctx.curve_to(side * 15, -781, side * 16, -783, side * 16, -784)
        rgba(ctx, hexc("#2C5FAE"))
        ctx.set_line_width(1.4)
        ctx.stroke()
    ctx.move_to(-5, -858)                                  # Vaishnav urdhva-pundra tilak
    ctx.line_to(-5, -836)
    ctx.curve_to(-5, -830, 5, -830, 5, -836)
    ctx.line_to(5, -858)
    rgba(ctx, (1.0, 0.95, 0.82))
    ctx.set_line_width(2.6)
    ctx.stroke()
    line(ctx, [(0, -855), (0, -838)], FIRE_R, 2.4)
    _mor_pankh(ctx, 34, -985, 0.42, s=1.15)                 # behind the mukut, rising above it
    _grad_poly(ctx, [(-46, -858), (-40, -900), (-24, -918), (-14, -940), (0, -966), (14, -940), (24, -918),
                     (40, -900), (46, -858)], GOLD_HI, GOLD, 0, -966, 0, -858, k=0.06)   # ornate mukut
    rrect(ctx, -48, -868, 96, 15, 5)
    ink(ctx, GOLD_HI, 2)
    for k in range(9):
        circle(ctx, -40 + 10 * k, -860.5, 2.8, WHITE, 0.95)                         # pearl row
    gem(ctx, 0, -912, 8, FIRE_R)
    for side in (-1, 1):
        gem(ctx, side * 24, -896, 5, hexc("#2BB673"))
    circle(ctx, 0, -968, 5, GOLD_HI)
    ctx.restore()


def _anat_arm(ctx, sx, sy, ex, ey, hx, hy, skin, w_top=22, w_mid=17, w_wrist=11, sleeve_col=None):
    """Tapered anatomical arm (bicep -> forearm -> wrist -> articulated hand)."""
    skin_d = hexc("#A87352") if skin[0] > 0.5 else hexc("#26569E")
    for (x1, y1, r1), (x2, y2, r2), col in (
        ((sx, sy, w_top), (ex, ey, w_mid), sleeve_col or skin),
        ((ex, ey, w_mid), (hx, hy, w_wrist), skin),
    ):
        ang = math.atan2(y2 - y1, x2 - x1) + math.pi / 2
        dx1, dy1 = math.cos(ang) * r1, math.sin(ang) * r1
        dx2, dy2 = math.cos(ang) * r2, math.sin(ang) * r2
        _grad_poly(ctx, [(x1 - dx1, y1 - dy1), (x1 + dx1, y1 + dy1), (x2 + dx2, y2 + dy2), (x2 - dx2, y2 - dy2)],
                   col, skin_d, x1, y1, x2, y2, k=0.08, sw=1.8)
    human_hand(ctx, hx, hy, math.atan2(hy - ey, hx - ex) + math.pi / 2, skin, scale=0.68)


def _anat_leg(ctx, hx, hy, kx, ky, ax, ay, skin, pant_col=None):
    """Tapered anatomical leg (thigh -> calf -> ankle -> foot/sandal)."""
    col = pant_col or skin
    col_d = hexc("#9E6846") if pant_col is None else hexc("#2A221E")
    for (x1, y1, r1), (x2, y2, r2) in (((hx, hy, 28), (kx, ky, 20)), ((kx, ky, 20), (ax, ay, 13))):
        ang = math.atan2(y2 - y1, x2 - x1) + math.pi / 2
        dx1, dy1 = math.cos(ang) * r1, math.sin(ang) * r1
        dx2, dy2 = math.cos(ang) * r2, math.sin(ang) * r2
        _grad_poly(ctx, [(x1 - dx1, y1 - dy1), (x1 + dx1, y1 + dy1), (x2 + dx2, y2 + dy2), (x2 - dx2, y2 - dy2)],
                   col, col_d, x1, y1, x2, y2, k=0.08, sw=1.8)
    _poly_ink(ctx, [(ax - 16, ay), (ax + 24, ay - 2), (ax + 28, ay + 12), (ax - 18, ay + 12)], hexc("#4A2E1B"), w=1.8)


def adult_krishna(ctx, x, y, s, t, pose="stand", flip=False, face="sundar"):
    """7-head athletic adult Shri Krishna with flowing hair, jewellery, Kaumodaki gada & Sudarshan Chakra.
    face: "sundar" (default since 3 Dec 2026, lotus eyes + smile) | "classic" (the original stern face)."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        skin = hexc("#3E78CC")
        skin_d = hexc("#26569E")
        hair_k = hexc("#14192E")
        glow(ctx, 0, -560, 260, GOLD_HI, 0.30)

        # Long dark wavy hair flowing behind shoulders
        _grad_poly(ctx, [(-56, -845), (-72, -735), (-78, -625), (-52, -620), (52, -620), (78, -625), (72, -735), (56, -845)],
                   hair_k, hexc("#0A0D1A"), 0, -845, 0, -620, k=0.16)

        for sx in (-32, 32):
            _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14, skin)
            # Golden anklets (nupur)
            rrect(ctx, sx - 14, -30, 28, 10, 4)
            ink(ctx, GOLD_HI, 2)

        _grad_poly(ctx, [(-64, -445), (64, -445), (76, -85), (12, -75), (0, -135), (-12, -75), (-76, -85)],
                   hexc("#FFD54F"), hexc("#E09614"), 0, -445, 0, -75, k=0.1)
        # Golden jeweled kamarband (waist belt)
        rrect(ctx, -64, -456, 128, 22, 6)
        ink(ctx, GOLD_HI, 2.5)
        gem(ctx, 0, -445, 8, FIRE_R)

        # Athletic torso
        _grad_poly(ctx, [(-86, -700), (-36, -724), (36, -724), (86, -700), (58, -445), (-58, -445)],
                   skin, skin_d, -50, -720, 60, -445, k=0.1)
        # Golden royal necklaces (haars) + Vaijayanti mala
        ctx.save()
        rgba(ctx, GOLD_HI)
        ctx.set_line_width(7)
        ctx.arc(0, -722, 48, 0.25, math.pi - 0.25)
        ctx.stroke()
        rgba(ctx, GOLD)
        ctx.set_line_width(6)
        ctx.arc(0, -720, 74, 0.3, math.pi - 0.3)
        ctx.stroke()
        ctx.restore()
        line(ctx, [(-54, -714), (50, -455)], FIRE_O, 12)
        for i, gc in enumerate((GOLD_HI, FIRE_R, hexc("#69F0AE"), WHITE, GOLD_HI)):
            u_m = (i + 1) / 6.0
            gem(ctx, lerp(-50, 46, u_m), lerp(-705, -468, u_m), 5.5, gc)

        Ls, Rs = (-86, -688), (86, -688)
        if pose == "bless":
            _anat_arm(ctx, *Ls, -118, -560, -104, -450, skin)
            _anat_arm(ctx, *Rs, 128, -610, 124, -735, skin)
        elif pose == "command":
            _anat_arm(ctx, *Ls, -118, -560, -104, -450, skin)
            _anat_arm(ctx, *Rs, 152, -695, 224, -715, skin)
        elif pose == "flute":
            _anat_arm(ctx, *Ls, -110, -640, -28, -752, skin)
            _anat_arm(ctx, *Rs, 110, -640, 24, -752, skin)
            line(ctx, [(-75, -764), (115, -748)], hexc("#C89038"), 7)
        else:
            _anat_arm(ctx, *Ls, -114, -565, -102, -455, skin)
            _anat_arm(ctx, *Rs, 114, -565, 102, -455, skin)

        # Golden bajuband (armlets) & wrist kangan
        for bx in (-104, 104):
            rrect(ctx, bx - 14, -635, 28, 10, 4)
            ink(ctx, GOLD_HI, 2)
        if pose not in ("flute",):
            for kx, ky in ((-103, -468), (124, -720) if pose == "bless" else ((214, -712) if pose == "command" else (102, -468))):
                rrect(ctx, kx - 12, ky - 5, 24, 9, 3)
                ink(ctx, GOLD_HI, 2)

        # Divine Weapons: Kaumodaki Gada in left hand + spinning Sudarshan Chakra above right hand
        if pose != "flute":
            # Kaumodaki Gada resting from left hand down to ground
            line(ctx, [(-104, -465), (-118, -170)], GOLD, 10)
            ell(ctx, -120, -135, 26, 38)
            ink(ctx, GOLD_HI, 3)
            gem(ctx, -120, -135, 8, FIRE_R)
            # Spinning Sudarshan Chakra above right hand
            cx_c, cy_c = (132, -792) if pose == "bless" else ((236, -772) if pose == "command" else (128, -515))
            glow(ctx, cx_c, cy_c, 68, GOLD_HI, 0.55)
            ctx.save()
            ctx.translate(cx_c, cy_c)
            ctx.rotate(t * 5.0)
            for bi in range(8):
                ctx.save()
                ctx.rotate(bi * math.pi / 4)
                smooth(ctx, [(22, -6), (38, 0), (22, 6)], k=0.05)
                ink(ctx, GOLD_HI, 1.5)
                ctx.restore()
            circle(ctx, 0, 0, 22, FIRE_O)
            circle(ctx, 0, 0, 12, GOLD_HI)
            ctx.restore()

        if face == "sundar":
            _sundar_krishna_head(ctx, t, hair_k)
            ctx.restore()
            return
        _adult_head(ctx, t, skin, hair_k, mood="calm", tilak=True, iris=hexc("#141C3A"))
        _grad_poly(ctx, [(-44, -858), (-34, -922), (0, -956), (34, -922), (44, -858)], GOLD_HI, GOLD, 0, -956, 0, -858, k=0.08)
        rrect(ctx, -46, -866, 92, 14, 4)
        ink(ctx, GOLD_HI, 2)
        gem(ctx, 0, -904, 8, FIRE_R)
        line(ctx, [(16, -935), (42, -1010)], hexc("#4CAF50"), 4)
        ell(ctx, 44, -1018, 18, 28)
        ink(ctx, hexc("#1B8A5A"), 2)
        ell(ctx, 44, -1020, 10, 16)
        ink(ctx, hexc("#145EA8"), 1.5)
        ctx.restore()
    dv.group(ctx, 1.0, draw)


def queen_char(ctx, x, y, s, t, blindfold=False, pose="stand", flip=False):
    """Realistic 7-head human queen (Kunti / Gandhari) with pleated saree and articulated hands."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        saree = hexc("#6E1E32") if blindfold else hexc("#EDE9DF")
        saree_d = hexc("#42101D") if blindfold else hexc("#C7BFA9")
        trim = GOLD if blindfold else hexc("#B5A98A")
        skin = hexc("#DBA47E")

        for lx in (-28, 28):
            _poly_ink(ctx, [(lx - 14, -12), (lx + 18, -12), (lx + 20, 0), (lx - 14, 0)], hexc("#5A3A22"), w=1.6)
        _grad_poly(ctx, [(-58, -445), (58, -445), (76, -14), (-76, -14)], saree, saree_d, 0, -445, 0, -14, k=0.1)
        for px in (-22, 0, 22):
            line(ctx, [(px, -440), (px * 1.25, -20)], trim, 2.5, 0.55)
        line(ctx, [(-74, -26), (74, -26)], trim, 7)

        _grad_poly(ctx, [(-68, -692), (-32, -714), (32, -714), (68, -692), (54, -445), (-54, -445)],
                   saree, saree_d, -40, -710, 50, -445, k=0.1)
        line(ctx, [(-54, -708), (52, -452)], trim, 12)

        Ls, Rs = (-68, -680), (68, -680)
        if pose == "namaste":
            _anat_arm(ctx, *Ls, -92, -575, -14, -630, skin, w_top=18, w_mid=14, w_wrist=9)
            _anat_arm(ctx, *Rs, 92, -575, 14, -630, skin, w_top=18, w_mid=14, w_wrist=9)
        elif pose == "curse":
            _anat_arm(ctx, *Ls, -135, -670, -210, -692, skin, w_top=18, w_mid=14, w_wrist=9)
            _anat_arm(ctx, *Rs, 96, -565, 86, -455, skin, w_top=18, w_mid=14, w_wrist=9)
        else:
            _anat_arm(ctx, *Ls, -96, -565, -84, -455, skin, w_top=18, w_mid=14, w_wrist=9)
            _anat_arm(ctx, *Rs, 96, -565, 84, -455, skin, w_top=18, w_mid=14, w_wrist=9)

        _adult_head(ctx, t, skin, hexc("#241816"), mood="angry" if pose == "curse" else "sad",
                    blindfold=blindfold, tilak=not blindfold)
        ctx.restore()
    dv.group(ctx, 1.0, draw)


def warrior_char(ctx, x, y, s, t, who="yudhishthir", pose="stand", flip=False):
    """Realistic 7-head human warrior (Yudhishthir or Ashwatthama) with anatomical muscles & clothes."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        yud = who == "yudhishthir"
        robe = hexc("#F2EFE6") if yud else hexc("#5B4035")
        robe_d = hexc("#C8C0AE") if yud else hexc("#382620")
        dhoti = hexc("#E8DEC4") if yud else hexc("#352721")
        dhoti_d = hexc("#BFB393") if yud else hexc("#1E1612")
        skin = hexc("#D69C70")

        for sx in (-34, 34):
            _anat_leg(ctx, sx, -430, sx + (4 if sx > 0 else -4), -230, sx + (6 if sx > 0 else -6), -14, skin)
        _grad_poly(ctx, [(-64, -445), (64, -445), (72, -135), (-72, -135)], dhoti, dhoti_d, 0, -445, 0, -135, k=0.1)
        line(ctx, [(-70, -148), (70, -148)], GOLD if yud else hexc("#7A5A48"), 7)

        _grad_poly(ctx, [(-90, -700), (-38, -726), (38, -726), (90, -700), (62, -445), (-62, -445)],
                   robe, robe_d, -50, -720, 60, -445, k=0.1)
        line(ctx, [(-62, -445), (62, -445)], GOLD if yud else hexc("#6E4E3A"), 12)
        if yud:
            line(ctx, [(-64, -714), (58, -455)], GOLD, 14)
        else:
            line(ctx, [(-62, -714), (58, -455)], hexc("#8E6E52"), 10)
            line(ctx, [(62, -714), (-58, -455)], hexc("#8E6E52"), 10)

        Ls, Rs = (-90, -688), (90, -688)
        if pose == "curse":
            _anat_arm(ctx, *Ls, -155, -678, -230, -702, skin)
            _anat_arm(ctx, *Rs, 118, -565, 102, -455, skin)
        elif pose == "pain":
            _anat_arm(ctx, *Ls, -124, -750, -56, -820, skin)
            _anat_arm(ctx, *Rs, 124, -750, 56, -820, skin)
        else:
            _anat_arm(ctx, *Ls, -118, -565, -102, -455, skin)
            _anat_arm(ctx, *Rs, 118, -565, 102, -455, skin)

        mood = "angry" if (not yud or pose == "curse") else ("sad" if pose == "pain" else "calm")
        _adult_head(ctx, t, skin, hexc("#1B1412"), mood=mood, tilak=yud, beard=not yud)

        if yud:
            _grad_poly(ctx, [(-44, -858), (-34, -922), (0, -956), (34, -922), (44, -858)], GOLD_HI, GOLD, 0, -956, 0, -858, k=0.08)
            gem(ctx, 0, -904, 8, FIRE_R)
        else:
            _poly_ink(ctx, [(-54, -820), (-64, -868), (-26, -894), (26, -894), (64, -868), (54, -820)], hexc("#181210"), w=2.0)
            if pose == "bandage":
                _poly_ink(ctx, [(-48, -852), (48, -852), (48, -830), (-48, -830)], WHITE, w=2.0, k=0.05)
                circle(ctx, 0, -841, 7, FIRE_R)
            else:
                glow(ctx, 0, -842, 36, GOLD_HI, 0.75)
                gem(ctx, 0, -842, 9, GOLD_HI)
        ctx.restore()
    dv.group(ctx, 1.0, draw)


def dwarka_sea_prop(ctx, x, y, s, t):
    """Carved golden Dwarka temple shikharas & arched pillars sinking into ocean waves."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for px, pw, ph in ((-190, 110, 210), (-40, 160, 290), (150, 120, 220)):
        rrect(ctx, px, -ph, pw, ph + 30, 8)
        ink(ctx, hexc("#B5822E"), 3)
        # Carved arch & tiers
        rrect(ctx, px + pw * 0.25, -ph * 0.55, pw * 0.5, ph * 0.45, 16)
        ink(ctx, hexc("#4A2E14"), 2.5)
        for ty in range(1, 4):
            w_t = pw * (1.0 - ty * 0.16)
            rrect(ctx, px + (pw - w_t) / 2, -ph - ty * 26, w_t, 26, 4)
            ink(ctx, GOLD, 2.5)
        circle(ctx, px + pw / 2, -ph - 92, 11, GOLD_HI)
    for wy, col in ((-70, "#103D66"), (-20, "#17548A")):
        pts = [(-320, 40), (-320, wy)]
        for gx in range(-320, 340, 40):
            pts.append((gx, wy + 14 * math.sin(gx * 0.03 + t * 2.5)))
        pts.append((320, 40))
        smooth(ctx, pts, k=0.15)
        rgba(ctx, hexc(col), 0.9)
        ctx.fill()
    ctx.restore()


def shivling_prop(ctx, x, y, s, t):
    """Asirgarh cave stone Shivling with fresh red flower & golden morning sunbeam."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -140, 220, GOLD_HI, 0.35 + 0.08 * math.sin(t * 2))
    rrect(ctx, -110, -45, 220, 45, 14)
    ink(ctx, hexc("#373B44"), 3)
    rrect(ctx, -46, -155, 92, 120, 44)
    ink(ctx, hexc("#252830"), 3)
    # Red flower & kumkum on top
    circle(ctx, 0, -162, 18, FIRE_R)
    circle(ctx, 0, -162, 7, GOLD_HI)
    ctx.restore()


def stage_shrap(ctx, S, bg="dusk", cast=(), fx=(), zoom=None):
    bg_map = "yamuna" if bg == "dawn" else bg
    base_cast = [c for c in cast if c.get("who") not in ("kunti", "gandhari", "yudhishthir", "ashwatthama", "dwarka", "shivling", "krishna", "dkrishna")]
    ark.stage(ctx, S, bg=bg_map, cast=base_cast, fx=fx, zoom=zoom)
    for item in cast:
        who = item.get("who")
        x = item["x"]
        sc_v = item.get("s", 0.86)
        cy = GROUND + item.get("dy", 145)
        if who in ("krishna", "dkrishna"):
            adult_krishna(ctx, x, cy, sc_v, S.T, pose=item.get("pose", "stand"), flip=item.get("flip", False))
        elif who == "kunti":
            queen_char(ctx, x, cy, sc_v, S.T, blindfold=False, pose=item.get("pose", "stand"), flip=item.get("flip", False))
        elif who == "gandhari":
            queen_char(ctx, x, cy, sc_v, S.T, blindfold=True, pose=item.get("pose", "stand"), flip=item.get("flip", False))
        elif who in ("yudhishthir", "ashwatthama"):
            warrior_char(ctx, x, cy, sc_v, S.T, who=who, pose=item.get("pose", "stand"), flip=item.get("flip", False))
        elif who == "dwarka":
            dwarka_sea_prop(ctx, x, GROUND, item.get("s", 1.15), S.T)
        elif who == "shivling":
            shivling_prop(ctx, x, GROUND, item.get("s", 1.25), S.T)


def sc(bg="dusk", cast=(), fx=(), zoom=None):
    return stage_shrap, dict(bg=bg, cast=list(cast), fx=list(fx), zoom=zoom)


def P(who, x, pose="stand", **kw):
    return dict(who=who, x=x, pose=pose, **kw)


# ============================================================ Chapters (~3 min total)
CHAPTERS = [
    {"key": "hook", "title": "MAHABHARAT KE 3 SHRAP", "lines": [
        line_("महाभारत का युद्ध तो हजारों साल पहले खत्म हो गया लेकिन क्या आप जानते हैं कि उस युद्ध में दिए गए तीन ऐसे श्राप हैं जिनका असर आज भी कलयुग में हम अपनी आंखों से देख रहे हैं।",
              "MAHABHARAT KA YUDDH TO HAZARON SAAL PEHLE KHATAM HO GAYA LEKIN 3 SHRAP AAJ BHI KALYUG MEIN SACH HO RAHE HAIN",
              sc("dusk", cast=[C("krishna", 1360, "stand")], fx=[("glow", 1360, 560, 320, GOLD_HI)])),
        line_("इसमें से पहला श्राप तो आज हर घर की कहानी बन चुका है और दूसरे श्राप के सबूत आज भी समुद्र की गहराइयों में दफन हैं।",
              "PEHLA SHRAP AAJ HAR GHAR KI KAHANI HAI AUR DOOSRE SHRAP KE SABOOT SAMUDRA MEIN DAFAN HAIN",
              sc("night", cast=[P("dwarka", 620, s=1.2), C("krishna", 1420, "bless")])),
        line_("और तीसरा श्राप सुनकर तो आपके रोंगटे खड़े हो जाएंगे। आइए जानते हैं महाभारत के उन तीन सबसे रहस्यमयी श्रापों के बारे में।",
              "AUR TEESRA SHRAP SUNKAR AAPKE RONGTE KHADE HO JAYENGE AAIYE JAANTE HAIN TEEN SHRAPON KE BAARE MEIN",
              sc("night", cast=[P("ashwatthama", 640, "bandage"), C("dkrishna", 1360, "bless")], fx=[("glow", 1360, 560, 340, GOLD_HI)])),
    ]},
    {"key": "yudhishthir", "title": "SHRAP 1: YUDHISHTHIR KA SHRAP", "lines": [
        line_("इस लिस्ट में पहला श्राप दिया था स्वयं धर्मराज युधिष्ठिर ने। युद्ध खत्म होने के बाद जब पांडव भाइयों का अंतिम संस्कार कर रहे थे तब माता कुंती ने रोते हुए एक ऐसा राज़ खोला जिससे सबके पैरों तले जमीन खिसक गई।",
              "PEHLA SHRAP YUDHISHTHIR NE DIYA THA JAB MATA KUNTI NE ROTE HUE EK BADA RAAZ KHOLA",
              sc("dusk", cast=[P("kunti", 560, "namaste"), P("yudhishthir", 1040, "stand", flip=True), C("krishna", 1500, "stand")])),
        line_("उन्होंने बताया कि जिसे पांडवों ने अपना सबसे बड़ा दुश्मन समझ कर मारा वो कर्ण उन्हीं का बड़ा भाई था। यह सुनकर युधिष्ठिर को इतना गहरा आघात लगा कि वो खुद को रोक नहीं पाए।",
              "KARNA UNHI KA BADA BHAI THA YEH SUNKAR YUDHISHTHIR KO GEHRA AAGHAT LAGA",
              sc("dusk", cast=[P("yudhishthir", 740, "pain"), C("krishna", 1360, "stand")], zoom=(1.0, 1.15, 740, 560))),
        line_("उन्होंने क्रोध और दुख में समस्त नारी जाति को श्राप दिया कि आज के बाद कोई भी महिला कोई बड़ा रहस्य अपने मन में ज्यादा समय तक छिपा नहीं पाएगी।",
              "UNHONE SHRAP DIYA KI AAJ KE BAAD KOI MAHILA BADA RAHASYA CHHIPA NAHIN PAYEGI",
              sc("night", cast=[P("yudhishthir", 640, "curse"), C("dkrishna", 1360, "bless")], fx=[("glow", 640, 560, 300, FIRE_O)])),
    ]},
    {"key": "gandhari", "title": "SHRAP 2: GANDHARI KA SHRAP", "lines": [
        line_("अब बात करते हैं दूसरे श्राप की जो स्वयं भगवान श्री कृष्ण को मिला था। युद्ध के बाद जब माता गांधारी ने कुरुक्षेत्र की भूमि पर अपने सौ पुत्रों के शव देखे तो वो अपने क्रोध पर काबू नहीं रख पाईं।",
              "DOOSRA SHRAP BHAGWAN SHRI KRISHNA KO MILA THA JAB MATA GANDHARI NE APNE 100 PUTRON KO DEKHA",
              sc("dusk", cast=[P("gandhari", 640, "stand"), C("krishna", 1360, "stand")], fx=[("glow", 1360, 560, 280, BLUE_GLOW)])),
        line_("उन्होंने श्री कृष्ण को इस विनाश का जिम्मेदार मानते हुए श्राप दिया कि आज से छत्तीस साल बाद तुम्हारे यदुवंश का भी आपस में लड़कर अंत हो जाएगा और तुम्हारी सोने की द्वारका समुद्र में डूब जाएगी।",
              "GANDHARI NE SHRAP DIYA KI 36 SAAL BAAD YADUVANSH KA ANT HOGA AUR DWARKA SAMUDRA MEIN DOOB JAYEGI",
              sc("dusk", cast=[P("gandhari", 580, "curse"), C("krishna", 1360, "namaste")], fx=[("glow", 580, 540, 320, FIRE_R)])),
        line_("श्री कृष्ण ने मुस्कुराते हुए इस श्राप को स्वीकार किया और छत्तीस साल बाद ठीक वैसा ही हुआ। आज भी गुजरात के समुद्र की गहराइयों में मिली डूबी हुई द्वारका नगरी इस श्राप का जीता जागता सबूत है।",
              "SHRI KRISHNA NE SHRAP SWEEKAR KIYA AUR AAJ BHI SAMUDRA MEIN DOOBI DWARKA ISKA SABOOT HAI",
              sc("night", cast=[P("dwarka", 680, s=1.3), C("dkrishna", 1420, "bless")], fx=[("glow", 1420, 560, 340, GOLD_HI)])),
    ]},
    {"key": "ashwatthama", "title": "SHRAP 3: ASHWATTHAMA KA SHRAP", "lines": [
        line_("लेकिन अब जो तीसरा श्राप आप सुनने जा रहे हैं वो महाभारत का सबसे भयानक श्राप है। जब गुरु द्रोणाचार्य के पुत्र अश्वत्थामा ने सोते हुए पांडव पुत्रों की हत्या की और उत्तरा के गर्भ पर ब्रह्मास्त्र चलाया तब श्री कृष्ण का क्रोध सीमा पार कर गया।",
              "JAB ASHWATTHAMA NE BRAHMASTRA CHALAYA TAB SHRI KRISHNA KA KRODH SEEMA PAAR KAR GAYA",
              sc("night", cast=[P("ashwatthama", 580, "stand"), C("krishna", 1360, "command")], fx=[("glow", 1360, 540, 380, FIRE_O)])),
        line_("श्री कृष्ण ने अश्वत्थामा के माथे से उसकी दिव्य मणि निकाल ली और उसे श्राप दिया कि तू कलयुग के अंत तक इस धरती पर अकेला भटकता रहेगा और मृत्यु के लिए तरसेगा पर तुझे मौत नहीं आएगी।",
              "SHRI KRISHNA NE MANI NIKAL KAR SHRAP DIYA KI TU KALYUG KE ANT TAK BHATAKTA RAHEGA",
              sc("night", cast=[C("krishna", 580, "command"), P("ashwatthama", 1320, "pain", flip=True)], fx=[("glow", 580, 540, 360, GOLD_HI)])),
        line_("आज भी मध्य प्रदेश के घने जंगलों में बने असीरगढ़ किले के आसपास अश्वत्थामा के दिखने के दावे किए जाते हैं जहां हर सुबह एक गुप्त शिवलिंग पर ताजा फूल चढ़ा हुआ मिलता है।",
              "AAJ BHI ASIRGARH KILE KE SHIVLING PAR HAR SUBAH TAAZA PHOOL CHADHA HUA MILTA HAI",
              sc("dawn", cast=[P("shivling", 580, s=1.25), P("ashwatthama", 1080, "bandage", flip=True), C("dkrishna", 1520, "bless")], fx=[("flowers",)])),
    ]},
    {"key": "cta", "title": "COMMENT JAI SHRI KRISHNA", "lines": [
        line_("तो दोस्तों ये थे महाभारत के वो तीन श्राप जिनका प्रभाव आज भी कलयुग में माना जाता है। आपको इनमें से कौनसा श्राप सबसे ज्यादा चौंकाने वाला लगा।",
              "AAPKO INMEIN SE KAUNSA SHRAP SABSE ZYADA CHONKANE WALA LAGA COMMENT KAREIN",
              sc("cosmos", cast=[C("dkrishna", 960, "bless", s=0.92)], fx=[("cosmic", 960, 580), ("flowers",)])),
        line_("नीचे कमेंट करके जरूर बताएं और अगर आप भी सनातन धर्म के इन दिव्य रहस्यों पर विश्वास करते हैं तो वीडियो को लाइक करके कमेंट में जय श्री कृष्ण जरूर लिखें।",
              "VIDEO KO LIKE KARKE COMMENT MEIN JAI SHRI KRISHNA ZAROOR LIKHEIN",
              sc("cosmos", cast=[C("dkrishna", 960, "flute", s=0.92)], fx=[("cosmic", 960, 580), ("flowers",)])),
    ]},
]

SOURCES = [
    "Mahabharata, Shanti Parva / Stri Parva: Kunti reveals Karna's birth secret and Yudhishthira's curse.",
    "Mahabharata, Stri Parva & Mausala Parva: Gandhari's curse to Shri Krishna (36 years) and submergence of Dwarka.",
    "Mahabharata, Sauptika Parva: Shri Krishna takes Ashwatthama's forehead gem (mani) and curses him to wander.",
    "Popular Sanatan folklore: Asirgarh Fort Shivling legend in Madhya Pradesh.",
]

UPLOAD = {
    "title": "महाभारत के वो 3 श्राप जो आज भी सच हो रहे हैं! | Mahabharat 3 Curses",
    "description": """
Mahabharat ka yuddh hazaron saal pehle khatam ho gaya, lekin kya aap jaante hain us yuddh mein diye gaye 3 aise shrap hain jinka asar aaj bhi Kalyug mein maana jata hai?

Is video mein dekhiye:
0:00 Hook: Mahabharat Ke 3 Rahasyamayi Shrap
0:22 Shrap #1: Yudhishthir Ka Shrap (Karna ka raaz)
1:10 Shrap #2: Gandhari Ka Shri Krishna Ko Shrap (Doobi Dwarka)
1:58 Shrap #3: Shri Krishna Ka Ashwatthama Ko Shrap (Asirgarh Shivling)
2:50 Aapka favourite kaunsa tha?

Video ko like karein aur comment mein JAI SHRI KRISHNA zaroor likhein!
""",
    "hashtags": "#Mahabharat #ShriKrishna #Ashwatthama #DivyaRahasya #SanatanDharm",
    "tags": [
        "mahabharat ke 3 shrap", "ashwatthama story", "gandhari curse krishna", "yudhishthir curse",
        "dwarka underwater", "asirgarh fort shivling", "divya rahasya", "mahabharat hindi",
    ],
    "pinned": "Aapko inmein se kaunsa shrap sabse zyada chonkane wala laga — Yudhishthir ka, Gandhari ka, ya Ashwatthama ka? Comment mein batayein aur JAI SHRI KRISHNA zaroor likhein! 🙏",
}


def thumbnail(ctx):
    T = 1.5
    ark.bg_dusk(ctx, T)
    rgba(ctx, (0.18, 0.02, 0.02), 0.35)
    ctx.paint()
    adult_krishna(ctx, 380, GROUND + 185, 0.88, T, pose="command")
    warrior_char(ctx, 1460, GROUND + 185, 0.88, T, who="ashwatthama", pose="pain", flip=True)
    dwarka_sea_prop(ctx, 920, GROUND + 20, 0.92, T)
