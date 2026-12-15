"""28 Din, 28 Geeta Niyam - Day 14: Chugli Se Door Raho (~21s, 7 scenes, loop).

  1. roka    - Tea stall: a colleague whispers in Ankit's ear; Shri Krishna's golden form stretches out his hand
  2. hansi   - Closer: the colleague mocks Ravi, Ankit throws his head back and laughs
  3. bansuri - Shri Krishna plays the flute in the evening sky above the tree; Ankit stops and turns around
  4. ravi    - Ravi stands right there with two cups of tea he brought; one cup slips and falls
  5. geeta   - Open Gita in golden light, Shri Krishna blessing, the dark smoke of gossip breaks up
  6. gale    - Ankit folds his hands to Ravi, then the friends stand arm in arm under Kanha's golden smile
  7. kal     - Sunrise mountain path: tomorrow's niyam - Ankit climbs to the flag, Krishna at the top; loop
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
from core.devta import ell, group, smooth  # noqa: F401

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF, SKIN_M, ankit
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_11_faisla import golden_krishna
from kathas.geeta_niyam_13_uthna import ankit_body
from longform.mahabharat_3_shrap import _adult_head, _anat_arm, _anat_leg, _grad_poly, adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 14 CHUGLI AUR BURAI SE DOOR"
OUTPUTS = {"edge": "geeta_niyam_14_chugli_short.mp4", "files": "geeta_niyam_14_chugli_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 86
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.45
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 16.2 (apaishunam - not speaking ill of others behind their back - is listed among the divine "
    "qualities, daivi sampad).",
    "Bhagavad Gita 17.15 (tapas of speech: words that do not hurt, that are true, kind and helpful).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit and Ravi are fictional everyday characters).",
]

SPEC = [
    {
        "key": "roka", "text": "",
        "visual": "Tea stall: a colleague whispers to Ankit; Shri Krishna's golden form stretches out his hand to stop him",
        "vo": [("build", [("चुगली सुनते अंकित को,", "CHUGLI SUNTE ANKIT KO,"),
                          ("श्री कृष्ण ने क्यों रोका।", "SHRI KRISHNA NE KYUN ROKA.")], 0.04)],
    },
    {
        "key": "hansi", "text": "",
        "visual": "Closer shot: the colleague mocks Ravi, Ankit laughs along",
        "vo": [("tell", [("साथी ने रवि की बुराई की,", "SAATHI NE RAVI KI BURAI KI,"),
                         ("तो अंकित भी हंस पड़ा।", "TO ANKIT BHI HANS PADA.")], 0.04)],
    },
    {
        "key": "bansuri", "text": "",
        "visual": "Shri Krishna plays the flute in the evening sky; Ankit stops laughing and turns around",
        "vo": [("low", [("तभी बांसुरी बजी,", "TABHI BANSURI BAJI,"),
                        ("और मुड़कर देखा", "AUR MUDKAR DEKHA")], 0.04)],
    },
    {
        "key": "ravi", "text": "",
        "visual": "Ravi stands right behind with two cups of tea he brought; one cup slips and falls",
        "vo": [("low", [("तो रवि सब सुन रहा था।", "TO RAVI SAB SUN RAHA THA.")], 0.04)],
    },
    {
        "key": "geeta", "text": "",
        "visual": "Open Gita in golden light, Shri Krishna blessing, the dark smoke of gossip breaks up around Ankit",
        "vo": [("awe", [("गीता कहती है,", "GEETA KEHTI HAI,"),
                        ("चुगली से दूर रहना बड़ा गुण है।", "CHUGLI SE DOOR REHNA BADA GUN HAI.")], 0.04)],
    },
    {
        "key": "gale", "text": "",
        "visual": "Ankit folds his hands to Ravi, then both friends stand arm in arm under Kanha's golden smile",
        "vo": [("awe", [("अंकित ने हाथ जोड़े,", "ANKIT NE HAATH JODE,"),
                        ("तो रवि ने उसे गले लगा लिया।", "TO RAVI NE USE GALE LAGA LIYA.")], 0.04)],
    },
    {
        "key": "kal", "text": "",
        "visual": "Sunrise mountain path: Ankit climbs towards a saffron flag, Krishna at the top; cross-fade to Scene 1",
        "vo": [("punch", [("कल का नियम,", "KAL KA NIYAM,"),
                          ("अपने सपने पर टिकना सिखाएगा।", "APNE SAPNE PAR TIKNA SIKHAYEGA.")], 0.04)],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "CHUGLI": hexc("#FF8A80"), "ANKIT": hexc("#9AD0FF"), "KRISHNA": hexc("#82C4FF"), "KYUN": GOLD_A,
    "ROKA": GOLD_A, "RAVI": hexc("#69F0AE"), "BURAI": hexc("#FF8A80"), "HANS": SAFF, "BANSURI": GOLD_A,
    "SUN": hexc("#FF8A80"), "GEETA": GOLD_A, "DOOR": SAFF, "GUN": GOLD_A, "HAATH": GOLD_A, "GALE": hexc("#69F0AE"),
    "NIYAM": GOLD_A, "SAPNE": hexc("#69F0AE"),
})

FY = FEET + 10
PEOPLE = {
    "saathi": dict(skin=hexc("#C08A60"), shirt=hexc("#7A3B4E"), shirt_d=hexc("#4A1F2E"), pant=hexc("#3A3630")),
    "ravi": dict(skin=hexc("#D8A378"), shirt=hexc("#3E8E6A"), shirt_d=hexc("#1F5A40"), pant=hexc("#2E3A52")),
}


# =============================================================================
# People and props
# =============================================================================
def cup(ctx, x, y, s=1.0, ang=0.0, steam=0.0, t=0.0):
    """Clay kulhad of tea."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    _grad_poly(ctx, [(-24, -30), (24, -30), (17, 28), (-17, 28)], hexc("#D08050"), hexc("#8A4622"), 0, -30, 0, 28, k=0.04)
    ell(ctx, 0, -30, 24, 7)
    rgba(ctx, hexc("#7A4A22"))
    ctx.fill()
    if steam > 0:
        for i in range(2):
            q = (t * 0.7 + i * 0.5) % 1.0
            ctx.move_to(-8 + i * 16, -40 - 50 * q)
            ctx.curve_to(-18 + i * 16, -54 - 50 * q, 2 + i * 16, -66 - 50 * q, -8 + i * 16, -80 - 50 * q)
            rgba(ctx, (1, 1, 1), 0.45 * steam * (1 - q))
            ctx.set_line_width(4)
            ctx.stroke()
    ctx.restore()


