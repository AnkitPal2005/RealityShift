"""Bharti Ki Daud (Karm Aur Kripa): at an army recruitment race a Hanuman ji bhakt falls on the last lap; two years
of training seem to break in front of his eyes; then he sees the red thread on his wrist, says "Jai Bajrangbali",
gets up with new strength in his legs - and as he crosses the finish line, Hanuman ji's golden shadow is running
beside him (~23 s, 5 scenes). Kalpanik prerak katha.

Usage (from SanatanKatha/):
  python make.py bharti_daud --preview
  python make.py bharti_daud --kiki-split --check-voice
  python make.py bharti_daud --engine files

He wins with his own legs (two years of dawn running, push-ups); Hanuman ji is WITH him: the roadside mandir flag
at the ground, the red kalawa, the golden translucent form at the finish (payoff = last story beat). No spoken CTA
(CTA test 28 Nov): the last line loops into the hook. Frame 0 = the payoff picture dissolving into the race.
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
from core.devta import smooth, ink, ell, limb, place, group  # noqa: F401

from kathas import daadi_morpankh as dm
from kathas.daadi_morpankh import GOLDEN, FEET
from kathas.eklavya_krishna import sparkle_burst
from kathas.mummy_missed_call import memory_bubble
from kathas.hanuman_cycle import kalawa_glow
from kathas import panchmukhi as pm

TOPIC = "KARM AUR KRIPA FAUJ KI BHARTI AAKHRI CHAKKAR GIRA LAL DHAAGA HANUMAN JI SUNEHRI CHHAYA"
OUTPUTS = {"edge": "bharti_daud_short.mp4"}
MUSIC_STYLE = "march"     # race energy; mahadev_kuan ambient 94, papa_se_lada pulse 88
MUSIC_BPM = 102           # >= 6 BPM away from 94
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22
MAX_GAP = 0.25
SCENE_WHOOSH = False
SFX_SCALE = 0.5

S = 0.74                  # the runner
OS = 0.70                 # the recruiting officer
VEST = hexc("#F4F4F0")
SHORTS = hexc("#1E3A6A")
OLIVE = hexc("#5A6A3A")
TRACK = hexc("#B8563A")
SAFF = hexc("#FF7A18")
RED_THREAD = hexc("#E02828")
SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - no real person, event or scripture claim; labelled in the "
    "description.",
    "Hanuman ji's form (sindoori, mukut, gada, abhaya) and the red kalawa follow common bhakti iconography; the "
    "recruitment rally race is shown generically (no unit, badge or real rally).",
]


# =============================================================================
# Camera
# =============================================================================
def cam_begin(ctx, cx, cy, zoom, tx=W / 2, ty=None):
    ty = cy if ty is None else ty
    ctx.save()
    ctx.translate(tx, ty)
    ctx.scale(zoom, zoom)
    ctx.translate(-cx, -cy)


def cam_end(ctx):
    ctx.restore()


# =============================================================================
# Places and props
# =============================================================================
def ground_bg(ctx, t, scroll=0.0, finish_x=None, tape=0.0, glow_a=0.0):
    """Recruitment ground at morning: sky, sun, hills, olive tents, a flagpole with the tricolour, a small roadside
    Hanuman mandir with a saffron flag, rope fence posts and a red running track with lane lines (scroll = speed)."""
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for k, c in enumerate(("#5EA0E0", "#9AC8EE", "#FFE2B0", "#F2C890")):
        g.add_color_stop_rgb(k / 3, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    dv.sun_disc(ctx, 860, 330, 70, t, a=0.95, rays=20)
    for k, (base, amp, col) in enumerate(((800, 80, "#8AA6B8"), (850, 50, "#7A9A6A"), (900, 30, "#6A8A4A"))):
        off = scroll * (0.05 + 0.08 * k)
        pts = [(-80, GROUND)] + [(x, base - amp * (0.5 + 0.5 * math.sin((x + off) / (150 + 50 * k) + k)))
                                 for x in range(-80, W + 81, 40)] + [(W + 80, GROUND)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        rgba(ctx, hexc(col))
        ctx.fill()
    off = (scroll * 0.25) % 1400
    for k in range(5):                                           # olive tents
        x = (k * 300 - off) % 1500 - 200
        ctx.move_to(x - 90, 920)
        ctx.line_to(x, 840)
        ctx.line_to(x + 90, 920)
        ctx.close_path()
        rgba(ctx, OLIVE)
        ctx.fill()
        line(ctx, [(x, 840), (x, 920)], shade(OLIVE, 0.6), 4)
    fx = 760 - (scroll * 0.25) % 2400                            # flagpole with the tricolour
    if -100 < fx < W + 100:
        line(ctx, [(fx, 930), (fx, 600)], hexc("#D8D8D8"), 6)
        wv = 6 * math.sin(t * 5)
        for i, c in enumerate(("#FF9933", "#FFFFFF", "#138808")):
            ctx.move_to(fx, 600 + 30 * i)
            ctx.curve_to(fx + 50, 600 + 30 * i + wv, fx + 90, 600 + 30 * i - wv, fx + 130, 600 + 30 * i)
            ctx.line_to(fx + 130, 630 + 30 * i)
            ctx.curve_to(fx + 90, 630 + 30 * i - wv, fx + 50, 630 + 30 * i + wv, fx, 630 + 30 * i)
            ctx.close_path()
            rgba(ctx, hexc(c))
            ctx.fill()
        circle(ctx, fx + 65, 645, 9, hexc("#1A3A8A"))
    mx = 170 - (scroll * 0.25) % 2400 + (2400 if scroll * 0.25 % 2400 > 400 else 0)
    hanuman_mandir(ctx, mx, 930, t, glow_a)
    ctx.rectangle(-80, 930, W + 160, GROUND - 230 - 930)         # grass verge
    rgba(ctx, hexc("#7AA84A"))
    ctx.fill()
    for k in range(9):                                           # rope fence posts
        x = (k * 160 - scroll) % 1440 - 180
        line(ctx, [(x, GROUND - 240), (x, GROUND - 330)], hexc("#E8E0D0"), 8)
    ys = GROUND - 300
    line(ctx, [(-80, ys), (W + 80, ys)], hexc("#E8E0D0"), 4, 0.8)
    ctx.rectangle(-80, GROUND - 230, W + 160, H)                 # track
    rgba(ctx, TRACK)
    ctx.fill()
    for y in (GROUND - 150, GROUND - 40, GROUND + 90):
        line(ctx, [(-80, y), (W + 80, y)], hexc("#F4ECE4"), 6, 0.85)
    for k in range(10):                                          # speed dashes
        x = (k * 140 - scroll * 1.0) % 1400 - 160
        line(ctx, [(x, GROUND - 95), (x + 50, GROUND - 95)], hexc("#F4ECE4"), 4, 0.5)
    if finish_x is not None:
        finish_line(ctx, finish_x, t, tape)


def hanuman_mandir(ctx, x, y, t, glow_a=0.0):
    """Small roadside Hanuman mandir: white base, orange shikhara, saffron triangle flag, a sindoori murti inside."""
    if glow_a > 0:
        glow(ctx, x, y - 120, 200, GOLDEN, 0.6 * glow_a)
    rrect(ctx, x - 70, y - 120, 140, 120, 6)
    rgba(ctx, hexc("#F2ECE0"))
    ctx.fill()
    ctx.move_to(x - 80, y - 118)
    ctx.curve_to(x - 60, y - 190, x - 10, y - 230, x, y - 250)
    ctx.curve_to(x + 10, y - 230, x + 60, y - 190, x + 80, y - 118)
    ctx.close_path()
    rgba(ctx, hexc("#F08A2A"))
    ctx.fill()
    line(ctx, [(x, y - 250), (x, y - 330)], hexc("#6A4A2A"), 4)
    wv = 8 * math.sin(t * 6)
    ctx.move_to(x, y - 330)
    ctx.line_to(x + 70, y - 312 + wv)
    ctx.line_to(x, y - 290)
    ctx.close_path()
    rgba(ctx, SAFF)
    ctx.fill()
    rrect(ctx, x - 34, y - 100, 68, 90, 20)
    rgba(ctx, hexc("#3A2010"))
    ctx.fill()
    ell(ctx, x, y - 50, 18, 30)
    rgba(ctx, hexc("#E8501A"))
    ctx.fill()
    glow(ctx, x, y - 50, 40, GOLDEN, 0.4)


def finish_line(ctx, x, t, tape=0.0):
    """Finish arch: a back post, a front post and a red-white chequered banner on top; a red tape at chest height
    between the posts (tape > 0 = snapped, ends flying forward). A white line marks the track."""
    bx, by = x + 60, GROUND - 230
    fx, fy = x - 60, GROUND + 110
    ctx.rectangle(x - 8, GROUND - 230, 16, 340)
    rgba(ctx, hexc("#FFFFFF"), 0.95)
    ctx.fill()
    line(ctx, [(bx, by), (bx, by - 520)], hexc("#F4F4F4"), 14)
    top_b, top_f = (bx, by - 520), (fx, fy - 700)
    for k in range(8):                                           # chequered banner between the post tops
        u0, u1 = k / 8, (k + 1) / 8
        p0 = (lerp(top_b[0], top_f[0], u0), lerp(top_b[1], top_f[1], u0))
        p1 = (lerp(top_b[0], top_f[0], u1), lerp(top_b[1], top_f[1], u1))
        ctx.move_to(*p0)
        ctx.line_to(*p1)
        ctx.line_to(p1[0], p1[1] - 70)
        ctx.line_to(p0[0], p0[1] - 70)
        ctx.close_path()
        rgba(ctx, hexc("#E02828") if k % 2 else hexc("#FFFFFF"))
        ctx.fill()
    tb, tf = (bx, by - 300), (fx, fy - 420)
    if tape <= 0:
        line(ctx, [tb, tf], hexc("#E02828"), 9)
    else:
        u = ease_out_cubic(clamp(tape))
        mid = ((tb[0] + tf[0]) / 2, (tb[1] + tf[1]) / 2)
        line(ctx, [tb, (lerp(tb[0], mid[0], 0.6) + 120 * u, lerp(tb[1], mid[1], 0.6) + 80 * u)], hexc("#E02828"), 9)
        line(ctx, [tf, (lerp(tf[0], mid[0], 0.6) + 120 * u, lerp(tf[1], mid[1], 0.6) + 60 * u)], hexc("#E02828"), 9)
    finish_front_post(ctx, x)


def finish_front_post(ctx, x):
    line(ctx, [(x - 60, GROUND + 110), (x - 60, GROUND + 110 - 770)], hexc("#3A3A3A"), 20)
    line(ctx, [(x - 60, GROUND + 110), (x - 60, GROUND + 110 - 770)], hexc("#F4F4F4"), 14)


def runner(ctx, x, y, s, t, pose="run", mood="neutral", look=(0.6, 0.0), flip=False, a=1.0, seated=False,
           thread=0.6, bib=True):
    """The aspirant: the boy rig in a white vest and navy track pants, chest number bib, red kalawa on the wrist."""
    keep = dm.TEE, dm.JEANS
    dm.TEE, dm.JEANS = VEST, SHORTS
    try:
        dm.boy(ctx, x, y, s, t, pose=pose, mood=mood, look=look, flip=flip, a=a, seated=seated)
    finally:
        dm.TEE, dm.JEANS = keep

    def draw():
        place(ctx, x, y + (150 * s if seated else 0), s, t, flip)
        if pose in ("drop", "tired"):
            ctx.translate(0, 30)
        if bib:
            rrect(ctx, -60, -500, 120, 80, 8)
            ink(ctx, hexc("#FFFFFF"), 3)
            for k in range(3):                                   # bib digits as simple bars (no text)
                rrect(ctx, -40 + 28 * k, -484, 18, 48, 4)
                rgba(ctx, hexc("#1A1A1A"))
                ctx.fill()
        ctx.restore()
    group(ctx, a, draw)


def wrist_point(x, y, s, pose, flip=False, seated=False):
    """Screen position of the runner's right wrist (where the kalawa sits) for a few poses."""
    hand_local = {"run": (130, -380), "tired": (30, -420), "drop": (140, -330), "namaste": (14, -500),
                  "joy": (210, -760), "stand": (150, -330)}.get(pose, (150, -330))
    sx = -1 if flip else 1
    hx, hy = hand_local
    yy = y + (150 * s if seated else 0) + (30 * s if pose in ("drop", "tired") else 0)
    return x + sx * hx * s, yy + (hy + 40) * s


