"""Ram Naam Ka Pathar (Karm Aur Kripa): a flood washes away a young man's small shop, but the stone with Ram ji's
name keeps floating; when the water goes down he sits crying in the mud, the same stone drifts to his feet, he
picks it up and rebuilds the shop brick by brick; on the first day he lights a diya and Shri Ram smiles on the
stone (Ram Setu echo, ~24 s, 6 scenes). Kalpanik prerak katha.

Usage (from SanatanKatha/):
  python make.py ram_pathar --preview
  python make.py ram_pathar --kiki-split --check-voice
  python make.py ram_pathar --engine files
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
from core.devta import smooth, ink, ell, limb, hand, eye, place, group, shade, sheen  # noqa: F401

from kathas.daadi_morpankh import boy, GOLDEN, FEET, JEANS
from kathas.papa_karz import ram_photo, ram_light
from kathas.ram_hanuman import shri_ram
from kathas.eklavya_krishna import sparkle_burst

TOPIC = "KARM AUR KRIPA RAM NAAM KA PATHAR BAADH DUKAN BAH GAYI TAIRTA PATTHAR EENT PAR EENT"
OUTPUTS = {"edge": "ram_pathar_short.mp4"}
MUSIC_STYLE = "tension"   # flood + struggle, turns devotional at the payoff; papa_se_lada pulse 88
MUSIC_BPM = 104           # >= 6 BPM away from every recent katha (mahadev_kuan 94, 96s)
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22           # same breath settings as papa_se_lada (27 Nov)
MAX_GAP = 0.25
SCENE_WHOOSH = False
SFX_SCALE = 0.5

BS = 0.72                 # the young shopkeeper
MUD = hexc("#5A4128")
WATER = hexc("#6E5A3C")
STONE = hexc("#8C8A86")
SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - no scripture or real-event claim; labelled in the description.",
    "Valmiki Ramayana, Yuddha Kanda: the vanar sena builds the setu to Lanka with stones and rocks; the popular "
    "telling that stones marked with Shri Ram's name floated is a folk/bhakti tradition (noted as such).",
    "Shri Ram's form (mukut without mor-pankh, Kodanda bow, saffron) follows common Ramayana iconography.",
]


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
def ram_stone(ctx, x, y, s, t, ang=0.0, glow_a=0.5, face=0.0, wet=0.0):
    """The stone with Ram ji's name painted in saffron (a diegetic inscription, drawn with a Devanagari font so it
    never shows tofu). face 0..1 = Shri Ram's smiling face appears on the stone (the payoff)."""
    if glow_a > 0:
        glow(ctx, x, y, 170 * s, GOLDEN, glow_a * (0.8 + 0.2 * math.sin(t * 3)))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    smooth(ctx, [(-120, 10), (-104, -52), (-40, -84), (46, -80), (112, -40), (124, 20), (80, 62), (-70, 64)], k=0.18)
    g = cairo.RadialGradient(-30, -40, 10, 0, 0, 140)
    g.add_color_stop_rgb(0, *shade(STONE, 1.25))
    g.add_color_stop_rgb(1, *shade(STONE, 0.7))
    ctx.set_source(g)
    ctx.fill_preserve()
    rgba(ctx, shade(STONE, 0.45))
    ctx.set_line_width(5)
    ctx.stroke()
    for k in range(7):                                       # pores of a pumice-like setu stone
        circle(ctx, -80 + 26 * k, -30 + 50 * rnd(k, 4), 4 + 3 * rnd(k, 2), shade(STONE, 0.6), 0.6)
    if face > 0:                                             # Shri Ram's face appears in golden light
        ctx.save()
        smooth(ctx, [(-104, 6), (-90, -46), (-36, -72), (40, -68), (98, -34), (108, 16), (70, 50), (-60, 52)], k=0.18)
        ctx.clip()
        g2 = cairo.RadialGradient(0, -10, 10, 0, -10, 130)
        g2.add_color_stop_rgba(0, *GOLD_HI, face)
        g2.add_color_stop_rgba(1, *GOLD, face * 0.85)
        ctx.set_source(g2)
        ctx.paint()
        group(ctx, face, lambda: shri_ram(ctx, 0, 303, 0.45, t, pose="bless"))
        ctx.restore()
    ta = 1.0 - face
    ctx.select_font_face("Nirmala UI", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(78)
    ext = ctx.text_extents("राम")
    ctx.move_to(-ext.width / 2 - ext.x_bearing, 30 if face <= 0 else 52)
    ctx.text_path("राम")
    rgba(ctx, hexc("#7A2A08"), 0.6 * ta)
    ctx.set_line_width(6)
    ctx.stroke_preserve()
    rgba(ctx, hexc("#FF7A12"), ta)
    ctx.fill()
    if wet > 0:
        sheen(ctx, -50, -50, 50, 18, 0.25 * wet)
    ctx.restore()


def water_surface(ctx, y, t, a=0.92, flow=1.0, x0=-160, x1=W + 160):
    """Muddy flood water with moving waves."""
    ctx.move_to(x0, H + 200)
    for x in range(int(x0), int(x1) + 1, 30):
        ctx.line_to(x, y + 14 * math.sin(x / 70 - t * 4 * flow) + 7 * math.sin(x / 29 + t * 3))
    ctx.line_to(x1, H + 200)
    ctx.close_path()
    g = cairo.LinearGradient(0, y - 20, 0, H)
    g.add_color_stop_rgba(0, *shade(WATER, 1.25), a)
    g.add_color_stop_rgba(1, *shade(WATER, 0.55), a)
    ctx.set_source(g)
    ctx.fill()
    for k in range(14):                                      # foam streaks moving downstream
        fx = (k * 173 + t * 160 * flow) % (W + 300) - 150
        fy = y + 30 + 300 * rnd(k, 9)
        line(ctx, [(fx, fy), (fx + 60 + 40 * rnd(k, 3), fy + 4)], hexc("#D8C8A8"), 4, 0.5)


def rain(ctx, t, a=0.5, n=70):
    for k in range(n):
        rx = (k * 97 + t * 180) % (W + 200) - 100
        ry = (k * 211 + t * 1500) % (H + 200) - 100
        line(ctx, [(rx, ry), (rx - 14, ry + 50)], hexc("#B8C8DC"), 3, a)


def crate(ctx, x, y, ang, s=1.0, c="#B07A3A"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    rrect(ctx, -60, -46, 120, 92, 6)
    ink(ctx, hexc(c), 4)
    for k in (-1, 1):
        line(ctx, [(-56, 20 * k), (56, 20 * k)], shade(hexc(c), 0.6), 4)
    ctx.restore()


def sack(ctx, x, y, ang, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    smooth(ctx, [(-50, 40), (-56, -20), (-30, -60), (30, -60), (56, -20), (50, 40)], k=0.2)
    ink(ctx, hexc("#D8C49A"), 4)
    line(ctx, [(-24, -56), (24, -56)], hexc("#8A6A3A"), 5)
    ctx.restore()


def street_sky(ctx, t, mood="storm"):
    """Small-town lane sky: storm (flood), grey (after), dawn (rebuild), morning (new shop)."""
    stops = {
        "storm": ("#1E2430", "#38424E", "#5A5E62", "#2A2A2A"),
        "grey": ("#5A6472", "#8A929A", "#B4A88E", "#5A4A38"),
        "dawn": ("#3A3A6A", "#C86A5A", "#FFB46A", "#6A4A3A"),
        "morning": ("#7EB6E8", "#BFE0F4", "#FFE2A8", "#B48A5A"),
    }[mood]
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in zip((0.0, 0.35, 0.6, 1.0), stops):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.fill()
    if mood == "storm":
        for k in range(5):                                   # heavy clouds
            ell(ctx, (k * 260 + t * 20) % (W + 400) - 200, 160 + 40 * rnd(k, 1), 260, 90)
            rgba(ctx, hexc("#141A22"), 0.7)
            ctx.fill()
        if (t % 3.1) < 0.12:                                 # lightning flicker
            ctx.rectangle(-200, -200, W + 400, H + 400)
            rgba(ctx, (1, 1, 1), 0.18)
            ctx.fill()
    elif mood in ("dawn", "morning"):
        sy = 330 if mood == "dawn" else 220
        glow(ctx, 860, sy, 260, hexc("#FFE2A0"), 0.55)
        circle(ctx, 860, sy, 70, hexc("#FFF0C4"))
    else:
        for k in range(4):
            ell(ctx, k * 300 + 60, 200 + 30 * rnd(k, 2), 240, 70)
            rgba(ctx, hexc("#C8CCD2"), 0.45)
            ctx.fill()
    # far houses with a small temple shikhara (saffron flag) on the skyline
    for i in range(10):
        bh = 140 + 140 * rnd(i, 7)
        ctx.rectangle(-160 + i * 140, 760 - bh, 132, bh + 60)
        rgba(ctx, shade(hexc(stops[1]), 0.55))
        ctx.fill()
    ctx.move_to(120, 760)
    ctx.line_to(170, 520)
    ctx.line_to(220, 760)
    ctx.close_path()
    rgba(ctx, shade(hexc(stops[1]), 0.45))
    ctx.fill()
    line(ctx, [(170, 520), (170, 450)], hexc("#3A2A1E"), 4)
    smooth(ctx, [(170, 450), (226, 466 + 6 * math.sin(t * 5)), (170, 484)], k=0.1)
    ink(ctx, SAFF, 0)


def shop(ctx, x, t, state="ruin", build=1.0, lit=0.6, frame_a=1.0):
    """The young man's small kirana shop. state: flood | ruin | build | new. build 0..1 = brick rows built."""
    top = FEET - 760
    w = 620
    if state == "build":
        rows = int(18 * build)
        for r in range(rows):                                # brick courses rising from the ground
            yy = FEET - 40 * (r + 1)
            off = 30 if r % 2 else 0
            for k in range(-1, 11):
                bx = x - w / 2 + k * 60 + off
                if bx < x - w / 2 - 20 or bx > x + w / 2 - 40:
                    continue
                rrect(ctx, bx, yy, 56, 36, 3)
                rgba(ctx, hexc("#B4523A") if (k + r) % 3 else hexc("#9A4430"))
                ctx.fill()
        if rows < 18 and build > 0:                          # the doorway opening stays empty
            pass
        ctx.rectangle(x - 170, FEET - 40 * rows, 340, 40 * rows)
        rgba(ctx, hexc("#2A1E18"))
        ctx.fill()
        if build >= 0.98:
            rrect(ctx, x - w / 2 - 40, top - 40, w + 80, 60, 8)          # roof slab
            ink(ctx, hexc("#7A7A80"), 4)
        return
    wall = {"flood": hexc("#C8B48A"), "ruin": hexc("#A89270"), "new": hexc("#F2D49A")}[state]
    rrect(ctx, x - w / 2, top, w, 760, 4)
    ink(ctx, wall, 4)
    if state in ("flood", "ruin"):
        for k in range(6):                                   # cracks
            cx = x - w / 2 + 60 + 100 * k
            line(ctx, [(cx, top + 40 + 60 * rnd(k, 1)), (cx + 20, top + 120), (cx - 10, top + 200)],
                 shade(wall, 0.6), 3)
    if state == "ruin":
        ctx.rectangle(x - w / 2, FEET - 420, w, 420)         # mud line where the water stood
        rgba(ctx, MUD, 0.55)
        ctx.fill()
        line(ctx, [(x - w / 2, FEET - 420), (x + w / 2, FEET - 420)], shade(MUD, 0.7), 6)
    # shop opening
    rrect(ctx, x - 230, top + 150, 460, 610, 4)
    rgba(ctx, hexc("#2A1E18") if state != "new" else hexc("#5A3A22"))
    ctx.fill()
    if state == "new":
        glow(ctx, x, top + 420, 300, hexc("#FFD9A0"), 0.3 * lit)
        for r in range(3):                                   # shelves with jars and packets
            yy = top + 260 + 130 * r
            line(ctx, [(x - 220, yy), (x + 220, yy)], hexc("#8A5A2E"), 10)
            for k in range(7):
                c = ("#E85A3A", "#F2B829", "#3A8A4A", "#2E6AA8")[(k + r) % 4]
                rrect(ctx, x - 200 + 60 * k, yy - 56, 40, 52, 6)
                ink(ctx, hexc(c), 2)
        ram_photo(ctx, x, top + 120, t, s=0.55, lit=lit)
        # tin awning + saffron flag
        ctx.move_to(x - w / 2 - 50, top + 40)
        ctx.line_to(x + w / 2 + 50, top + 40)
        ctx.line_to(x + w / 2 + 20, top - 50)
        ctx.line_to(x - w / 2 - 20, top - 50)
        ctx.close_path()
        rgba(ctx, hexc("#3A8A6A"))
        ctx.fill()
        for k in range(12):
            line(ctx, [(x - w / 2 - 40 + 64 * k, top + 40), (x - w / 2 - 14 + 64 * k, top - 50)],
                 hexc("#2A6A50"), 3)
        # counter
        rrect(ctx, x - 250, FEET - 260, 500, 260, 8)
        ink(ctx, hexc("#B87A3E"), 4)
        rrect(ctx, x - 270, FEET - 280, 540, 30, 6)
        ink(ctx, hexc("#8A5A2E"), 3)
        return
    # flood/ruin: broken shelves, bent shutter at the top, Ram ji's photo hanging crooked
    line(ctx, [(x - 220, top + 300), (x + 120, top + 340)], hexc("#6A4A2E"), 10)
    line(ctx, [(x + 40, top + 450), (x + 220, top + 400)], hexc("#6A4A2E"), 10)
    rrect(ctx, x - 240, top + 140, 480, 60, 4)
    ink(ctx, hexc("#6A6E74"), 3)
    for k in range(4):
        line(ctx, [(x - 230, top + 152 + 12 * k), (x + 230, top + 160 + 12 * k)], hexc("#4A4E54"), 2)
    ctx.save()
    ctx.translate(x + 130, top + 300)
    ctx.rotate(0.18)
    ram_photo(ctx, 0, 0, t, s=0.5, lit=lit)
    ctx.restore()


def mud_ground(ctx, t, wet=1.0):
    ctx.rectangle(-200, FEET - 20, W + 400, H)
    rgba(ctx, MUD)
    ctx.fill()
    for k in range(9):                                       # puddles reflecting the sky
        ell(ctx, (k * 157) % W, FEET + 40 + 160 * rnd(k, 3), 90 + 60 * rnd(k, 1), 16)
        rgba(ctx, hexc("#9AA4AE"), 0.35 * wet)
        ctx.fill()
    for k in range(8):                                       # broken bricks and debris
        rrect(ctx, (k * 211 + 40) % W, FEET + 10 + 60 * rnd(k, 8), 54, 30, 4)
        rgba(ctx, hexc("#8A4430"))
        ctx.fill()


def lane_ground(ctx, t, morning=False):
    ctx.rectangle(-200, FEET - 20, W + 400, H)
    rgba(ctx, hexc("#9A8A70") if morning else hexc("#6A5A48"))
    ctx.fill()
    for k in range(10):
        line(ctx, [(-200 + 150 * k, FEET - 10), (-300 + 150 * k, H)], hexc("#5A4A3A"), 3, 0.3)


def ground_legs(ctx, x, s, t):
    """Legs of the young man sitting in the mud: knees pulled up, jeans, white sneakers."""
    for side in (-1, 1):
        hip = (x + side * 40 * s, FEET - 110 * s)
        knee = (x + side * 120 * s, FEET - 230 * s)
        foot = (x + side * 150 * s, FEET - 30 * s)
        limb(ctx, [hip, knee, foot], JEANS, 52 * s)
        ell(ctx, foot[0] + side * 12 * s, FEET - 14 * s, 46 * s, 18 * s)
        ink(ctx, hexc("#E4DED0"))


def stream(ctx, t, y, a=0.75):
    """Thin run-off stream along the lane after the flood."""
    ctx.move_to(-200, y)
    for x in range(-200, W + 201, 30):
        ctx.line_to(x, y + 8 * math.sin(x / 50 - t * 5))
    for x in range(W + 200, -201, -30):
        ctx.line_to(x, y + 120 + 8 * math.sin(x / 60 - t * 4))
    ctx.close_path()
    rgba(ctx, hexc("#7A6A50"), a)
    ctx.fill()
    for k in range(10):
        fx = (k * 137 + t * 220) % (W + 300) - 150
        line(ctx, [(fx, y + 40 + 50 * rnd(k, 4)), (fx + 50, y + 44 + 50 * rnd(k, 4))], hexc("#D8CCB0"), 3, 0.5)


def brick(ctx, x, y, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    rrect(ctx, -46, -18, 92, 36, 4)
    ink(ctx, hexc("#B4523A"), 3)
    ctx.restore()


# =============================================================================
# Script (27 Nov rules): 6 lines, 64 words; every line action -> "to/aur" -> result; payoff (Shri Ram smiles on
# the stone) is the last story line; spoken CTA after it (CTA test, 29 Nov 12:00).
# =============================================================================
SPEC = [
    {"key": "baadh", "text": "BAADH",
     "visual": "Frame 0 = the glowing stone with Shri Ram's face; camera pulls back: flooded lane, the shop washed "
               "out, crates and sacks drift away, the stone with RAM painted on it floats and glows",
     "vo": [("build", [("बाढ़ में पूरी दुकान बह गई", "BAADH MEIN POORI DUKAAN BEH GAYI"),
                       ("पर राम नाम लिखा पत्थर", "PAR RAM NAAM LIKHA PATTHAR"),
                       ("तैरता रहा।", "TAIRTA RAHA.")], 0.04)]},

    {"key": "keechad", "text": "KEECHAD",
     "visual": "Water gone: mud everywhere, ruined shop with the mud line, Ram ji's photo hangs crooked; the young "
               "man sits in the mud and cries",
     "vo": [("low", [("पानी उतरा तो वो लड़का", "PAANI UTRA TO WO LADKA"),
                     ("कीचड़ में बैठकर रो पड़ा।", "KEECHAD MEIN BAITHKAR RO PADA.")], 0.04)]},

    {"key": "ruka", "text": "PATTHAR RUKA",
     "visual": "Close and low: a run-off stream; the same stone drifts in from the left and stops at his feet, "
               "golden shimmer, he looks down in shock",
     "vo": [("awe", [("तभी वही पत्थर बहता हुआ", "TABHI WAHI PATTHAR BEHTA HUA"),
                     ("उसके पैरों के पास", "USKE PAIRON KE PAAS"),
                     ("आकर रुका।", "AAKAR RUKA.")], 0.04)]},

    {"key": "eent", "text": "EENT PAR EENT",
     "visual": "He lifts the stone up; time-lapse dawn: he lays brick after brick, the walls rise and the roof "
               "goes on; the stone sits on the ledge glowing",
     "vo": [("build", [("उसने पत्थर उठाया", "USNE PATTHAR UTHAYA"),
                       ("और ईंट पर ईंट रखकर", "AUR EENT PAR EENT RAKHKAR"),
                       ("दुकान फिर से खड़ी की।", "DUKAAN PHIR SE KHADI KI.")], 0.04)]},

    {"key": "diya", "text": "SHRI RAM",
     "visual": "Morning, new shop: he lights a diya in front of the stone; camera pushes in, Shri Ram's face "
               "appears on the stone and smiles",
     "vo": [("awe", [("पहले दिन दीया जलाया तो", "PEHLE DIN DIYA JALAYA TO"),
                     ("पत्थर पर श्री राम", "PATTHAR PAR SHRI RAM"),
                     ("मुस्कुराते दिखे।", "MUSKURATE DIKHE.")], 0.04)]},

    {"key": "jai", "text": "JAI SHRI RAM",
     "visual": "Wide: rebuilt shop, golden translucent Shri Ram blesses, the young man folds his hands, petals; "
               "cross-fade into frame 0",
     "vo": [("punch", [("जो मानता है वो लिखे", "JO MAANTA HAI WO LIKHE"),
                       ("जय श्री राम।", "JAI SHRI RAM.")], 0.0)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "BAADH": hexc("#9AD0FF"), "BEH": hexc("#9AD0FF"), "RAM": SAFF, "PATTHAR": GOLD_HI, "TAIRTA": GOLD_HI,
    "KEECHAD": hexc("#C8A070"), "RO": hexc("#9AD0FF"), "RUKA": GOLD_HI, "WAHI": GOLD_HI, "EENT": hexc("#FF8A5A"),
    "KHADI": hexc("#9BE07A"), "DIYA": GOLD_HI, "SHRI": SAFF, "MUSKURATE": GOLD_HI, "JAI": SAFF,
})


# =============================================================================
# Scenes
# =============================================================================
class Baadh(Cued):
    def beats(self, d):
        return {"ram": self.cue("RAM", d * 0.4), "tair": self.cue("TAIRTA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["ram"], "shimmer"), (b["tair"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        pull = ease_in_out(clamp((t - 0.25) / 1.6))
        face = 1.0 - clamp(t / 0.5)                          # frame 0 = the payoff picture (loop target)
        sx = 540 + 30 * math.sin(t * 1.3)
        sy = 1010 + 12 * math.sin(t * 2.4)
        if t > b["tair"]:                                    # the stone keeps floating while the rest flows away
            sx += 40 * (t - b["tair"])
        cam_begin(ctx, lerp(sx, W / 2, pull), lerp(sy, H * 0.55, pull), lerp(2.6, 1.0, pull), W / 2, H * 0.5)
        street_sky(ctx, t, "storm")
        shop(ctx, 540, t, "flood", lit=0.5)
        wy = FEET - 300
        for k in range(5):                                   # goods washing out of the shop and away
            fx = (k * 260 + t * 120) % (W + 400) - 200
            fy = wy + 20 + 20 * math.sin(t * 2 + k)
            if k % 2:
                crate(ctx, fx, fy, 0.3 * math.sin(t + k), 0.9)
            else:
                sack(ctx, fx, fy, 0.4 * math.sin(t * 1.3 + k), 0.9)
        boy(ctx, 900, FEET, BS, t, pose="drop", mood="cry", look=(-0.8, 0.3), flip=True)
        water_surface(ctx, wy, t, a=0.94)
        ram_stone(ctx, sx, sy, 0.75, t, ang=0.08 * math.sin(t * 2), glow_a=0.35 + 0.4 * clamp((t - b["ram"]) / 0.5),
                  face=face, wet=1.0)
        rain(ctx, t, a=0.45)
        cam_end(ctx)


class Keechad(Cued):
    def beats(self, d):
        return {"ro": self.cue("RO", d * 0.7)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["ro"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        z = lerp(1.05, 1.25, ease_in_out(clamp(t / max(d, 0.5))))
        cam_begin(ctx, 430, FEET - 150, z, W / 2, H * 0.5)
        street_sky(ctx, t, "grey")
        shop(ctx, 540, t, "ruin", lit=0.6)
        mud_ground(ctx, t)
        crate(ctx, 140, FEET + 30, -0.5, 0.9, "#7A5A3A")
        sack(ctx, 930, FEET + 20, 0.6, 0.9)
        cry = t > b["ro"]
        sink = ease_out_cubic(clamp(t / 0.8))
        y = FEET + lerp(0, 0, sink)
        glow(ctx, 360, FEET - 360, 260, hexc("#FFE8C0"), 0.25)
        boy(ctx, 360, y, BS, t, pose="tired" if cry else "drop", mood="cry" if cry else "low",
            look=(0.0, 0.5), seated=True)
        ground_legs(ctx, 360, BS, t)
        cam_end(ctx)


class Ruka(Cued):
    def beats(self, d):
        return {"pair": self.cue("PAIRON", d * 0.5), "ruka": self.cue("RUKA", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh"), (b["ruka"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_out_cubic(clamp(t / max(b["ruka"] + 0.2, 0.5)))
        stopped = t > b["ruka"]
        cam_begin(ctx, 600, FEET - 40, 1.3, W / 2, H * 0.52)
        street_sky(ctx, t, "grey")
        shop(ctx, 540, t, "ruin", lit=0.8)
        mud_ground(ctx, t)
        stream(ctx, t, FEET - 110)
        boy(ctx, 700, FEET, BS, t, pose="drop" if not stopped else "tired", mood="shock" if stopped else "cry",
            look=(-0.5, 0.9), seated=True)
        ground_legs(ctx, 700, BS, t)
        sx = lerp(-120, 450, u)
        ram_stone(ctx, sx, FEET - 50 + 6 * math.sin(t * 3) * (1 - u), 0.75, t, ang=0.3 * (1 - u),
                  glow_a=0.3 + 0.5 * clamp((t - b["ruka"]) / 0.4), wet=1.0)
        if stopped:
            sparkle_burst(ctx, sx, FEET - 60, clamp((t - b["ruka"]) / 0.8), c=GOLDEN, n=12, r=140)
        cam_end(ctx)


class Eent(Cued):
    def beats(self, d):
        return {"eent": self.cue("EENT", d * 0.35), "khadi": self.cue("KHADI", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        ev = [(0.15, "pick"), (b["khadi"], "shimmer")]
        k = b["eent"]
        while k < b["khadi"]:
            ev.append((k, "tock"))
            k += 0.45
        return ev

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["eent"]:                                    # he lifts the stone up, close-up
            lift = ease_out_back(clamp(t / 0.7))
            cam_begin(ctx, 540, FEET - 170, 1.2, W / 2, H * 0.52)
            street_sky(ctx, t, "dawn")
            shop(ctx, 540, t, "build", build=0.0)
            lane_ground(ctx, t)
            for k in range(6):
                brick(ctx, 160 + 34 * (k % 3), FEET - 18 - 36 * (k // 3), 0.0)
            boy(ctx, 560, FEET, BS, t, pose="joy" if lift > 0.6 else "offer", mood="cry", look=(0.0, -0.9))
            sy = lerp(FEET - 330, FEET - 690, clamp(lift))
            ram_stone(ctx, 560, sy, 1.0, t, glow_a=0.9)
            cam_end(ctx)
            return
        u = clamp((t - b["eent"]) / max(b["khadi"] - b["eent"], 0.6))
        street_sky(ctx, t, "dawn" if u < 0.6 else "morning")
        shop(ctx, 540, t, "build", build=u)
        lane_ground(ctx, t, morning=u > 0.6)
        ram_stone(ctx, 900, FEET - 160, 0.36, t, glow_a=0.6)
        rrect(ctx, 840, FEET - 120, 120, 120, 6)              # small brick stand for the stone
        rgba(ctx, hexc("#9A4430"))
        ctx.fill()
        bob = 20 * math.sin(t * 7)
        bx = lerp(200, 330, 0.5 + 0.5 * math.sin(t * 2.2))
        boy(ctx, bx, FEET, BS, t, pose="offer", mood="neutral", look=(0.8, -0.2 + 0.2 * math.sin(t * 7)))
        brick(ctx, bx + 140 * BS + 10, FEET - 455 * BS + bob * 0.3, 0.1 * math.sin(t * 7))
        if t > b["khadi"]:
            sparkle_burst(ctx, 540, FEET - 500, clamp((t - b["khadi"]) / 0.8), c=GOLDEN, n=14, r=260)


class Diya(Cued):
    def beats(self, d):
        return {"jala": self.cue("JALAYA", d * 0.25), "ram": self.cue("SHRI", d * 0.55),
                "muskura": self.cue("MUSKURATE", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(b["jala"], "pop"), (b["ram"], "shimmer"), (b["muskura"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        push = ease_in_out(clamp((t - b["jala"] - 0.2) / max(b["ram"] - b["jala"], 0.6)))
        face = ease_out_cubic(clamp((t - b["ram"]) / 0.7))
        cam_begin(ctx, lerp(560, 770, push), lerp(FEET - 450, FEET - 375, push), lerp(1.0, 2.6, push), W / 2,
                  H * 0.45)
        street_sky(ctx, t, "morning")
        shop(ctx, 540, t, "new", lit=0.6 + 0.6 * face)
        lane_ground(ctx, t, morning=True)
        rrect(ctx, 700, FEET - 300, 120, 300, 6)              # brick stand now plastered, saffron cloth
        rgba(ctx, hexc("#C86A3A"))
        ctx.fill()
        rrect(ctx, 690, FEET - 312, 140, 24, 6)
        rgba(ctx, SAFF)
        ctx.fill()
        ram_stone(ctx, 775, FEET - 375, 0.5, t, glow_a=0.4 + 0.6 * face, face=face)
        lit = t > b["jala"]
        if lit:
            dv.diya(ctx, 712, FEET - 316, 0.3, t, a=1.0)
            glow(ctx, 712, FEET - 330, 90, GOLDEN, 0.4)
        else:
            ell(ctx, 712, FEET - 318, 20, 7)
            rgba(ctx, hexc("#B06A2A"))
            ctx.fill()
        boy(ctx, 420, FEET, BS, t, pose="offer" if not lit else "namaste", mood="joy" if face > 0.5 else "neutral",
            look=(0.9, -0.3))
        if face > 0:
            sparkle_burst(ctx, 775, FEET - 375, clamp((t - b["muskura"]) / 0.8), c=GOLDEN, n=14, r=120)
        cam_end(ctx)


class Jai(Cued):
    def events(self, d):
        return [(0.1, "ghanti")]

    def draw(self, ctx, t, d):
        rise = ease_out_cubic(clamp(t / 0.8))
        street_sky(ctx, t, "morning")
        shop(ctx, 540, t, "new", lit=1.4)
        lane_ground(ctx, t, morning=True)
        ram_light(ctx, 790, 0.74, t, a=0.85 * rise)
        ram_stone(ctx, 540, FEET - 300, 0.34, t, glow_a=0.9, face=1.0)
        boy(ctx, 290, FEET, BS, t, pose="namaste", mood="cry_closed", look=(0.5, -0.3))
        dv.petals(ctx, t, n=22, seed=29, a=0.8)
        x = clamp((t - (d - 0.45)) / 0.45)
        if x > 0:
            ctx.push_group()
            Baadh().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(x)


SCENE_CLASSES = {"baadh": Baadh, "keechad": Keechad, "ruka": Ruka, "eent": Eent, "diya": Diya, "jai": Jai}

UPLOAD = {
    "titles": [
        "Baadh Mein Dukaan Beh Gayi... Par Ram Naam Ka Patthar Tairta Raha #shorts",
        "Sab Kuch Beh Gaya... Bas Ram Naam Ka Patthar Bacha #shorts",
        "Ram Naam Ka Patthar Laut Aaya... Phir Jo Hua #shorts",
    ],
    "thumb_text": "PATTHAR TAIRA!",
    "queries": [
        "ram naam patthar",
        "ram ji ki kahani",
        "jai shri ram story",
    ],
    "description": """
Ram ji ki kahani: baadh mein ek ladke ki poori dukaan beh gayi... par Ram naam likha ek patthar paani par tairta raha.
Paani utra to wo keechad mein baithkar ro pada, aur tabhi wahi patthar behta hua uske pairon ke paas aakar ruk gaya.
Usne haar nahi maani - eent par eent rakhkar dukaan phir se khadi ki. Pehle din diya jalaya... aur phir jo dikha,
wo aap khud dekhiye.

Ram Setu ke patthar bhi Ram naam se tairte the - aisa bhakt maante hain.

Kalpanik prerak katha. Jai Shri Ram.

Dukaan kisne dobara khadi ki - ladke ki mehnat ne, ya Ram naam ke bharose ne? Comment mein likhiye.
""",
    "tags": [
        "ram ji ki kahani", "jai shri ram", "ram naam", "ram setu patthar", "karm aur kripa", "prerak katha",
        "emotional story hindi", "bhakti story", "divya rahasya", "kalpanik katha", "shorts",
    ],
    "hashtags": ["#Shorts", "#JaiShriRam", "#RamNaam"],
    "pinned_comment": "Dukaan kisne dobara khadi ki - ladke ki mehnat ne, ya Ram naam ke bharose ne? 🙏 Apni raay "
                      "neeche likho. Aur agar aap bhi kisi nuksaan se phir se khade ho rahe ho to likho, hum sab "
                      "milke Ram ji se aapke liye prarthana karenge. Jai Shri Ram",
}


def thumbnail(ctx):
    street_sky(ctx, 0.5, "storm")
    shop(ctx, 540, 0.5, "flood", lit=0.6)
    water_surface(ctx, FEET - 300, 0.5, a=0.94)
    crate(ctx, 180, FEET - 270, 0.3, 1.0)
    sack(ctx, 900, FEET - 260, -0.4, 1.0)
    ram_stone(ctx, 540, FEET - 320, 1.3, 0.5, ang=0.06, glow_a=1.0, face=0.0, wet=1.0)
    rain(ctx, 0.5, a=0.4)
    text(ctx, "SAB BEH GAYA", 540, 1330, 112, hexc("#FFFFFF"), font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "PAR YE TAIRA!", 540, 1470, 118, SAFF, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=20)