def friend(ctx, x, y, s, t, who="ravi", pose="stand", mood="calm", flip=False, a=1.0, cups=0, lean=0.0):
    """Ravi (green shirt, glasses, backpack strap) or the gossiping saathi (maroon shirt, moustache).
    Poses: stand, whisper (hand at the mouth), mock (arm flung out), tea (both hands forward), hug (arm out to the
    right, around a shoulder)."""
    c = PEOPLE[who]

    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        ctx.rotate(lean)
        for sx in (-32, 32):
            _anat_leg(ctx, sx, -430, sx * 1.1, -230, sx * 1.12, -14, c["skin"], c["pant"])
        b = 3 * math.sin(t * 2.0)
        _grad_poly(ctx, [(-86, -700 + b), (-36, -724 + b), (36, -724 + b), (86, -700 + b), (62, -430), (-62, -430)],
                   c["shirt"], c["shirt_d"], -50, -720, 60, -435, k=0.1)
        line(ctx, [(-22, -724), (0, -690), (22, -724)], c["shirt_d"], 6)
        line(ctx, [(0, -690), (0, -440)], c["shirt_d"], 3)
        for k in range(5):
            circle(ctx, 0, -660 + 48 * k, 3.5, hexc("#F2EDE0"))
        if who == "ravi":                                       # backpack straps
            for sx in (-52, 52):
                line(ctx, [(sx, -712), (sx * 1.12, -520)], hexc("#2A2E3E"), 14)
        Ls, Rs = (-86, -688), (86, -688)
        kw = dict(sleeve_col=c["shirt"])
        rest_l, rest_r = (-114, -565, -98, -455), (114, -565, 98, -455)
        left, right = rest_l, rest_r
        if pose == "whisper":
            right = (132, -640, 62, -768)
        elif pose == "mock":
            w = 16 * math.sin(t * 7)
            right, left = (150, -640, 214, -742 + w), (-136, -600, -58, -600)
        elif pose == "tea":
            left, right = (-118, -580, -64, -560), (118, -580, 64, -560)
        elif pose == "hug":
            right = (176, -676, 262, -664)
        _anat_arm(ctx, *Ls, *left, c["skin"], **kw)
        _anat_arm(ctx, *Rs, *right, c["skin"], **kw)
        if pose == "tea":
            if cups >= 1:
                cup(ctx, -64, -596, 1.1, steam=1.0, t=t)
            if cups >= 2:
                cup(ctx, 64, -596, 1.1, steam=1.0, t=t)
        _adult_head(ctx, t, c["skin"], hexc("#1A1210"), mood=mood)
        if who == "ravi":                                       # glasses
            for side in (-1, 1):
                rrect(ctx, side * 19 - 15, -820, 30, 23, 8)
                rgba(ctx, hexc("#1A1A22"))
                ctx.set_line_width(3)
                ctx.stroke()
            line(ctx, [(-4, -812), (4, -812)], hexc("#1A1A22"), 3)
        else:                                                   # moustache
            smooth(ctx, [(-20, -768), (0, -776), (20, -768), (0, -770)], k=0.2)
            rgba(ctx, hexc("#1A1210"))
            ctx.fill()
        if pose in ("whisper", "mock"):
            ell(ctx, 0, -762, 9, 3 + 5 * abs(math.sin(t * 9)))
            rgba(ctx, hexc("#5A1A18"))
            ctx.fill()
        ctx.restore()

    group(ctx, a, draw)