def officer(ctx, x, s, t, flip=True, click=0.0):
    """Recruiting officer: the papa rig in an olive uniform with a peaked cap and a stopwatch."""
    keep = dm.PAPA_KURTA
    dm.PAPA_KURTA = OLIVE
    try:
        dm.papa(ctx, x, FEET, s, t, pose="stand", mood="neutral", flip=flip)
    finally:
        dm.PAPA_KURTA = keep
    sx = -1 if flip else 1
    ell(ctx, x, FEET - 790 * s, 100 * s, 34 * s)                 # peaked cap
    ink(ctx, shade(OLIVE, 0.8), 3)
    ell(ctx, x + sx * 60 * s, FEET - 770 * s, 70 * s, 14 * s)
    ink(ctx, shade(OLIVE, 0.5), 2)
    hx, hy = x + sx * 150 * s, FEET - 330 * s                    # stopwatch in the hand
    circle(ctx, hx, hy - 30, 26, hexc("#D8D8D8"))
    circle(ctx, hx, hy - 30, 19, hexc("#FFFFFF"))
    ang = t * 6
    line(ctx, [(hx, hy - 30), (hx + 15 * math.sin(ang), hy - 30 - 15 * math.cos(ang))], hexc("#C82020"), 3)
    if click > 0:
        glow(ctx, hx, hy - 30, 60, hexc("#FFFFFF"), 0.6 * click)


