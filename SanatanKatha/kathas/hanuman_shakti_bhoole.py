"""Hanuman Ji Apni Shaktiyan Kyun Bhoole (~22s, 8 scenes, loop).

  1. hook    - Seashore dusk: Hanuman ji sits with lowered eyes, his own giant golden form fades away behind him
  2. suraj   - Little Hanuman flies through the clouds, both hands stretched to the fruit-red sun
  3. rishi   - Ashram: little Hanuman hops about with a rishi's kamandal; the rishi speaks, the golden light leaves him
  4. sagar   - The vanar sena runs up to the sea and stops, stepping back from the waves
  5. yaad    - Jamvant points at Hanuman ji; on "yaad" the golden light comes back into his chest
  6. badhe   - Low shot: Hanuman ji grows mountain-high above the tiny cheering vanars
  7. paar    - He flies across the ocean, gada in hand, golden Lanka coming closer
  8. loop    - Shri Ram's golden darshan beside Hanuman ji in namaste; cross-fade into Scene 1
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
import core.devta as dv
from core.devta import ell, gem, group, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.ram_bhakt_pariksha import sadhu_r, shri_ram_r
from longform.mahabharat_3_shrap import _anat_arm, _anat_leg, _grad_poly, _human_eye


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "HANUMAN JI APNI SHAKTIYAN KYUN BHOOL GAYE THE"
OUTPUTS = {"edge": "hanuman_shakti_bhoole_short.mp4", "files": "hanuman_shakti_bhoole_short.mp4"}
MUSIC_STYLE = "march"
MUSIC_BPM = 106
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Valmiki Ramayana, Uttara Kanda 36 (the playful child Hanuman troubles the ashrams; the rishis say he will not "
    "know his own strength until someone reminds him of it).",
    "Valmiki Ramayana, Kishkindha Kanda 64-67 (the vanaras lose heart at the shore; Jambavan reminds Hanuman of his "
    "birth, his leap at the sun and his power; Hanuman grows huge).",
    "Valmiki Ramayana, Sundara Kanda 1 (the leap across the ocean to Lanka).",
]

SPEC = [
    {
        "key": "hook", "text": "",
        "visual": "Seashore dusk: Hanuman ji sits with lowered eyes; his own giant golden form fades away behind him",
        "vo": [("build", [("हनुमान जी अपनी शक्तियां,", "HANUMAN JI APNI SHAKTIYAN,"),
                          ("आखिर क्यों भूल गए थे।", "AAKHIR KYUN BHOOL GAYE THE.")], 0.04)],
    },
    {
        "key": "suraj", "text": "",
        "visual": "Little Hanuman flies up through the clouds, both hands stretched to the fruit-red sun",
        "vo": [("tell", [("बचपन में उन्होंने", "BACHPAN MEIN UNHONE"),
                         ("सूरज को फल समझा,", "SURAJ KO PHAL SAMJHA,"),
                         ("तो आसमान में उड़ गए।", "TO AASMAAN MEIN UD GAYE.")], 0.04)],
    },
    {
        "key": "rishi", "text": "",
        "visual": "Ashram: little Hanuman hops with a rishi's kamandal; the rishi speaks, golden light leaves the child",
        "vo": [("low", [("आश्रम में शरारत की,", "ASHRAM MEIN SHARARAT KI,"),
                        ("तो ऋषि बोले", "TO RISHI BOLE"),
                        ("तुम अपनी शक्ति भूल जाओगे।", "TUM APNI SHAKTI BHOOL JAOGE.")], 0.04)],
    },
    {
        "key": "sagar", "text": "",
        "visual": "The vanar sena runs up to the sea and stops, stepping back from the waves",
        "vo": [("low", [("सागर देखकर", "SAGAR DEKHKAR"),
                        ("सारे वानर रुक गए,", "SAARE VANAR RUK GAYE,")], 0.04)],
    },
    {
        "key": "yaad", "text": "",
        "visual": "Jamvant points at Hanuman ji; on 'yaad' the golden light returns into his chest",
        "vo": [("build", [("तो जामवंत ने हनुमान जी को", "TO JAMVANT NE HANUMAN JI KO"),
                          ("याद दिलाया।", "YAAD DILAYA.")], 0.04)],
    },
    {
        "key": "badhe", "text": "",
        "visual": "Low shot: Hanuman ji grows mountain-high above the tiny cheering vanars",
        "vo": [("awe", [("सुनते ही वो", "SUNTE HI WO"),
                        ("पर्वत जैसे बढ़े,", "PARVAT JAISE BADHE,")], 0.04)],
    },
    {
        "key": "paar", "text": "",
        "visual": "Hanuman ji flies across the ocean, gada in hand, golden Lanka coming closer",
        "vo": [("punch", [("और सागर पार कर गए।", "AUR SAGAR PAAR KAR GAYE.")], 0.04)],
    },
    {
        "key": "loop", "text": "",
        "visual": "Shri Ram's golden darshan beside Hanuman ji in namaste; cross-fade into Scene 1",
        "vo": [("awe", [("जय श्री राम बोलो,", "JAI SHRI RAM BOLO,"),
                        ("और सोचो कि", "AUR SOCHO KI")], 0.04)],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "HANUMAN": SAFF, "SHAKTIYAN": GOLD_A, "KYUN": GOLD_A, "BHOOL": hexc("#FF8A80"), "SURAJ": hexc("#FF8A50"),
    "AASMAAN": hexc("#82C4FF"), "SHARARAT": hexc("#69F0AE"), "RISHI": SAFF, "SHAKTI": GOLD_A,
    "SAGAR": hexc("#82C4FF"), "RUK": hexc("#FF8A80"), "JAMVANT": hexc("#E0B080"), "YAAD": GOLD_A,
    "PARVAT": GOLD_A, "BADHE": GOLD_A, "PAAR": hexc("#69F0AE"), "RAM": GOLD_A,
})

SINDOOR = hexc("#F07A34")
SINDOOR_D = hexc("#B0481A")
FUR = hexc("#8A3E14")
MUZZLE = hexc("#FFB27A")
GOLD_L = hexc("#FFE082")
GOLD_D = hexc("#C98A1B")
VANAR_SKINS = ((hexc("#B98A5E"), hexc("#7A5534"), hexc("#5A3A20"), hexc("#E2BC92")),
               (hexc("#A87848"), hexc("#6A4626"), hexc("#4A2E18"), hexc("#D8AE80")),
               (hexc("#C79A6C"), hexc("#86603C"), hexc("#6A4628"), hexc("#EACAA4")))
DHOTIS = (hexc("#2E7D6B"), hexc("#8E3B5E"), hexc("#3B5E9E"))


# =============================================================================
# Characters (7-head proportions, same scale as the channel's adult rigs)
# =============================================================================
def gada_prop(ctx, hx, hy, ang=0.0, s=1.0):
    """Golden gada gripped at (hx, hy); ang 0 = head straight up."""
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(ang)
    ctx.scale(s, s)
    line(ctx, [(0, 70), (0, -150)], GOLD_D, 17)
    line(ctx, [(-2, 68), (-2, -150)], GOLD_L, 7)
    circle(ctx, 0, 76, 12, GOLD_A)
    ell(ctx, 0, -205, 50, 58)
    g = cairo.RadialGradient(-16, -226, 6, 0, -205, 62)
    g.add_color_stop_rgb(0, *hexc("#FFF3C4"))
    g.add_color_stop_rgb(0.5, *GOLD_A)
    g.add_color_stop_rgb(1, *GOLD_D)
    ctx.set_source(g)
    ctx.fill_preserve()
    rgba(ctx, hexc("#5A3A0A"), 0.7)
    ctx.set_line_width(3)
    ctx.stroke()
    for k in (-1, 0, 1):
        ctx.move_to(k * 24, -256 + abs(k) * 8)
        ctx.curve_to(k * 42, -225, k * 42, -185, k * 24, -154 - abs(k) * 8)
        rgba(ctx, GOLD_D)
        ctx.set_line_width(3.5)
        ctx.stroke()
    gem(ctx, 0, -205, 9, hexc("#C62828"))
    smooth(ctx, [(-12, -258), (0, -292), (12, -258)], k=0.1)
    rgba(ctx, GOLD_L)
    ctx.fill()
    ctx.restore()


def _vanar_head(ctx, t, skin, skin_d, fur, muzzle, mood, crown, tilak, down=0.0):
    """Vanar face: fur mane, side ears, soft muzzle. down 0..1 = eyes lowered."""
    _grad_poly(ctx, [(-24, -775), (-28, -708), (28, -708), (24, -775)], skin_d, skin, 0, -775, 0, -708, k=0.1)
    pts = []                                                    # mane of fur with pointed tufts
    for i in range(22):
        ang = i / 22 * math.tau
        r = 66 + (10 if i % 2 else 0)
        pts.append((r * 0.96 * math.cos(ang), -808 + r * math.sin(ang)))
    smooth(ctx, pts, k=0.10)
    rgba(ctx, fur)
    ctx.fill()
    for side in (-1, 1):                                        # round vanar ears
        ell(ctx, side * 60, -812, 14, 20)
        rgba(ctx, skin_d)
        ctx.fill()
        ell(ctx, side * 59, -812, 8, 13)
        rgba(ctx, muzzle)
        ctx.fill()
        if crown:
            circle(ctx, side * 62, -788, 7, GOLD_A)
    _grad_poly(ctx, [(-48, -826), (-48, -794), (-36, -762), (0, -744), (36, -762), (48, -794), (48, -826),
                     (30, -858), (-30, -858)], skin, skin_d, -14, -850, 26, -744, k=0.16)
    ell(ctx, 0, -774, 33, 23)                                   # muzzle
    rgba(ctx, muzzle)
    ctx.fill_preserve()
    rgba(ctx, skin_d, 0.8)
    ctx.set_line_width(1.6)
    ctx.stroke()
    for side in (-1, 1):
        _human_eye(ctx, side * 19, -812, 12.5, 7.2, hexc("#4A230C"))
        if down > 0:                                            # upper lid lowered
            ell(ctx, side * 19, -815, 14.5, 8 * down + 1)
            rgba(ctx, skin)
            ctx.fill()
            line(ctx, [(side * 19 - 12, -811 + 3 * down), (side * 19 + 12, -811 + 3 * down)], hexc("#2A120A"), 2.6)
        inner, outer = {"angry": (-823, -833), "sad": (-836, -826), "fear": (-840, -832)}.get(mood, (-829, -831))
        line(ctx, [(side * 7, inner), (side * 32, outer)], fur, 5)
        circle(ctx, side * 6, -787, 2.6, hexc("#5A2410"))       # nostrils
    if mood in ("shout", "fear"):
        ell(ctx, 0, -766, 13, 8)
        rgba(ctx, hexc("#5A0E0A"))
        ctx.fill()
    elif mood == "sad":
        line(ctx, [(-12, -764), (0, -768), (12, -764)], hexc("#7A2410"), 3)
    else:
        ctx.move_to(-17, -773)
        ctx.curve_to(-8, -760, 8, -760, 17, -773)
        rgba(ctx, hexc("#7A2410"))
        ctx.set_line_width(3.2)
        ctx.stroke()
    if tilak:
        for dx, c, w in ((-6, GOLD_L, 2.6), (6, GOLD_L, 2.6), (0, hexc("#D50000"), 4)):
            line(ctx, [(dx, -852), (dx, -832)], c, w)
    if crown:
        _grad_poly(ctx, [(-50, -852), (-46, -896), (-28, -918), (-14, -946), (0, -976), (14, -946), (28, -918),
                         (46, -896), (50, -852)], GOLD_L, GOLD_D, 0, -976, 0, -852, k=0.06)
        rrect(ctx, -52, -864, 104, 15, 5)
        rgba(ctx, GOLD_A)
        ctx.fill_preserve()
        rgba(ctx, GOLD_D)
        ctx.set_line_width(2)
        ctx.stroke()
        for k in range(9):
            circle(ctx, -40 + 10 * k, -856, 2.7, (1, 1, 1), 0.95)
        gem(ctx, 0, -908, 9, hexc("#C62828"))
        for side in (-1, 1):
            gem(ctx, side * 26, -890, 5, hexc("#2BB673"))


def vanar(ctx, x, y, s, t, pose="stand", mood="calm", flip=False, a=1.0, skins=None, dhoti=None, crown=False,
          gada=False, rot=0.0, down=0.0, head=1.0, power=0.0, sit=0.0):
    """Vanar rig. With skins=None it is Hanuman ji (sindoori, broad chest). Poses: stand, gada, bless, namaste,
    fly (one arm ahead), reach (both arms overhead), point, cheer, recoil. rot turns him about the waist.
    sit 1 = seated on a rock (hips 215 up). power = golden light in the chest. head > 1 = child proportions."""
    hanu = skins is None
    skin, skin_d, fur, muz = skins or (SINDOOR, SINDOOR_D, FUR, MUZZLE)
    cloth = dhoti or hexc("#D32F2F")
    wide = 1.16 if hanu else 1.0
    air = pose in ("fly", "reach")

    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        hip_l = lerp(430, 215, sit)
        if rot:
            ctx.translate(0, -430)
            ctx.rotate(rot)
            ctx.translate(0, 430)
        if power > 0:
            glow(ctx, 0, -600, 420, GOLD_A, 0.5 * power)
        ctx.save()
        ctx.translate(0, 430 - hip_l)
        sw = 14 * math.sin(t * 2.4)                             # tail: long S-curve with a tuft
        if air:
            tail = [(-10, -430), (-70, -330), (-40 + sw, -200), (-100 - sw, -70), (-70 + sw, 40)]
        else:
            tail = [(-30, -440), (-120, -400), (-168 + sw, -500), (-140 + sw, -620), (-190 + sw, -720)]
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for col, w in ((skin_d, 19), (skin, 13)):
            smooth(ctx, tail, closed=False)
            rgba(ctx, col)
            ctx.set_line_width(w)
            ctx.stroke()
        ell(ctx, *tail[-1], 17, 24)
        rgba(ctx, fur)
        ctx.fill()
        ctx.restore()
        for side in (-1, 1):                                    # legs
            if air:
                kick = 10 * math.sin(t * 5 + side)
                knee, ank = (side * 30, -225), (side * 24 + kick, -20 if side < 0 else -60)
            elif sit > 0:
                knee = (lerp(side * 38, side * 112, sit), lerp(-230, -272, sit))
                ank = (lerp(side * 42, side * 92, sit), -14)
            elif pose == "gada":
                knee, ank = (side * 58, -230), (side * 84, -14)
            else:
                knee, ank = (side * 38, -230), (side * 42, -14)
            _anat_leg(ctx, side * 34, -hip_l, *knee, *ank, skin)
            rrect(ctx, ank[0] - 15, ank[1] - 18, 30, 10, 4)
            rgba(ctx, GOLD_A if hanu else fur)
            ctx.fill()
        ctx.translate(0, 430 - hip_l)
        low = lerp(-190, -330, sit)                             # dhoti
        spread = 46 if pose == "gada" else lerp(16, 60, sit)
        _grad_poly(ctx, [(-62, -448), (62, -448), (66 + spread, low), (20, low + 24), (0, low - 46), (-20, low + 24),
                         (-66 - spread, low)], cloth, tuple(c * 0.55 for c in cloth), 0, -448, 0, low, k=0.1)
        line(ctx, [(-64 - spread, low), (-20, low + 22)], GOLD_A, 6)
        line(ctx, [(64 + spread, low), (20, low + 22)], GOLD_A, 6)
        b = 3 * math.sin(t * 2.2)                               # torso: broad chest, narrow waist
        sh = 92 * wide
        _grad_poly(ctx, [(-sh, -700 + b), (-38, -728 + b), (38, -728 + b), (sh, -700 + b), (sh * 0.86, -600),
                         (58, -448), (-58, -448), (-sh * 0.86, -600)], skin, skin_d, -50, -720, 60, -445, k=0.12)
        for side in (-1, 1):
            ctx.move_to(side * 5, -640)
            ctx.curve_to(side * 30, -608, side * 70, -612, side * 82, -648)
            rgba(ctx, skin_d, 0.8)
            ctx.set_line_width(4)
            ctx.stroke()
        for yy in (-568, -530, -492):
            line(ctx, [(-28, yy), (28, yy)], skin_d, 2.6, 0.6)
        line(ctx, [(0, -640), (0, -470)], skin_d, 2.6, 0.6)
        rrect(ctx, -64, -460, 128, 22, 6)
        rgba(ctx, GOLD_A if hanu else fur)
        ctx.fill()
        if hanu:
            line(ctx, [(-58, -716), (50, -462)], (1, 1, 1), 4)  # janeu
            for r, w in ((46, 6), (70, 5)):
                ctx.arc(0, -722, r, 0.25, math.pi - 0.25)
                rgba(ctx, GOLD_A)
                ctx.set_line_width(w)
                ctx.stroke()
            gem(ctx, 0, -651, 9, hexc("#C62828"))
        if power > 0:
            glow(ctx, 0, -620, 120, hexc("#FFF6D0"), 0.9 * power)
        kw = dict(w_top=27 if hanu else 21, w_mid=20 if hanu else 16, w_wrist=13 if hanu else 11)
        Ls, Rs = (-sh, -686), (sh, -686)
        wob = 12 * math.sin(t * 9)
        left, right = ((-124, -565), (-110, -452)), ((124, -565), (110, -452))
        if sit > 0.5 and pose == "stand":
            left, right = ((-128, -560), (-100, -492)), ((128, -560), (100, -492))
        if pose == "gada":
            right, left = ((168, -600), (150, -500)), ((-150, -590), (-78, -500))     # left fist on the hip
        elif pose == "bless":
            right, left = ((150, -606), (138, -740)), ((-152, -590), (-146, -480))
        elif pose == "namaste":
            left, right = ((-116, -580), (-13, -640)), ((116, -580), (13, -640))
        elif pose == "fly":
            right, left = ((104, -835), (70, -985)), ((-150, -600), (-150, -480))
        elif pose == "reach":
            left, right = ((-178, -850), (-112, -1075)), ((178, -850), (112, -1075))
        elif pose == "point":
            right = ((176, -690), (268, -706))
        elif pose == "cheer":
            left, right = ((-128, -800), (-104 - wob, -930)), ((128, -800), (104 + wob, -930))
            if head > 1:                                        # child: hands must clear the big head
                left, right = ((-182, -850), (-84, -1050)), ((182, -850), (84, -1050))
        elif pose == "recoil":
            left, right = ((-128, -610), (-70, -700)), ((128, -610), (70, -700))
        if gada and pose == "bless":
            gada_prop(ctx, *left[1], -0.12, 0.9)
        elif gada and pose == "fly":
            gada_prop(ctx, *left[1], -0.25, 0.9)
        _anat_arm(ctx, *Ls, *left[0], *left[1], skin, **kw)
        _anat_arm(ctx, *Rs, *right[0], *right[1], skin, **kw)
        if gada and pose == "gada":
            gada_prop(ctx, *right[1], 0.05, 0.95)
        if hanu:                                                # bajuband and kangan
            for p0, (e, h) in ((Ls, left), (Rs, right)):
                for p, q, f, w in ((p0, e, 0.45, 25), (e, h, 0.8, 15)):
                    mx, my = lerp(p[0], q[0], f), lerp(p[1], q[1], f)
                    ang = math.atan2(q[1] - p[1], q[0] - p[0]) + math.pi / 2
                    dx, dy = math.cos(ang) * w, math.sin(ang) * w
                    line(ctx, [(mx - dx, my - dy), (mx + dx, my + dy)], GOLD_A, 9)
        ctx.translate(0, -728)
        ctx.scale(1.14 * head, 1.14 * head)
        ctx.translate(0, 728 + 10 * down)
        _vanar_head(ctx, t, skin, skin_d, fur, muz, mood, crown, hanu, down)
        ctx.restore()

    group(ctx, a, draw)


def hanuman7(ctx, x, y, s, t, **kw):
    kw.setdefault("crown", True)
    vanar(ctx, x, y, s, t, **kw)


def bal_hanuman(ctx, x, y, s, t, **kw):
    """Little Hanuman: same face, bigger head, no mukut, small saffron dhoti."""
    vanar(ctx, x, y, s, t, head=1.75, dhoti=hexc("#FF9800"), **kw)


def jamvant(ctx, x, y, s, t, point=0.0, flip=False):
    """Jamvant, the wise old bear king: dark fur, grey beard, gold band, wooden staff. point 0..1 lifts his arm."""
    f1, f2 = hexc("#5A4234"), hexc("#2E2018")
    snout = hexc("#A88468")
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    line(ctx, [(-150, -900), (-140, -10)], hexc("#7A4E2A"), 13)
    for side in (-1, 1):
        _grad_poly(ctx, [(side * 14, -440), (side * 84, -440), (side * 78, -20), (side * 20, -20)], f1, f2,
                   0, -440, 0, -20, k=0.14)
        ell(ctx, side * 52, -12, 44, 18)
        rgba(ctx, f2)
        ctx.fill()
    _grad_poly(ctx, [(-84, -460), (84, -460), (104, -190), (0, -150), (-104, -190)], hexc("#E09A2E"), hexc("#8A4E12"),
               0, -460, 0, -150, k=0.1)
    _grad_poly(ctx, [(-118, -690), (-50, -736), (50, -736), (118, -690), (122, -560), (88, -440), (-88, -440),
                     (-122, -560)], f1, f2, -60, -736, 70, -440, k=0.16)
    rrect(ctx, -92, -466, 184, 24, 8)
    rgba(ctx, GOLD_A)
    ctx.fill()
    fl = dict(w_top=32, w_mid=27, w_wrist=19)
    arm_c = hexc("#82604A")                                  # red > 0.5: the shared arm shades lighter skins brown
    _anat_arm(ctx, -112, -676, -172, -590, -146, -520, arm_c, **fl)
    k = ease_in_out(clamp(point))
    _anat_arm(ctx, 112, -676, lerp(150, 200, k), lerp(-560, -700, k), lerp(130, 300, k), lerp(-450, -716, k), arm_c, **fl)
    ctx.translate(0, -20)
    for side in (-1, 1):                                        # round bear ears
        circle(ctx, side * 58, -876, 25, f2)
        circle(ctx, side * 58, -876, 13, snout)
    ell(ctx, 0, -806, 76, 74)
    g = cairo.RadialGradient(-20, -836, 10, 0, -806, 84)
    g.add_color_stop_rgb(0, *hexc("#7A5C48"))
    g.add_color_stop_rgb(1, *f2)
    ctx.set_source(g)
    ctx.fill()
    _grad_poly(ctx, [(-58, -778), (-50, -720), (-22, -668), (0, -640), (22, -668), (50, -720), (58, -778), (0, -760)],
               hexc("#E8E2D8"), hexc("#A8A094"), 0, -778, 0, -640, k=0.14)
    ell(ctx, 0, -780, 35, 27)
    rgba(ctx, snout)
    ctx.fill()
    ell(ctx, 0, -794, 14, 9)
    rgba(ctx, hexc("#140C08"))
    ctx.fill()
    ell(ctx, 0, -768, 12, 3 + 4 * abs(math.sin(t * 8)))         # talking
    rgba(ctx, hexc("#5A1A14"))
    ctx.fill()
    for side in (-1, 1):
        _human_eye(ctx, side * 28, -820, 12, 7, hexc("#3A1E0C"))
        line(ctx, [(side * 14, -838), (side * 44, -834)], hexc("#D8D2C8"), 7)
    rrect(ctx, -62, -876, 124, 18, 6)
    rgba(ctx, GOLD_A)
    ctx.fill()
    gem(ctx, 0, -867, 10, hexc("#1E88E5"))
    ctx.restore()


# =============================================================================
# Backgrounds
# =============================================================================
def _sky(ctx, stops):
    g = cairo.LinearGradient(0, 0, 0, H * 0.62)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()


def _clouds(ctx, t, y0, col, a=0.5, n=5, speed=14, size=1.0):
    for i in range(n):
        cx = (i * 310 + t * speed + 70 * rnd(i, 1)) % (W + 500) - 250
        cy = y0 + 150 * rnd(i, 2)
        ctx.push_group()
        for k in range(5):
            ell(ctx, cx + (k - 2) * 62 * size, cy - 24 * size * (2 - abs(k - 2)) / 2, 70 * size, 32 * size)
            rgba(ctx, hexc(col))
            ctx.fill()
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


def _sea(ctx, t, y0, y1, far, near, speed=1.0, shine="#FFE0A0"):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *hexc(far))
    g.add_color_stop_rgb(1, *hexc(near))
    ctx.set_source(g)
    ctx.rectangle(-80, y0, W + 160, y1 - y0)
    ctx.fill()
    rows = 9
    for r in range(rows):
        u = r / (rows - 1)
        yy = lerp(y0 + 12, y1 - 14, u ** 1.5)
        amp = lerp(2, 11, u)
        ctx.move_to(-80, yy)
        for xx in range(-80, W + 160, 30):
            ctx.line_to(xx, yy + amp * math.sin(xx / lerp(30, 90, u) + t * 2.2 * speed + r * 1.7))
        rgba(ctx, hexc(shine), lerp(0.22, 0.42, u))
        ctx.set_line_width(lerp(2, 5, u))
        ctx.stroke()


def _shore(ctx, t, mood="dusk"):
    """Southern shore facing the ocean. mood: dusk (hook), grey (the vanars lose heart), gold (the light returns)."""
    skies = {"dusk": ((0, "#1B1840"), (0.5, "#6A3A66"), (0.85, "#E0804A"), (1, "#FFC27A")),
             "grey": ((0, "#26304A"), (0.6, "#5A6A86"), (1, "#A8B0B8")),
             "gold": ((0, "#3A2A5A"), (0.5, "#C46A3A"), (1, "#FFE09A"))}
    _sky(ctx, skies[mood])
    if mood != "grey":
        glow(ctx, 540, 840, 420, GOLD_A, 0.5)
        circle(ctx, 540, 850, 74, hexc("#FFE6B0"))
    _clouds(ctx, t, 440, "#E8C8C8" if mood != "grey" else "#C8D0DA", 0.22)
    seas = {"dusk": ("#8A4A5A", "#1E2A52"), "grey": ("#6A7E96", "#22344E"), "gold": ("#D08A4A", "#2A3A66")}
    _sea(ctx, t, 890, 1110, *seas[mood])

    def edge():
        ctx.move_to(-80, 1085)
        for xx in range(-80, W + 121, 40):
            ctx.line_to(xx, 1085 + 10 * math.sin(xx / 120 + t * 1.3))

    g = cairo.LinearGradient(0, 1060, 0, FEET + 120)
    c1, c2 = (("#8A7A70", "#3A322E") if mood == "grey" else ("#C08A5A", "#4A2E22"))
    g.add_color_stop_rgb(0, *hexc(c1))
    g.add_color_stop_rgb(1, *hexc(c2))
    edge()
    ctx.line_to(W + 120, H)
    ctx.line_to(-80, H)
    ctx.close_path()
    ctx.set_source(g)
    ctx.fill()
    edge()
    rgba(ctx, (1, 1, 1), 0.6)
    ctx.set_line_width(7)
    ctx.stroke()


def rock(ctx, x, y, w, h):
    _grad_poly(ctx, [(x - w / 2, y), (x - w * 0.42, y - h * 0.7), (x - w * 0.15, y - h), (x + w * 0.22, y - h * 0.95),
                     (x + w * 0.45, y - h * 0.6), (x + w / 2, y)], hexc("#7A6A66"), hexc("#2E2626"), x, y - h, x, y, k=0.08)


def _ashram_bg(ctx, t):
    _sky(ctx, ((0, "#3E7FB8"), (0.6, "#A8D4E0"), (1, "#FBE6B0")))
    glow(ctx, 860, 380, 260, GOLD_A, 0.5)
    _clouds(ctx, t, 400, "#FFFFFF", 0.5, n=4)
    for base, col, amp in ((900, "#6E9E8A", 60), (970, "#4A7E5E", 40)):
        ctx.move_to(-80, H)
        for xx in range(-80, W + 121, 40):
            ctx.line_to(xx, base - amp * (0.5 + 0.5 * math.sin(xx / 130 + base)))
        ctx.line_to(W + 120, H)
        ctx.close_path()
        rgba(ctx, hexc(col))
        ctx.fill()
    for hx, s in ((860, 1.0), (560, 0.62)):                     # thatched huts
        ctx.save()
        ctx.translate(hx, 1080)
        ctx.scale(s, s)
        rrect(ctx, -130, -190, 260, 190, 8)
        rgba(ctx, hexc("#B98A5A"))
        ctx.fill()
        rrect(ctx, -36, -130, 72, 130, 30)
        rgba(ctx, hexc("#3A2418"))
        ctx.fill()
        _grad_poly(ctx, [(-190, -170), (0, -370), (190, -170)], hexc("#D8A850"), hexc("#8A5E24"), 0, -370, 0, -170, k=0.04)
        for k in range(-5, 6):
            line(ctx, [(0, -362), (k * 34, -172)], hexc("#7A4E1E"), 2.5, 0.5)
        ctx.restore()
    _grad_poly(ctx, [(60, 1100), (84, 600), (124, 600), (150, 1100)], hexc("#6A4426"), hexc("#3A2414"), 0, 600, 0, 1100,
               k=0.05)
    for i in range(14):
        ell(ctx, 100 + 340 * (rnd(i, 3) - 0.5), 540 + 240 * (rnd(i, 5) - 0.5) + 4 * math.sin(t * 2 + i), 86, 62)
        rgba(ctx, hexc(("#2E6A3A", "#3E8246", "#55994E")[i % 3]))
        ctx.fill()
    g = cairo.LinearGradient(0, 1060, 0, H)
    g.add_color_stop_rgb(0, *hexc("#9AA85A"))
    g.add_color_stop_rgb(1, *hexc("#4A4A22"))
    ctx.set_source(g)
    ctx.rectangle(-80, 1070, W + 160, H)
    ctx.fill()
    for i in range(22):
        gx, gy = 50 * i, 1085 + 70 * rnd(i, 8)
        line(ctx, [(gx, gy), (gx - 6, gy - 22)], hexc("#5E7A34"), 4)
        line(ctx, [(gx, gy), (gx + 8, gy - 18)], hexc("#5E7A34"), 4)


def kamandal(ctx, x, y, s=1.0, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    ctx.new_sub_path()
    ctx.arc(0, -34, 30, math.pi, 0)
    rgba(ctx, hexc("#8A4E1E"))
    ctx.set_line_width(6)
    ctx.stroke()
    ell(ctx, 0, 0, 38, 34)
    rgba(ctx, hexc("#B5672E"))
    ctx.fill()
    rrect(ctx, -26, -40, 52, 14, 4)
    rgba(ctx, hexc("#D98A44"))
    ctx.fill()
    line(ctx, [(34, -8), (56, -28)], hexc("#B5672E"), 10)
    ctx.restore()


def lanka(ctx, x, y, s, t):
    """Golden Lanka on its hill, seen from the sea."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -150, 320, GOLD_A, 0.5)
    _grad_poly(ctx, [(-300, 0), (-200, -70), (0, -96), (210, -64), (300, 0)], hexc("#3E5A3A"), hexc("#1E2A24"),
               0, -96, 0, 0, k=0.12)
    for tx, w, h in ((-150, 60, 120), (-75, 74, 190), (10, 92, 260), (100, 70, 170), (168, 52, 110)):
        _grad_poly(ctx, [(tx - w / 2, -60), (tx - w / 2, -60 - h * 0.6), (tx, -60 - h), (tx + w / 2, -60 - h * 0.6),
                         (tx + w / 2, -60)], GOLD_L, hexc("#B5701A"), 0, -60 - h, 0, -60, k=0.03)
        line(ctx, [(tx, -60 - h), (tx, -92 - h)], hexc("#B5701A"), 4)
        circle(ctx, tx, -76 - h * 0.45, 8, hexc("#7A3E10"))
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
FY = FEET + 10