def laugh_mouth(ctx, x, y, s, t, u):
    """Open laughing mouth drawn over Ankit's face (rig feet at x, y)."""
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    h = (9 + 4 * math.sin(t * 14)) * u
    ctx.move_to(-17, -770)
    ctx.curve_to(-8, -773, 8, -773, 17, -770)
    ctx.curve_to(12, -768 + h * 1.6, -12, -768 + h * 1.6, -17, -770)
    ctx.close_path()
    rgba(ctx, hexc("#5E1A18"))
    ctx.fill()
    line(ctx, [(-12, -769), (12, -769)], (1, 1, 1), 4)
    ctx.restore()


def whisper_smoke(ctx, x0, y0, x1, y1, t, a=1.0):
    """Dark red wisps of gossip drifting from one mouth to the other ear."""
    for i in range(14):
        q = (t * 0.55 + i / 14) % 1.0
        px = lerp(x0, x1, q)
        py = lerp(y0, y1, q) - 12 * math.sin(math.pi * q) + 8 * math.sin(i * 2 + t * 3)
        circle(ctx, px, py, 12 + 12 * math.sin(math.pi * q), hexc("#8E1B2E"), 0.45 * a * math.sin(math.pi * q))


# =============================================================================
# Backgrounds
# =============================================================================
def _tapri_bg(ctx, t, mood="evening", diya=1.0):
    """Street tea stall at dusk: tree, city, counter with kettle and stove, Kanha's picture with a diya on its shelf."""
    stops = {"evening": ((0, "#2E2A5A"), (0.45, "#A8566A"), (1, "#FFB87A")),
             "cold": ((0, "#151A34"), (0.5, "#3A3A5E"), (1, "#7A5A66")),
             "gold": ((0, "#5A4A8A"), (0.45, "#E88A5A"), (1, "#FFE0A0"))}[mood]
    g = cairo.LinearGradient(0, 0, 0, 1060)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    if mood != "cold":
        glow(ctx, 330, 860, 360, GOLD_A, 0.4)
        circle(ctx, 330, 850, 60, hexc("#FFE6B0"), 0.95)
    for i in range(10):                                         # city skyline
        bh = 130 + 190 * rnd(i, 4)
        bx = -80 + i * 124
        rgba(ctx, hexc("#3A2C4A") if mood != "cold" else hexc("#1C1E34"))
        ctx.rectangle(bx, 1030 - bh, 112, bh + 20)
        ctx.fill()
        for r in range(int(bh // 52)):
            for c in range(3):
                if rnd(i * 9 + r, c) > 0.5:
                    rgba(ctx, hexc("#FFD27A"), 0.6)
                    ctx.rectangle(bx + 16 + 32 * c, 1046 - bh + 52 * r, 16, 24)
                    ctx.fill()
    g = cairo.LinearGradient(0, 1020, 0, H)                     # street
    g.add_color_stop_rgb(0, *hexc("#7A5E54" if mood != "cold" else "#3A3644"))
    g.add_color_stop_rgb(1, *hexc("#241A1C"))
    ctx.set_source(g)
    ctx.rectangle(-80, 1030, W + 160, H)
    ctx.fill()
    line(ctx, [(-80, 1034), (W + 80, 1034)], hexc("#C8A890"), 5, 0.5)
    # Stall on the right
    rrect(ctx, 640, 590, 440, 450, 6)
    rgba(ctx, hexc("#4A2E24"))
    ctx.fill()
    for px in (640, 1066):
        rrect(ctx, px, 560, 18, 560, 4)
        rgba(ctx, hexc("#6A4428"))
        ctx.fill()
    for i in range(8):                                          # striped awning
        x0, x1 = 600 + i * 64, 664 + i * 64
        ctx.move_to(x0 + 14, 500)
        ctx.line_to(x1 + 14, 500)
        ctx.line_to(x1, 590)
        ctx.curve_to(x1 - 10, 616, x0 + 10, 616, x0, 590)
        ctx.close_path()
        rgba(ctx, hexc("#D8592E") if i % 2 else hexc("#F6E6C8"))
        ctx.fill()
    rrect(ctx, 668, 735, 390, 12, 3)                            # shelf with glasses
    rgba(ctx, hexc("#8A5A34"))
    ctx.fill()
    for i in range(5):
        cup(ctx, 700 + 44 * i, 708, 0.8)
    rrect(ctx, 936, 634, 92, 100, 8)                            # Kanha's framed picture
    rgba(ctx, GOLD_A)
    ctx.fill()
    ctx.save()
    rrect(ctx, 943, 641, 78, 86, 5)
    ctx.clip()
    rgba(ctx, hexc("#1E2A5E"))
    ctx.paint()
    adult_krishna(ctx, 982, 826, 0.185, t, pose="flute")
    ctx.restore()
    glow(ctx, 982, 690, 120, GOLD_A, 0.4 * diya)
    if diya > 0.05:
        dv.diya(ctx, 900, 728, 0.42, t, a=diya)
    _grad_poly(ctx, [(624, 930), (1120, 930), (1120, 1120), (640, 1120)], hexc("#A8693A"), hexc("#5A3018"), 0, 930, 0, 1120,
               k=0.01)
    line(ctx, [(620, 930), (1120, 930)], hexc("#D89A60"), 12)
    rrect(ctx, 930, 902, 110, 24, 6)                            # stove
    rgba(ctx, hexc("#2A2A30"))
    ctx.fill()
    for i in range(5):
        fh = 14 + 7 * math.sin(t * 13 + i * 2)
        smooth(ctx, [(942 + 20 * i, 902), (948 + 20 * i, 902 - fh), (956 + 20 * i, 902)], k=0.1)
        rgba(ctx, hexc("#FF9A3C"), 0.9)
        ctx.fill()
    ell(ctx, 985, 850, 52, 40)                                  # kettle
    rgba(ctx, hexc("#B8BEC8"))
    ctx.fill()
    line(ctx, [(938, 846), (906, 820)], hexc("#B8BEC8"), 14)
    ctx.new_sub_path()
    ctx.arc(985, 818, 36, math.pi, 0)
    rgba(ctx, hexc("#4A4E58"))
    ctx.set_line_width(7)
    ctx.stroke()
    for i in range(3):
        q = (t * 0.5 + i / 3) % 1.0
        circle(ctx, 900 - 20 * q, 806 - 120 * q, 10 + 20 * q, (1, 1, 1), 0.22 * (1 - q))


def _gita_bg(ctx, t, clear):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c1, c2 in ((0.0, "#120A1E", "#2A1E5A"), (0.45, "#2E1226", "#8A5A5E"), (0.65, "#3A1A22", "#F2B866"),
                       (1.0, "#120A10", "#3A2418")):
        a1, a2 = hexc(c1), hexc(c2)
        g.add_color_stop_rgb(at, *(lerp(a1[i], a2[i], clear) for i in range(3)))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    for i in range(12):
        ang = -math.pi + i * math.pi / 11 + 0.03 * math.sin(t)
        ctx.move_to(540, 1010)
        ctx.line_to(540 + 1300 * math.cos(ang), 1010 + 1300 * math.sin(ang))
        ctx.line_to(540 + 1300 * math.cos(ang + 0.1), 1010 + 1300 * math.sin(ang + 0.1))
        ctx.close_path()
        rgba(ctx, GOLD_A, 0.14 * clear)
        ctx.fill()
    for i in range(34):
        circle(ctx, (i * 137) % W, (i * 263 - t * 30) % 1100, 2 + i % 3, hexc("#FFF4D0"), (0.2 + 0.5 * clear) * rnd(i, 2))
    ctx.rectangle(-80, FEET - 60, W + 160, H)
    rgba(ctx, hexc("#2A1A1E"))
    ctx.fill()


def open_gita(ctx, x, y, s, t, u):
    """Open Gita on a carved stand, pages glowing (no writing: text on screen is only subtitles)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -60, 260, GOLD_A, 0.35 + 0.45 * u)
    for side in (-1, 1):
        line(ctx, [(side * 84, 130), (-side * 50, -4)], hexc("#7A4A22"), 18)
    for side in (-1, 1):
        _grad_poly(ctx, [(0, -2), (side * 60, -34), (side * 150, -24), (side * 150, 10), (side * 60, 4), (0, 30)],
                   hexc("#9E2A2A"), hexc("#6A1616"), 0, -30, 0, 30, k=0.06)
        _grad_poly(ctx, [(0, -12), (side * 60, -46), (side * 140, -36), (side * 140, -8), (side * 60, -14), (0, 16)],
                   hexc("#FFF6DC"), hexc("#E8CE98"), 0, -46, 0, 16, k=0.06)
        for k in range(3):
            line(ctx, [(side * 26, -16 + 8 * k), (side * 70, -34 + 8 * k), (side * 124, -28 + 7 * k)], hexc("#B89A6A"), 2.2)
    ctx.restore()


def _path_bg(ctx, t):
    """Tomorrow's niyam: sunrise ridge path climbing to a saffron flag."""
    g = cairo.LinearGradient(0, 0, 0, 1180)
    for at, c in ((0, "#2E4A8A"), (0.5, "#F2A070"), (1, "#FFE6B0")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    glow(ctx, 800, 620, 460, GOLD_A, 0.6)
    circle(ctx, 800, 640, 84, hexc("#FFF2C8"))
    for base, col, amp in ((900, "#9A7A9A", 110), (990, "#6E5680", 80)):
        ctx.move_to(-80, H)
        for xx in range(-80, W + 121, 30):
            ctx.line_to(xx, base - amp * abs(math.sin(xx / 170 + base)))
        ctx.line_to(W + 120, H)
        ctx.close_path()
        rgba(ctx, hexc(col))
        ctx.fill()
    _grad_poly(ctx, [(-120, H), (-120, 1180), (260, 1165), (470, 1090), (640, 1010), (800, 940), (1200, 925), (1200, H)],
               hexc("#6A7A4A"), hexc("#2A2E20"), 0, 925, 0, 1300, k=0.06)
    smooth(ctx, [(-120, 1196), (260, 1182), (470, 1106), (640, 1026), (800, 956)], closed=False)
    rgba(ctx, hexc("#E8C890"), 0.8)
    ctx.set_line_width(20)
    ctx.stroke()


def path_y(x):
    pts = ((-120, 1185), (260, 1172), (470, 1096), (640, 1016), (800, 946), (1200, 932))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return lerp(y0, y1, (x - x0) / (x1 - x0))
    return pts[-1][1]


# =============================================================================
# Scenes
# =============================================================================
def stop_krishna(ctx, x, s, t, a, pose="command"):
    golden_krishna(ctx, x, s, t, a=a, flip=True, pose=pose)


class Roka(Cued):
    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.5)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_in_out(clamp((t - b["k"]) / 0.5))
        _tapri_bg(ctx, t, "evening")
        _contact_shadow(ctx, 190, FEET, a=0.45)
        _contact_shadow(ctx, 440, FEET, a=0.45)
        stop_krishna(ctx, 880, 0.71, t, a=0.85 + 0.15 * u)
        startled = u > 0.4
        ankit(ctx, 440 - 14 * u, FY, 0.78, t, pose="stand", mood="sad" if startled else "calm")
        friend(ctx, 200 + 8 * math.sin(t * 3), FY, 0.78, t, who="saathi", pose="whisper", mood="angry", lean=0.05)
        whisper_smoke(ctx, 255, 585, 400, 560, t, a=1 - 0.9 * u)
        if u > 0:                                               # ring of light from his raised hand
            for k in range(2):
                q = clamp((t - b["k"] - 0.2 * k) / 0.9)
                if 0 < q < 1:
                    ctx.new_sub_path()
                    ctx.arc(720, 660, 30 + 210 * q, 0, math.tau)
                    rgba(ctx, GOLD_A, 0.8 * (1 - q))
                    ctx.set_line_width(9)
                    ctx.stroke()
        _film_grain(ctx, t)
        hook_text(ctx, t, "KRISHNA NE ANKIT KO", "KYUN ROKA?", y=212)


class Hansi(Cued):
    def beats(self, d):
        return {"b": self.cue("BURAI", 0.2), "h": self.cue("ANKIT", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["b"], "pop"), (b["h"] + 0.3, "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        h = clamp((t - b["h"] - 0.1) / 0.3)
        ctx.save()
        z = 1.22 + 0.05 * clamp(t / max(d, 0.5))
        ctx.translate(540, 1130)
        ctx.scale(z, z)
        ctx.translate(-560, -1130)
        _tapri_bg(ctx, t, "evening", diya=1 - 0.75 * h)         # the diya by Kanha's picture dims
        _contact_shadow(ctx, 370, FEET, a=0.45)
        _contact_shadow(ctx, 690, FEET, a=0.45)
        friend(ctx, 370, FY, 0.76, t, who="saathi", pose="mock", mood="calm", lean=0.03 * math.sin(t * 5))
        bob = 9 * abs(math.sin(t * 10)) * h
        ankit(ctx, 690, FY - bob, 0.76, t, pose="stand", mood="calm")
        laugh_mouth(ctx, 690, FY - bob, 0.76, t, h)
        whisper_smoke(ctx, 425, 590, 640, 570, t, a=0.9)
        ctx.restore()
        _film_grain(ctx, t)


class Bansuri(Cued):
    def beats(self, d):
        return {"f": self.cue("BANSURI", 0.2), "m": self.cue("MUDKAR", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(b["f"], "shimmer"), (b["m"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        f = ease_in_out(clamp((t - b["f"] + 0.25) / 0.5))
        turn = clamp((t - b["m"]) / 0.35)
        _tapri_bg(ctx, t, "evening")
        glow(ctx, 330, 600, 420, GOLD_A, 0.5 * f)
        if f > 0.02:                                            # Kanha in the evening sky, flute at his lips
            group(ctx, 0.9 * f, lambda: adult_krishna(ctx, 300, 1010, 0.66, t, pose="flute"))
        ctx.save()                                              # soft cloud bank under his feet
        ctx.push_group()
        for i in range(7):
            ell(ctx, 90 + 72 * i, 1010 + 10 * math.sin(i * 2 + t), 74, 34)
            rgba(ctx, hexc("#FFE6C8"))
            ctx.fill()
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(0.85 * f)
        ctx.restore()
        for k in range(4):                                      # waves of music travelling to Ankit
            q = (t * 0.8 + k / 4) % 1.0
            ctx.new_sub_path()
            ctx.arc(330, 510, 60 + 420 * q, -0.5, 0.75)
            rgba(ctx, GOLD_A, 0.6 * f * (1 - q))
            ctx.set_line_width(7)
            ctx.stroke()
        _contact_shadow(ctx, 800, FEET, a=0.45)
        sx = abs(1 - 2 * turn) * 0.75 + 0.25 if 0 < turn < 1 else 1.0   # quick body turn
        ctx.save()
        ctx.translate(800, 0)
        ctx.scale(sx, 1)
        ankit(ctx, 0, FY, 0.80, t, pose="stand" if turn < 0.5 else "reach", reach=0.4, flip=turn >= 0.5,
              mood="calm" if turn < 0.5 else "sad")
        ctx.restore()
        _film_grain(ctx, t)


class Ravi(Cued):
    def beats(self, d):
        return {"s": self.cue("RAVI", 0.2) + 0.55}

    def events(self, d):
        s = self.beats(d)["s"]
        return [(0.05, "boom"), (s + 0.42, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        fall = clamp((t - b["s"]) / 0.42)
        ctx.save()
        z = 1.0 + 0.10 * ease_in_out(clamp(t / max(d, 0.5)))    # slow push in on Ravi
        ctx.translate(420, 1120)
        ctx.scale(z, z)
        ctx.translate(-420, -1120)
        _tapri_bg(ctx, t, "cold")
        stop_krishna(ctx, 620, 0.50, t, a=0.30, pose="flute")
        _contact_shadow(ctx, 880, FEET - 40, rx=80, a=0.4)
        ankit(ctx, 880, FY - 40, 0.62, t, pose="stressed" if fall >= 1 else "stand", mood="sad")
        glow(ctx, 350, 720, 320, hexc("#C8D8FF"), 0.35)
        _contact_shadow(ctx, 350, FEET, rx=110, a=0.5)
        friend(ctx, 350, FY, 0.80, t, who="ravi", pose="tea", mood="sad", cups=2 if fall <= 0 else 1)
        if fall > 0:
            cx, cy0, cy1 = 350 + 64 * 0.8, FY - 596 * 0.8, FEET - 16
            if fall < 1:
                cup(ctx, cx + 30 * fall, lerp(cy0, cy1, fall ** 2), 0.88, ang=2.2 * fall)
            else:
                ell(ctx, cx + 40, FEET + 2, 74, 13)
                rgba(ctx, hexc("#6A3E1C"), 0.85)
                ctx.fill()
                for i in range(5):
                    ctx.save()
                    ctx.translate(cx + 2 + 22 * i, FEET - 8 - 6 * (i % 2))
                    ctx.rotate(i * 1.1)
                    _grad_poly(ctx, [(-11, -8), (10, -6), (4, 10)], hexc("#D08050"), hexc("#8A4622"), 0, -8, 0, 10, k=0.02)
                    ctx.restore()
        tear = clamp((t - b["s"] - 0.45) / 0.8)
        if tear > 0:
            circle(ctx, 350 - 20 * 0.8, FY - 792 * 0.8 + 26 * tear, 5, hexc("#CFE8FF"), 0.95)
        ctx.restore()
        _film_grain(ctx, t)


class Geeta(Cued):
    def beats(self, d):
        return {"g": self.cue("GEETA", 0.1), "c": self.cue("CHUGLI", d * 0.4)}

    def events(self, d):
        b = self.beats(d)
        return [(b["g"], "ghanti"), (b["c"] + 0.3, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        clear = ease_in_out(clamp((t - b["g"]) / 0.6))
        away = ease_in_out(clamp((t - b["c"] - 0.1) / 0.9))
        _gita_bg(ctx, t, 0.35 + 0.65 * clear)
        glow(ctx, 790, 700, 420, GOLD_A, 0.5)
        _contact_shadow(ctx, 800, FEET, a=0.35)
        _contact_shadow(ctx, 250, FEET, a=0.45)
        adult_krishna(ctx, 800, FY, 0.80, t, pose="bless", flip=True)
        open_gita(ctx, 525, 1030, 0.82, t, clear)
        for i in range(22):                                     # gossip smoke around Ankit's head blows apart
            ang = i * 2.4 + t * 0.8
            r = 90 + 60 * rnd(i, 1) + 420 * away * (0.5 + rnd(i, 2))
            circle(ctx, 250 + r * math.cos(ang), 560 + 0.8 * r * math.sin(ang), 26 + 18 * rnd(i, 3), hexc("#6E1526"),
                   0.42 * (1 - away))
        ankit(ctx, 250, FY, 0.76, t, pose="namaste" if away > 0.5 else "stand", mood="calm" if away > 0.5 else "sad")
        sparkle_burst(ctx, 525, 960, clamp((t - b["g"]) / 0.8), n=16, r=240)
        _film_grain(ctx, t)


class Gale(Cued):
    def beats(self, d):
        return {"h": self.cue("HAATH", 0.2), "g": self.cue("GALE", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["h"], "soft_thud"), (b["g"] + 0.2, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = ease_in_out(clamp((t - b["g"]) / 0.55))
        _tapri_bg(ctx, t, "gold")
        stop_krishna(ctx, 860, 0.74, t, a=0.35 + 0.5 * g, pose="bless")
        ax, rx = lerp(600, 480, g), lerp(190, 285, g)
        _contact_shadow(ctx, ax, FEET, a=0.45)
        _contact_shadow(ctx, rx, FEET, a=0.45)
        ankit(ctx, ax, FY, 0.77, t, pose="stand" if g > 0.5 or t < b["h"] - 0.15 else "namaste",
              mood="sad" if g < 0.4 else "calm")
        friend(ctx, rx, FY, 0.77, t, who="ravi", pose="hug" if g > 0.35 else "stand", mood="sad" if g < 0.3 else "calm",
               lean=0.03 * g)
        sparkle_burst(ctx, 385, 620, clamp((t - b["g"] - 0.35) / 0.8), n=18, r=270)
        dv.petals(ctx, t, n=24, seed=14, a=0.85 * g)
        _film_grain(ctx, t)


class Kal(Cued):
    def beats(self, d):
        return {"s": self.cue("SAPNE", d * 0.4)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["s"], "shimmer")]

    def draw(self, ctx, t, d):
        _path_bg(ctx, t)
        fx, fy = 985, 936                                       # saffron flag on the summit
        line(ctx, [(fx, fy), (fx, fy - 330)], hexc("#6A4424"), 9)
        ctx.move_to(fx, fy - 326)
        for k in range(9):
            ctx.line_to(fx - 16 * k, fy - 326 + 8 * k + 8 * math.sin(t * 8 + k * 0.8) * k / 8)
        ctx.line_to(fx, fy - 204)
        ctx.close_path()
        rgba(ctx, SAFF)
        ctx.fill()
        glow(ctx, 800, 660, 330, GOLD_A, 0.5)
        group(ctx, 0.92, lambda: adult_krishna(ctx, 800, 952, 0.56, t, pose="bless", flip=True))
        k = clamp(t / max(d, 0.5))
        x = lerp(170, 470, k)
        ctx.save()
        ctx.translate(0, path_y(x) + 6 - FEET)
        _contact_shadow(ctx, x, FEET, rx=70, a=0.4)
        ankit_body(ctx, x, 0.62, t, walk=1.0, mood="calm")
        ctx.restore()
        _film_grain(ctx, t)
        if t > d - 0.42:
            ctx.push_group()
            SCENE_CLASSES["roka"]().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.42)) / 0.42))


SCENES = [Roka, Hansi, Bansuri, Ravi, Geeta, Gale, Kal]
SCENE_CLASSES = {"roka": Roka, "hansi": Hansi, "bansuri": Bansuri, "ravi": Ravi, "geeta": Geeta, "gale": Gale,
                 "kal": Kal}

UPLOAD = {
    "titles": [
        "Krishna Ne Ankit Ko Chugli Sunne Se Kyun Roka? | Geeta Niyam 14 #shorts",
        "Dost Ki Burai Par Hansa... Phir Krishna Ki Bansuri Baji | Geeta Niyam 14 #shorts",
        "Chugli Sunna Bhi Galat Hai? Krishna Ka Jawab | Geeta Niyam 14 #shorts",
    ],
    "thumb_text": "KYUN ROKA?",
    "queries": ["chugli geeta krishna", "doosron ki burai sunna geeta", "geeta niyam 14"],
    "description": (
        "Chai par saathi ne Ravi ki burai ki aur Ankit bhi hans pada. Tabhi Shri Krishna ki bansuri baji, aur Ankit ne "
        "mudkar dekha to Ravi sab sun raha tha. Bhagavad Gita (16.2) mein 'apaishunam', yaani peeth peeche kisi ki "
        "burai na karna, daivi gunon mein gina gaya hai.\n\n"
        "Aaj ka niyam: aaj kisi ki peeth peeche burai na karein, aur koi kare to baat badal dein.\n\n"
        "28 Din, 28 Geeta Niyam - Day 14. Kalpanik prerak katha: Ankit aur Ravi kalpanik kirdaar hain.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!"
    ),
    "tags": [
        "geeta niyam", "28 din 28 geeta niyam", "chugli", "doosron ki burai", "krishna ka jawab", "geeta gyan",
        "bhagavad gita 16.2", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#Krishna"],
    "pinned_comment": (
        "Day 14 haajiri 🙏 Koi aapke saamne dost ki burai kare to kya sahi hai: usi waqt TOK DENA, ya CHUPCHAP HAT JAANA? "
        "Apna jawab 'Radhe Radhe' ke saath likho!"
    ),
}


def thumbnail(ctx):
    _tapri_bg(ctx, 0.5, "evening")
    stop_krishna(ctx, 860, 0.74, 0.5, a=1.0)
    ankit(ctx, 440, FY, 0.80, 0.5, pose="stand", mood="sad")
    friend(ctx, 190, FY, 0.80, 0.5, who="saathi", pose="whisper", mood="angry", lean=0.05)
    whisper_smoke(ctx, 255, 575, 395, 550, 0.5, a=1.0)
    hook_text(ctx, 0.0, "KRISHNA NE", "KYUN ROKA?", y=175)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