def rivals(ctx, t, x0, n=3, a=0.85, speed=1.0):
    """Other aspirants running ahead, as soft dark silhouettes (smaller, further away)."""
    for k in range(n):
        x = x0 + 150 * k
        dv.silhouette(ctx, lambda x=x, k=k: dm.boy(ctx, x, GROUND - 235, 0.40, t * speed + k, pose="run"),
                      c=hexc("#5A3A3A"), a=a)


def golden_hanuman(ctx, x, y, s, t, a=0.6, pose="abhaya", lean=0.0):
    """Hanuman ji's golden translucent form (the 'sunehri chhaya'), with a soft aura and speed streaks."""
    if a <= 0:
        return
    glow(ctx, x, y - 420 * s, 420 * s, GOLDEN, 0.55 * a)

    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(lean)
        ctx.translate(-x, -y)
        pm.hanuman(ctx, x, y, s, t, pose=pose, aura=True)
        ctx.restore()
    group(ctx, a, draw)
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    glow(ctx, x, y - 420 * s, 260 * s, hexc("#FFB030"), 0.25 * a)
    ctx.restore()


def speed_streaks(ctx, x, y, t, a=1.0, n=8, c=GOLDEN):
    for k in range(n):
        fu = (t * 3 + k / n) % 1
        yy = y - 80 * k
        line(ctx, [(x - 120 - 240 * fu, yy), (x - 260 - 240 * fu, yy)], c, 6, a * (1 - fu))