def _giant(ctx, t, a, x=620):
    """Hanuman ji's own giant golden form rising out of the sea, waist-deep behind the horizon."""
    if a <= 0.02:
        return
    ctx.save()
    ctx.rectangle(-80, -80, W + 160, 975 + 80)
    ctx.clip()
    glow(ctx, x, 760, 460, GOLD_A, 0.55 * a)
    hanuman7(ctx, x, 1530, 1.04, t, pose="bless", a=a)
    ctx.restore()


class Hook(Cued):
    def beats(self, d):
        return {"b": self.cue("BHOOL", d * 0.55) + 0.35}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["b"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        fade = ease_in_out(clamp((t - b["b"]) / 0.9))
        _shore(ctx, t, "dusk")
        _giant(ctx, t, 0.85 * (1 - 0.85 * fade))
        for i in range(46):                                     # the golden form breaks up into drifting dust
            u = clamp(fade * 1.5 - rnd(i, 4) * 0.5)
            if 0 < u < 1:
                circle(ctx, 620 + 420 * (rnd(i, 1) - 0.5) + 260 * u * (0.4 + rnd(i, 6)), 480 + 460 * rnd(i, 2) - 190 * u,
                       5 + 5 * rnd(i, 3), GOLD_L, 1 - u)
        rock(ctx, 230, FEET + 14, 300, 190)
        hanuman7(ctx, 230, FY, 0.68, t, sit=1.0, mood="sad", down=0.25 + 0.6 * fade)
        _film_grain(ctx, t)
        hook_text(ctx, t, "HANUMAN JI APNI SHAKTI", "KYUN BHOOLE?")


class Suraj(Cued):
    def beats(self, d):
        return {"s": self.cue("SURAJ", d * 0.2), "u": self.cue("AASMAAN", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["s"], "shimmer"), (b["u"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _sky(ctx, ((0, "#2A5AA8"), (0.5, "#7AB4E4"), (1, "#FFD8A0")))
        k = ease_in_out(clamp(t / max(d, 0.5)))
        sx, sy, r = 770, lerp(500, 540, k), lerp(125, 190, k)
        glow(ctx, sx, sy, r * 2.6, hexc("#FF9A3C"), 0.75)
        for i in range(16):
            ang = i * math.tau / 16 + t * 0.25
            line(ctx, [(sx + r * 1.12 * math.cos(ang), sy + r * 1.12 * math.sin(ang)),
                       (sx + r * 1.34 * math.cos(ang), sy + r * 1.34 * math.sin(ang))], hexc("#FFD27A"), 10, 0.7)
        ctx.new_sub_path()
        ctx.arc(sx, sy, r, 0, math.tau)
        g = cairo.RadialGradient(sx - r * 0.35, sy - r * 0.35, r * 0.1, sx, sy, r)
        g.add_color_stop_rgb(0, *hexc("#FFE9A0"))
        g.add_color_stop_rgb(0.45, *hexc("#FF9A3C"))
        g.add_color_stop_rgb(1, *hexc("#E0481E"))
        ctx.set_source(g)
        ctx.fill()
        fruit = clamp((t - b["s"]) / 0.4) * (1 - clamp((t - b["u"] - 0.2) / 0.5))
        if fruit > 0:                                           # for a moment the sun looks like a ripe fruit
            line(ctx, [(sx, sy - r + 8), (sx + 12, sy - r - 54)], hexc("#6A4020"), 14, fruit)
            ctx.save()
            ctx.translate(sx + 14, sy - r - 34)
            ctx.rotate(-0.45)
            ell(ctx, 58, 0, 58, 24)
            rgba(ctx, hexc("#4CAF50"), fruit)
            ctx.fill()
            ctx.restore()
        _clouds(ctx, -t * 9, 420, "#FFFFFF", 0.55, n=4, speed=30, size=0.9)
        go = ease_in_out(clamp((t - b["u"] + d * 0.45) / (d * 0.75)))
        bx, by = lerp(170, 455, go), lerp(1330, 1010, go)
        for i in range(7):                                      # speed trail
            line(ctx, [(bx - 60 - i * 16, by - 40 + i * 22), (bx - 250 - i * 22, by + 120 + i * 26)], (1, 1, 1), 5, 0.3)
        bal_hanuman(ctx, bx, by, 0.50, t, pose="reach", mood="happy", rot=0.72, power=0.35)
        _clouds(ctx, -t * 16, 1060, "#FFF4E4", 0.85, n=5, speed=40, size=1.35)
        _clouds(ctx, t * 5, 1150, "#FFFFFF", 0.95, n=6, speed=20, size=1.5)
        _film_grain(ctx, t)


class Rishi(Cued):
    def beats(self, d):
        return {"s": self.cue("SHARARAT", 0.1), "r": self.cue("RISHI", d * 0.4), "b": self.cue("BHOOL", d * 0.6) + 0.4}

    def events(self, d):
        b = self.beats(d)
        return [(b["s"] + 0.1, "pop"), (b["s"] + 0.6, "pop"), (b["r"], "thud"), (b["b"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _ashram_bg(ctx, t)
        calm = clamp((t - b["r"]) / 0.35)
        out = ease_in_out(clamp((t - b["b"]) / 0.8))
        hop = abs(math.sin(t * 5.2)) * 95 * (1 - calm)
        bx = 330 + 60 * math.sin(t * 2.6) * (1 - calm)
        _contact_shadow(ctx, 770, FEET, rx=100, a=0.4)
        _contact_shadow(ctx, bx, FEET, rx=80 - hop * 0.3, a=0.4)
        sadhu_r(ctx, 770, FY, 0.80, t, pose="beg", flip=True)
        if calm > 0:                                            # stern brows once he speaks
            ctx.save()
            ctx.translate(770, FY)
            ctx.scale(-0.80, 0.80)
            for side in (-1, 1):
                line(ctx, [(side * 6, -817), (side * 31, -829)], hexc("#F2EFE8"), 6, calm)
            ctx.restore()
        if calm < 1:
            bal_hanuman(ctx, bx, FY - hop, 0.50, t, pose="cheer", mood="happy", power=0.5)
            kamandal(ctx, bx + 6, FY - hop - 545, 0.95, 0.35 * math.sin(t * 7))
        else:
            bal_hanuman(ctx, bx, FY, 0.50, t, pose="namaste", mood="sad", power=0.5 * (1 - out), down=0.5 * calm)
            kamandal(ctx, bx + 125, FEET - 22, 0.95, 0.1)
        if out > 0:                                             # his golden light rises out and away
            ox, oy = lerp(bx, 560, out), lerp(FY - 320, 470, out)
            glow(ctx, ox, oy, 150, GOLD_A, 0.85 * (1 - 0.45 * out))
            circle(ctx, ox, oy, 26 - 8 * out, hexc("#FFF6D0"), 0.95)
            for i in range(8):
                v = clamp(out - 0.06 * i)
                circle(ctx, lerp(bx, 560, v), lerp(FY - 320, 470, v) + 10 * math.sin(i + t * 6), 8 - i * 0.7, GOLD_L, 0.7)
        _film_grain(ctx, t)


class Sagar(Cued):
    def beats(self, d):
        return {"r": self.cue("RUK", d * 0.5) + 0.25}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["r"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _shore(ctx, t, "grey")
        run = ease_in_out(clamp(t / max(b["r"], 0.4)))
        back = ease_in_out(clamp((t - b["r"]) / 0.5))
        wave = 60 * math.exp(-((t - b["r"]) * 2.2) ** 2) + 18   # one big wave rears up as they stop
        ctx.move_to(-80, 1070)
        for xx in range(-80, W + 121, 24):
            ctx.line_to(xx, 1020 - wave * 2.6 * math.exp(-((xx - 830) / 190) ** 2) - 8 * math.sin(xx / 40 + t * 4))
        ctx.line_to(W + 120, 1092)
        ctx.line_to(-80, 1092)
        ctx.close_path()
        rgba(ctx, hexc("#3A5A7E"))
        ctx.fill_preserve()
        rgba(ctx, (1, 1, 1), 0.75)
        ctx.set_line_width(6)
        ctx.stroke()
        rock(ctx, 130, 1100, 220, 130)                          # Hanuman ji sits apart, quiet
        hanuman7(ctx, 130, 1100, 0.42, t, sit=1.0, mood="sad", down=0.7)
        for i, (x, s, yy) in enumerate(((475, 0.46, 1120), (712, 0.48, 1120), (945, 0.46, 1120), (360, 0.60, FY),
                                        (590, 0.64, FY + 8), (830, 0.60, FY))):
            px = x - 330 * (1 - run) - 34 * back
            bob = abs(math.sin(t * 11 + i)) * 26 if run < 0.97 else 0
            _contact_shadow(ctx, px, yy - 6, rx=110 * s, ry=12, a=0.4)
            vanar(ctx, px, yy - bob, s, t + i, pose="recoil" if back > 0.3 else "stand",
                  mood="fear" if back > 0.3 else "calm", skins=VANAR_SKINS[i % 3], dhoti=DHOTIS[i % 3],
                  rot=0.16 * (1 - run) - 0.07 * back)
        _film_grain(ctx, t)


class Yaad(Cued):
    def beats(self, d):
        return {"p": self.cue("JAMVANT", 0.15), "y": self.cue("YAAD", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(b["y"], "ghanti"), (b["y"] + 0.25, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        glowu = ease_in_out(clamp((t - b["y"]) / 0.55))
        _shore(ctx, t, "grey")
        if glowu > 0:
            group(ctx, glowu, lambda: _shore(ctx, t, "gold"))
        _contact_shadow(ctx, 270, FEET, rx=125, a=0.45)
        jamvant(ctx, 270, FY, 0.76, t, point=clamp((t - b["p"]) / 0.5))
        rock(ctx, 790, FEET + 14, 300, 190)
        rise = clamp(ease_in_out(clamp((t - b["y"] - 0.15) / 0.5)))
        hanuman7(ctx, 790, FY, 0.74, t, sit=1.0 - rise, mood="sad" if glowu < 0.4 else "calm",
                 down=0.75 * (1 - glowu), power=glowu)
        if 0 < glowu < 1:                                       # the light comes back down into his chest
            circle(ctx, lerp(560, 790, glowu), lerp(430, 760, glowu), 26, hexc("#FFF6D0"))
            glow(ctx, lerp(560, 790, glowu), lerp(430, 760, glowu), 140, GOLD_A, 0.9)
        sparkle_burst(ctx, 790, 700, clamp((t - b["y"] - 0.35) / 0.7), n=18, r=280)
        _film_grain(ctx, t)


class Badhe(Cued):
    def beats(self, d):
        return {"g": self.cue("PARVAT", d * 0.4)}

    def events(self, d):
        g = self.beats(d)["g"]
        return [(g, "boom"), (g + 0.3, "shimmer")]

    def draw(self, ctx, t, d):
        g = self.beats(d)["g"]
        u = clamp((t - g + 0.1) / 0.75)
        k = ease_out_back(u) if u > 0 else 0.0
        shake = 9 * math.sin(t * 45) * math.exp(-max(0.0, t - g) * 3.2) if t >= g else 0
        ctx.save()
        ctx.translate(shake, shake * 0.5)
        _shore(ctx, t, "gold")
        for i in range(14):                                     # light rays behind him
            ang = i * math.tau / 14 + t * 0.12
            ctx.move_to(540, 760)
            ctx.line_to(540 + 1200 * math.cos(ang), 760 + 1200 * math.sin(ang))
            ctx.line_to(540 + 1200 * math.cos(ang + 0.13), 760 + 1200 * math.sin(ang + 0.13))
            ctx.close_path()
            rgba(ctx, GOLD_L, 0.20 * clamp(k))
            ctx.fill()
        for mx, mw, mh in ((110, 420, 330), (985, 420, 290)):   # real hills beside him for scale
            _grad_poly(ctx, [(mx - mw / 2, 1100), (mx - 40, 1100 - mh), (mx + 50, 1100 - mh * 0.93), (mx + mw / 2, 1100)],
                       hexc("#7A5A6A"), hexc("#3A2A3A"), 0, 1100 - mh, 0, 1100, k=0.06)
        s = lerp(0.30, 0.80, k)
        glow(ctx, 540, FY - 500 * s, 560 * s, GOLD_A, 0.55)
        _contact_shadow(ctx, 540, FEET, rx=230 * s, a=0.5)
        hanuman7(ctx, 540, FY, s, t, pose="gada", gada=True, power=0.45 * (1 - 0.6 * u), mood="calm")
        for i, x in enumerate((110, 215, 320, 770, 875, 980)):  # tiny vanars cheering
            jump = abs(math.sin(t * 7 + i * 1.3)) * 24 * clamp((t - g) / 0.3)
            vanar(ctx, x, FEET + 16 - jump, 0.17, t + i, pose="cheer" if t >= g else "stand",
                  mood="shout" if t >= g else "calm", skins=VANAR_SKINS[i % 3], dhoti=DHOTIS[i % 3])
        if t >= g:                                              # dust ring at his feet
            q = clamp((t - g) / 0.8)
            for i in range(12):
                sg = -1 if i % 2 else 1
                circle(ctx, 540 + sg * (90 + 330 * q * (0.5 + rnd(i, 2))), FEET - 10 - 40 * rnd(i, 3) * q, 34 * (0.5 + q),
                       hexc("#E0C090"), 0.32 * (1 - q))
        ctx.restore()
        _film_grain(ctx, t)


class Paar(Cued):
    def events(self, d):
        return [(0.05, "whoosh"), (d * 0.6, "boom")]

    def draw(self, ctx, t, d):
        k = clamp(t / max(d, 0.5))
        _sky(ctx, ((0, "#2A3A7A"), (0.45, "#D0704A"), (0.85, "#FFD08A"), (1, "#FFE8B8")))
        glow(ctx, 300, 800, 420, GOLD_A, 0.5)
        circle(ctx, 300, 820, 70, hexc("#FFF0C8"))
        _clouds(ctx, -t * 25, 430, "#FFE4D0", 0.5, n=5, speed=30)
        lanka(ctx, lerp(960, 900, k), 930, lerp(0.50, 0.78, ease_in_out(k)), t)
        _sea(ctx, t, 925, H, "#A8604E", "#16284E", speed=4.0)
        hx = lerp(310, 450, ease_in_out(k))
        hy = 900 - 34 * math.sin(math.pi * k)
        for i in range(9):                                      # wake on the water below him
            q = (t * 2.0 + i / 9) % 1.0
            ell(ctx, hx - 60 - 420 * q, 1130 + 14 * math.sin(i), 70 * (1 - q) + 14, 12)
            rgba(ctx, (1, 1, 1), 0.5 * (1 - q))
            ctx.fill()
        for i in range(12):
            yy = 560 + i * 42
            off = (t * 1500 + i * 211) % 1500
            line(ctx, [(W + 100 - off, yy), (W + 300 - off, yy - 8)], (1, 1, 1), 4, 0.28)
        hanuman7(ctx, hx, hy + 130, 0.74, t, pose="fly", gada=True, rot=1.12, mood="calm", power=0.25)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"r": self.cue("RAM", 0.2)}

    def events(self, d):
        return [(self.beats(d)["r"] + 0.2, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_in_out(clamp((t - b["r"] + 0.2) / 0.5))
        _shore(ctx, t, "gold")
        glow(ctx, 720, 720, 460, GOLD_A, 0.35 + 0.3 * u)
        _contact_shadow(ctx, 720, FEET, rx=105, a=0.35)
        shri_ram_r(ctx, 720, FY, 0.76, t, pose="bless", flip=True, a=0.35 + 0.65 * u)
        _contact_shadow(ctx, 270, FEET, rx=105, a=0.45)
        hanuman7(ctx, 270, FY, 0.68, t, pose="namaste", mood="calm", down=0.35 * u)
        dv.petals(ctx, t, n=26, seed=5, a=0.8)
        _film_grain(ctx, t)
        if t > d - 0.42:
            ctx.push_group()
            SCENE_CLASSES["hook"]().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.42)) / 0.42))


SCENES = [Hook, Suraj, Rishi, Sagar, Yaad, Badhe, Paar, Loop]
SCENE_CLASSES = {"hook": Hook, "suraj": Suraj, "rishi": Rishi, "sagar": Sagar, "yaad": Yaad, "badhe": Badhe,
                 "paar": Paar, "loop": Loop}

UPLOAD = {
    "titles": [
        "Hanuman Ji Apni Shaktiyan Kyun Bhool Gaye The? #shorts",
        "Rishi Ne Aisa Kya Kaha Ki Hanuman Ji Apni Shakti Bhool Gaye? #shorts",
        "Hanuman Ji Sab Bhool Gaye... Phir Jamvant Ne Yaad Dilaya #shorts",
    ],
    "thumb_text": "SHAKTI BHOOL GAYE?",
    "queries": ["hanuman ji shaktiyan kyun bhool gaye", "jamvant hanuman yaad dilaya", "hanuman ji shakti"],
    "description": (
        "Hanuman ji itne balshali the, phir bhi apni shaktiyan kyun bhool gaye the? Bachpan mein unhone Suraj ko phal "
        "samajhkar aasmaan mein chhalaang laga di thi. Rishiyon ke ashram mein unki shararatein badhi, to rishiyon ne "
        "kaha ki jab tak koi yaad na dilaye, tum apni shakti bhoole rahoge. Phir sagar kinare Jamvant ji ne unhe yaad "
        "dilaya, aur Hanuman ji parvat jaise badhkar sagar paar kar gaye.\n\n"
        "Srot: Valmiki Ramayan - Uttar Kand 36, Kishkindha Kand 64-67, Sundar Kand 1. Alag sanskaranon mein "
        "katha thodi alag milti hai.\n\n"
        "Comment mein 'Jai Shri Ram' zaroor likhein!"
    ),
    "tags": [
        "hanuman ji", "hanuman ji ki shakti", "hanuman ji shakti kyun bhool gaye", "jamvant hanuman", "ramayan katha",
        "sundar kand", "bal hanuman suraj", "jai shri ram", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#HanumanJi", "#Ramayan"],
    "pinned_comment": (
        "Aapko kya lagta hai: rishiyon ki baat Hanuman ji ke liye SAZA thi, ya Ram kaaj ke liye chhupa hua VARDAAN? 🙏 "
        "Apna jawab likho. Jai Shri Ram!"
    ),
}


def thumbnail(ctx):
    _shore(ctx, 0.5, "dusk")
    _giant(ctx, 0.5, 0.92, x=650)
    rock(ctx, 240, FEET + 14, 300, 190)
    hanuman7(ctx, 240, FY, 0.70, 0.5, sit=1.0, mood="sad", down=0.6)
    hook_text(ctx, 0.0, "SHAKTI", "BHOOL GAYE?", y=230)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