def payoff_picture(ctx, t, tape=1.0):
    """Payoff (also frame 0): he snaps the finish tape, Hanuman ji's golden form runs beside him; officer clicks."""
    cam_begin(ctx, 540, FEET - 400, 1.0)
    ground_bg(ctx, t, scroll=t * 900, finish_x=560, tape=tape, glow_a=0.8)
    officer(ctx, 940, OS, t, click=tape)
    golden_hanuman(ctx, 330, FEET - 40, 0.74, t, a=0.62, pose="abhaya", lean=0.12)
    speed_streaks(ctx, 330, FEET - 200, t, a=0.7)
    runner(ctx, 600, FEET, S, t, pose="joy", mood="joy", look=(0.6, -0.4))
    wx, wy = wrist_point(600, FEET, S, "joy")
    kalawa_glow(ctx, wx, wy, t, 0.9)
    dv.petals(ctx, t, n=20, seed=4, a=0.7)
    cam_end(ctx)


# =============================================================================
# Script: 5 lines = 5 scenes, single narrator, AGENTS.md #18 line rules, 64 words (same text as kiki_narrator.txt)
# =============================================================================
SPEC = [
    {"key": "gira", "text": "AAKHRI CHAKKAR",
     "visual": "Frame 0 = payoff (finish tape + golden Hanuman ji) dissolving into the race: he runs the last lap "
               "past tents and the tricolour, rivals ahead; on 'GIR PADA' he trips and crashes onto the track",
     "vo": [("build", [("फौज की भर्ती में", "FAUJ KI BHARTI MEIN"), ("आखिरी चक्कर पर", "AAKHRI CHAKKAR PAR"),
                       ("हनुमान जी का भक्त", "HANUMAN JI KA BHAKT"), ("गिर पड़ा।", "GIR PADA.")], 0.04)]},

    {"key": "aansu", "text": "DO SAAL",
     "visual": "He sits on the track holding his knee while rivals run past; a memory bubble shows two years of dawn "
               "runs and push-ups by the Hanuman mandir; his eyes fill with tears",
     "vo": [("low", [("दो साल की मेहनत", "DO SAAL KI MEHNAT"), ("आंखों के सामने", "AANKHON KE SAAMNE"),
                     ("टूटती दिखी तो", "TOOTTI DIKHI TO"), ("उसकी आंखें भर आईं।", "USKI AANKHEN BHAR AAYIN.")], 0.04)]},

    {"key": "dhaaga", "text": "LAL DHAAGA",
     "visual": "Close-up: the red kalawa on his wrist glows; he looks at it, folds his hands - 'Jai Bajrangbali' - "
               "the mandir flag flutters and golden light rises",
     "vo": [("tell", [("तभी उसने कलाई पर", "TABHI USNE KALAAI PAR"), ("बंधा लाल धागा देखा", "BANDHA LAL DHAAGA DEKHA"),
                      ("और जय बजरंगबली बोला।", "AUR JAI BAJRANGBALI BOLA.")], 0.04)]},

    {"key": "jaan", "text": "NAYI JAAN",
     "visual": "He pushes up from the track and runs again, golden sparks at his feet, the ground speeds past, he "
               "overtakes the rivals; a faint golden form appears behind him",
     "vo": [("build", [("वो उठा तो", "WO UTHA TO"), ("पैरों में जैसे", "PAIRON MEIN JAISE"),
                       ("नई जान आ गई।", "NAYI JAAN AA GAYI.")], 0.04)]},

    {"key": "chhaya", "text": "SUNEHRI CHHAYA",
     "visual": "Payoff: he snaps the finish tape; beside him Hanuman ji's golden translucent form runs with him and "
               "smiles; the officer clicks the stopwatch; cross-fade into frame 0",
     "vo": [("awe", [("आखिरी लाइन पार की तो", "AAKHRI LINE PAAR KI TO"), ("बगल में हनुमान जी की", "BAGAL MEIN HANUMAN JI KI"),
                     ("सुनहरी छाया", "SUNEHRI CHHAYA"), ("दौड़ रही थी।", "DAUD RAHI THI.")], 0.0)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "FAUJ": hexc("#9BE07A"), "BHARTI": hexc("#9BE07A"), "AAKHRI": GOLD_HI, "HANUMAN": SAFF, "GIR": hexc("#FF5A5A"),
    "PADA.": hexc("#FF5A5A"), "DO": GOLD_HI, "SAAL": GOLD_HI, "TOOTTI": hexc("#FF5A5A"), "AANKHEN": hexc("#9AD0FF"),
    "LAL": hexc("#FF4A4A"), "DHAAGA": hexc("#FF4A4A"), "JAI": SAFF, "BAJRANGBALI": SAFF, "NAYI": hexc("#9BE07A"),
    "JAAN": hexc("#9BE07A"), "LINE": GOLD_HI, "SUNEHRI": GOLDEN, "CHHAYA": GOLDEN, "DAUD": GOLDEN,
})


# =============================================================================
# Scenes
# =============================================================================
class Gira(Cued):
    def beats(self, d):
        return {"gir": self.cue("GIR", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "shimmer"), (0.6, "whoosh"), (b["gir"], "thud"), (b["gir"] + 0.15, "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        fall = clamp((t - b["gir"] + 0.15) / 0.45)
        run_t = min(t, b["gir"])
        scroll = 700 * run_t + 160 * ease_out_cubic(clamp((t - b["gir"]) / 0.8))
        shk = 10 * math.sin(t * 50) * math.exp(-max(0.0, t - b["gir"] - 0.3) * 5) if fall >= 1 else 0.0
        cam_begin(ctx, 540 + shk, FEET - 380, 1.04 + 0.04 * clamp(t / max(d, 0.1)))
        ground_bg(ctx, t, scroll=scroll)
        rivals(ctx, t, 720 + 120 * clamp(t / max(d, 0.1)), n=2)
        rot = 1.35 * (fall ** 2)
        fx, fy = 380 + 40 * fall, FEET
        ctx.save()
        ctx.translate(fx, fy)
        ctx.rotate(rot)
        ctx.translate(-fx, -fy)
        runner(ctx, fx, fy, S, t if fall <= 0 else b["gir"], pose="run" if fall < 0.5 else "drop",
               mood="tired" if fall <= 0 else "shock", look=(0.8, 0.0))
        ctx.restore()
        if fall >= 1:
            u = clamp((t - b["gir"] - 0.3) / 0.8)
            for k in range(9):
                circle(ctx, fx + 200 + 50 * math.cos(k * 1.7) * (1 + u), FEET - 30 - 80 * u * abs(math.sin(k)),
                       16 + 20 * u, hexc("#D8A888"), 0.7 * (1 - u))
        cam_end(ctx)
        f = clamp(1 - t / 0.7)                                       # frame 0 = the payoff dissolving away
        if f > 0:
            ctx.push_group()
            payoff_picture(ctx, t)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(f)


def sit_on_track(ctx, x, t, pose="drop", mood="cry", look=(0.4, 0.4), knee=True):
    """Sitting on the track, legs out in front (to the right), one knee up."""
    hip = FEET + 150 * S - 335 * S
    for side, kx in ((-1, 170), (1, 230 if knee else 260)):
        ky = FEET - (150 if (knee and side > 0) else 40) * S
        limb(ctx, [(x + side * 20 * S, hip), (x + kx * S, ky), (x + (kx + 120) * S, FEET - 20)], SHORTS, 48 * S)
        ell(ctx, x + (kx + 140) * S, FEET - 14, 44 * S, 17 * S)
        ink(ctx, hexc("#F0F0F0"))
    runner(ctx, x, FEET, S, t, pose=pose, mood=mood, look=look, seated=True)


class Aansu(Cued):
    def beats(self, d):
        return {"mehnat": self.cue("DO SAAL", d * 0.05), "aankhen": self.cue("USKI", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(0.2, "whoosh"), (b["mehnat"] + 0.3, "soft_thud"), (b["aankhen"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        cam_begin(ctx, 460, FEET - 330, 1.1 + 0.05 * clamp(t / max(d, 0.1)))
        ground_bg(ctx, t, scroll=120, glow_a=0.2)
        px = (t * 600) % 1700 - 300                                  # rivals run past him
        rivals(ctx, t, 1100 - px, n=2, a=0.7)
        sit_on_track(ctx, 330, t, pose="drop", mood="cry" if t >= b["aankhen"] else "tired", look=(0.6, -0.5))
        if t >= b["aankhen"]:
            for k in range(2):                                       # tears
                fu = (t * 1.2 + k / 2) % 1
                circle(ctx, 330 + (14 if k else -40) * S, FEET - 560 * S + 150 * S + 60 * fu, 6, hexc("#BFE4FF"),
                       0.9 * (1 - fu))
        bub = clamp((t - b["mehnat"]) / 0.4) * (1 - clamp((t - b["aankhen"] - 0.3) / 0.4))
        memory_bubble(ctx, 720, 520, 220, t, bub, lambda: training_memory(ctx, t))
        cam_end(ctx)


def training_memory(ctx, t):
    """Inside the bubble: dawn, he runs past the Hanuman mandir, then push-ups - two years of training."""
    ctx.save()
    ctx.translate(720, 520)
    ctx.scale(0.42, 0.42)
    ctx.translate(-540, -800)
    g = cairo.LinearGradient(0, 300, 0, 1200)
    g.add_color_stop_rgb(0, *hexc("#3A5A9A"))
    g.add_color_stop_rgb(1, *hexc("#FFC88A"))
    ctx.set_source(g)
    ctx.rectangle(-200, 0, W + 400, H)
    ctx.fill()
    dv.sun_disc(ctx, 800, 900, 70, t, a=0.9, rays=12)
    hanuman_mandir(ctx, 260, 1100, t, 0.6)
    ctx.rectangle(-200, 1100, W + 400, 400)
    rgba(ctx, hexc("#9A7050"))
    ctx.fill()
    if (t % 2.4) < 1.2:
        x = 300 + ((t * 300) % 500)
        runner(ctx, x, 1180, 0.8, t, pose="run", mood="neutral", bib=False)
    else:
        u = 0.5 + 0.5 * math.sin(t * 8)                              # push-up: body as a plank rising and falling
        ctx.save()
        ctx.translate(560, 1150)
        ctx.rotate(-1.45 + 0.1 * u)
        runner(ctx, 0, 0, 0.8, t, pose="stand", mood="neutral", bib=False)
        ctx.restore()
    ctx.restore()


class Dhaaga(Cued):
    def beats(self, d):
        return {"dhaaga": self.cue("BANDHA", d * 0.35), "jai": self.cue("AUR JAI", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(b["dhaaga"], "shimmer"), (b["jai"] + 0.2, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        jai = clamp((t - b["jai"]) / 0.5)
        th = clamp((t - b["dhaaga"] + 0.3) / 0.5)
        cam_begin(ctx, 400, FEET - 420, 1.22)
        ground_bg(ctx, t, scroll=120, glow_a=0.3 + 0.7 * jai)
        glow(ctx, 330, FEET - 450, 420, GOLDEN, 0.15 + 0.45 * jai)
        pose = "namaste" if jai > 0.3 else "tired"
        sit_on_track(ctx, 330, t, pose=pose, mood="cry" if jai < 0.3 else "neutral",
                     look=(0.0, 0.7) if jai < 0.3 else (0.5, -0.8), knee=True)
        wx, wy = wrist_point(330, FEET, S, pose, seated=True)
        kalawa_glow(ctx, wx, wy, t, 0.4 + 0.6 * th)
        if th > 0:
            glow(ctx, wx, wy, 90, RED_THREAD, 0.4 * th)
        if jai > 0:
            sparkle_burst(ctx, wx, wy - 60, jai, c=GOLDEN, n=14, r=200)
            golden_hanuman(ctx, 700, FEET - 60, 0.70, t, a=0.28 * jai, pose="abhaya")
        cam_end(ctx)


class Jaan(Cued):
    def beats(self, d):
        return {"utha": self.cue("WO UTHA", d * 0.05), "jaan": self.cue("NAYI", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["utha"] + 0.3, "whoosh"), (b["jaan"], "zap")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        rise = ease_out_cubic(clamp((t - b["utha"]) / 0.7))
        go = clamp((t - b["utha"] - 0.7) / 0.6)
        boost = clamp((t - b["jaan"]) / 0.4)
        scroll = 1100 * max(0.0, t - b["utha"] - 0.7) * (1 + boost)
        cam_begin(ctx, 540, FEET - 400, 1.06)
        ground_bg(ctx, t, scroll=scroll, glow_a=0.5)
        rivals(ctx, t, 820 - 420 * go * (0.5 + boost), n=2, a=0.75)
        if rise < 1:
            ctx.save()
            ctx.translate(420, FEET)
            ctx.rotate(0.6 * (1 - rise))
            ctx.translate(-420, -FEET)
            runner(ctx, 420, FEET + 120 * (1 - rise), S, t, pose="drop", mood="neutral", look=(0.8, -0.2))
            ctx.restore()
        else:
            runner(ctx, 420 + 80 * go, FEET, S, t * (1 + boost), pose="run", mood="joy" if boost > 0 else "neutral",
                   look=(0.8, 0.0))
            wx, wy = wrist_point(420 + 80 * go, FEET, S, "run")
            kalawa_glow(ctx, wx, wy, t, 0.8)
        if boost > 0:
            golden_hanuman(ctx, 240, FEET - 20, 0.70, t, a=0.25 * boost, pose="abhaya", lean=0.1)
            for k in range(10):                                      # golden sparks at his feet
                fu = (t * 2.5 + k / 10) % 1
                circle(ctx, 420 + 80 * go - 60 - 160 * fu, FEET - 20 - 60 * fu * abs(math.sin(k)), 7, GOLDEN,
                       boost * (1 - fu))
            speed_streaks(ctx, 420 + 80 * go, FEET - 120, t, a=0.6 * boost, n=6, c=hexc("#FFFFFF"))
        cam_end(ctx)


class Chhaya(Cued):
    def beats(self, d):
        return {"line": self.cue("AAKHRI", d * 0.05), "chhaya": self.cue("SUNEHRI", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["line"] + 0.6, "pop"), (b["chhaya"], "shimmer"), (b["chhaya"] + 0.4, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        reach = ease_in_out(clamp((t - b["line"]) / 0.7))
        tape = clamp((t - b["line"] - 0.6) / 0.4)
        sh = ease_out_cubic(clamp((t - b["chhaya"] + 0.3) / 0.8))
        cam_begin(ctx, 540, FEET - 400, lerp(1.1, 1.0, sh))
        ground_bg(ctx, t, scroll=t * 900, finish_x=lerp(1000, 560, reach), tape=tape, glow_a=0.8 * sh)
        officer(ctx, 940, OS, t, click=tape)
        golden_hanuman(ctx, 330, FEET - 40, 0.74, t, a=0.62 * sh, pose="abhaya", lean=0.12)
        if sh > 0:
            speed_streaks(ctx, 330, FEET - 200, t, a=0.7 * sh)
        rx = lerp(480, 600, reach)
        pose = "joy" if tape > 0.3 else "run"
        runner(ctx, rx, FEET, S, t, pose=pose, mood="joy" if tape > 0.3 else "neutral", look=(0.6, -0.4))
        wx, wy = wrist_point(rx, FEET, S, pose)
        kalawa_glow(ctx, wx, wy, t, 0.9)
        if tape > 0:
            dv.petals(ctx, t, n=20, seed=4, a=0.7 * tape)
        cam_end(ctx)
        x = clamp((t - (d - 0.45)) / 0.45)                           # loop into frame 0
        if x > 0:
            ctx.push_group()
            Gira().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(x)


SCENE_CLASSES = {"gira": Gira, "aansu": Aansu, "dhaaga": Dhaaga, "jaan": Jaan, "chhaya": Chhaya}

UPLOAD = {
    "titles": [
        "Fauj Ki Bharti Mein Aakhri Chakkar Par Gira... Phir Bagal Mein Hanuman Ji Daude #shorts",
        "Aakhri Lap Pe Gir Gaya... Lal Dhaage Ne Utha Diya | Jai Bajrangbali #shorts",
        "Army Bharti Ki Daud Mein Hanuman Ji Ki Sunehri Chhaya #shorts",
    ],
    "thumb_text": "BAGAL MEIN KAUN DAUDA",
    "queries": [
        "hanuman ji ki kahani",
        "army bharti motivation",
        "fauj ki bharti race",
    ],
    "description": """
Fauj ki bharti ki daud... aakhri chakkar par Hanuman ji ka bhakt gir pada. Do saal ki mehnat aankhon ke saamne
toot rahi thi. Tabhi usne kalaai par bandha lal dhaaga dekha aur bola - Jai Bajrangbali. Wo utha... aur finish line
par uske bagal mein kaun daud raha tha?

Daud usne apne pairon se jeeti - himmat Bajrangbali ne di.

Kalpanik prerak katha (fictional inspirational story).

Bharti ki taiyari kar rahe ho? Comment mein apna sapna likho - hum sab milke Hanuman ji se aapke liye prarthana
karenge.
""",
    "tags": [
        "hanuman ji ki kahani", "jai bajrangbali", "jai hanuman", "army bharti", "fauj ki bharti", "army motivation",
        "bharti race", "lal dhaaga", "hanuman bhakt", "divya rahasya", "karm aur kripa", "prerak katha",
        "motivational story hindi", "shorts",
    ],
    "hashtags": ["#Shorts", "#JaiBajrangbali", "#HanumanJi"],
    "pinned_comment": "Wo kyun jeeta - do saal ki mehnat se ya Bajrangbali ki himmat se? 🤔 Apna jawab likho. "
                      "Aur agar aap bhi Fauj/Police bharti ki taiyari kar rahe ho to apna sapna neeche likho - hum sab "
                      "milke Hanuman ji se aapke liye prarthana karenge. JAI BAJRANGBALI 🙏",
}


def thumbnail(ctx):
    payoff_picture(ctx, 0.6, tape=1.0)
    text(ctx, "BAGAL MEIN", 540, 1330, 116, hexc("#FFFFFF"), font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "KAUN DAUDA?", 540, 1470, 130, GOLDEN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
