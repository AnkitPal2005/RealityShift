"""Papa Se Lada (Karm Aur Kripa): after a fight with his father, a young man walks out at midnight to the railway
station; a calm stranger on the bench asks why, and answers "papa nahi samajhte" with one line - a son once lived
fourteen years in the forest for his father's word; in tears he runs home, finds papa sitting hungry and waiting,
and in Ram ji's picture on the wall the same face is smiling (~31 s, 9 scenes). Kalpanik prerak katha.

Usage (from SanatanKatha/):
  python make.py papa_se_lada --preview
  python make.py papa_se_lada --kiki-split --check-voice
  python make.py papa_se_lada --engine files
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

from kathas.daadi_morpankh import boy, papa, room_bg, GOLDEN, FEET, JEANS
from kathas.papa_karz import ram_photo, ram_light, thali
from kathas.ram_hanuman import shri_ram
from kathas.eklavya_krishna import sparkle_burst
from kathas.mummy_missed_call import memory_bubble
from kathas.beti_fees import wall_clock

TOPIC = "KARM AUR KRIPA PAPA SE LADA STATION AADHI RAAT SHANT AADMI RAM JI VACHAN CHAUDAH SAAL"
OUTPUTS = {"edge": "papa_se_lada_short.mp4"}
MUSIC_STYLE = "pulse"     # tender heartbeat; beti_fees ambient 80
MUSIC_BPM = 88            # >= 6 BPM away from 80
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22           # Bees Baar Reject processing (user, 27 Nov): tighter breaths
MAX_GAP = 0.25
SCENE_WHOOSH = False
SFX_SCALE = 0.5

BS = 0.72                 # son
PS = 0.74                 # papa
MS = 0.70                 # the calm stranger (Ram ji in disguise)
MAN_SKIN = hexc("#9A7460")   # dusky human tone
MAN_HAIR = hexc("#16121A")
SAFF_SHAWL = hexc("#E8741E")
RED = hexc("#E2231A")
SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - no scripture or real-event claim; labelled in the description.",
    "Valmiki Ramayana, Ayodhya Kanda: Shri Ram accepts fourteen years of vanvaas to keep his father Dasharatha's "
    "word (vachan) - the one fact the stranger mentions.",
]


def cam_begin(ctx, cx, cy, zoom, tx=W / 2, ty=H * 0.55):
    ctx.save()
    ctx.translate(tx, ty)
    ctx.scale(zoom, zoom)
    ctx.translate(-cx, -cy)


def cam_end(ctx):
    ctx.restore()


# =============================================================================
# Places and props
# =============================================================================
def ram_frame(ctx, x, y, t, s=1.0, lit=0.6):
    """Home picture of Ram ji framed so the FACE sits in the middle (it is the payoff close-up)."""
    glow(ctx, x, y, 150 * s, GOLDEN, 0.35 * lit + 0.05 * math.sin(t * 2))
    rrect(ctx, x - 80 * s, y - 100 * s, 160 * s, 200 * s, 8)
    ink(ctx, hexc("#7A4A1E"), 4)
    ctx.save()
    ctx.rectangle(x - 70 * s, y - 90 * s, 140 * s, 180 * s)
    ctx.clip()
    rgba(ctx, hexc("#F2C46A"))
    ctx.paint()
    shri_ram(ctx, x, y + 205 * s, 0.3 * s, t, pose="bless")
    ctx.restore()
    for k in range(9):
        ang = math.pi * (k / 8)
        circle(ctx, x + 84 * s * math.cos(ang), y - 108 * s + 70 * s * math.sin(ang) * 0.5, 8 * s,
               hexc("#FF8A1E") if k % 2 else hexc("#FFC21E"))


def home_night(ctx, t, lit=0.6, door_open=0.0):
    """Family room at night: Ram ji's framed picture with a diya, a doorway on the right."""
    room_bg(ctx, t, night=1.0, lamp=0.6)
    ram_frame(ctx, 560, 470, t, s=1.15, lit=lit)
    dv.diya(ctx, 560, 650, 0.6, t, a=1.0)
    rrect(ctx, 840, FEET - 720, 240, 720, 6)                  # doorway
    rgba(ctx, hexc("#0E1228"))
    ctx.fill()
    if door_open > 0:
        glow(ctx, 960, FEET - 360, 300, hexc("#9AB0E8"), 0.25 * door_open)
    ctx.rectangle(840, FEET - 720, 240 * (1 - door_open), 720)
    rgba(ctx, hexc("#6A4430"))
    ctx.fill()
    rrect(ctx, 830, FEET - 730, 260, 740, 6)
    rgba(ctx, hexc("#4A2E1E"))
    ctx.set_line_width(16)
    ctx.stroke()


def dining_table(ctx, x, y, t, cover=1.0):
    """Low table in front of seated papa with the untouched, covered thali."""
    thali(ctx, x, y - 116, roti=1.0)
    if cover > 0:
        smooth(ctx, [(x - 80, y - 116), (x - 60, y - 160), (x + 60, y - 160), (x + 80, y - 116)], k=0.2)
        ink(ctx, hexc("#C8C8D0"), 3)
    rrect(ctx, x - 230, y - 110, 460, 40, 8)
    ink(ctx, hexc("#7A4A2A"), 4)
    for lx in (-200, 200):
        rrect(ctx, x + lx - 14, y - 72, 28, 72, 4)
        ink(ctx, hexc("#5A341E"), 3)


def station_bg(ctx, t, train=0.0):
    """Midnight railway platform: night sky, station shed with arches, clock, lamps, tracks, a small Ram ji
    picture on the pillar."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#060A1C"), (0.35, "#16204A"), (0.55, "#2E3A66"), (1.0, "#141826")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-150, -150, W + 300, H + 300)
    ctx.fill()
    for k in range(30):
        circle(ctx, (k * 157 + 30) % W, 70 + (k * 83) % 330, 2, (1, 1, 1), 0.35 + 0.35 * math.sin(t * 2 + k))
    glow(ctx, 860, 230, 140, hexc("#F4EFD8"), 0.3)
    circle(ctx, 860, 230, 44, hexc("#F4EFD8"))
    # far city
    for i in range(12):
        bh = 80 + 120 * rnd(i, 7)
        ctx.rectangle(-150 + i * 120, 820 - bh, 112, bh)
        rgba(ctx, hexc("#10142A"))
        ctx.fill()
        for j in range(3):
            circle(ctx, -110 + i * 120 + 26 * j, 840 - bh + 30, 4, hexc("#FFD27A"), 0.6 * rnd(i, j))
    # tracks behind the platform
    ctx.rectangle(-150, 820, W + 300, 120)
    rgba(ctx, hexc("#22242C"))
    ctx.fill()
    for k in range(-1, 14):
        rrect(ctx, k * 90 - 30, 880, 50, 16, 3)
        rgba(ctx, hexc("#4A3A2E"))
        ctx.fill()
    for yy in (872, 906):
        line(ctx, [(-150, yy), (W + 150, yy)], hexc("#9AA2B4"), 5)
    if train > 0:                                            # distant train headlight
        glow(ctx, -60 + 120 * train, 860, 260, hexc("#FFF2B0"), 0.55 * train)
    # shed roof + pillars
    ctx.move_to(-150, 380)
    ctx.line_to(W + 150, 380)
    ctx.line_to(W + 150, 430)
    ctx.line_to(-150, 430)
    ctx.close_path()
    rgba(ctx, hexc("#3A2E2A"))
    ctx.fill()
    for px in (60, 540, 1020):
        rrect(ctx, px - 22, 430, 44, 560, 4)
        ink(ctx, hexc("#5A4A44"), 3)
    for lx in (300, 780):                                    # hanging lamps
        line(ctx, [(lx, 430), (lx, 480)], hexc("#2A2A2A"), 4)
        glow(ctx, lx, 500, 240, hexc("#FFE0A0"), 0.3 + 0.03 * math.sin(t * 7 + lx))
        smooth(ctx, [(lx - 34, 480), (lx + 34, 480), (lx + 20, 510), (lx - 20, 510)], k=0.1)
        ink(ctx, hexc("#C8B070"), 2)
    wall_clock(ctx, 540, 520, t, minute=58.0, r=52)
    ram_photo(ctx, 1020, 680, t, s=0.5, lit=0.5)             # small Ram ji picture on the pillar
    # platform
    ctx.rectangle(-150, 990, W + 300, H)
    rgba(ctx, hexc("#4A4650"))
    ctx.fill()
    line(ctx, [(-150, 992), (W + 150, 992)], hexc("#E8C83A"), 10)    # yellow edge line
    for k in range(10):
        line(ctx, [(-150 + 140 * k, 1010), (-260 + 140 * k, H)], hexc("#3A3640"), 3, 0.6)


def bench_back(ctx, x, y, w=520):
    """Bench back-rest, drawn behind the seated characters."""
    for lx in (-w / 2 + 40, w / 2 - 40):
        rrect(ctx, x + lx - 10, y - 420, 20, 420, 4)
        ink(ctx, hexc("#2A2A30"), 3)
    for k in range(2):
        rrect(ctx, x - w / 2, y - 420 + 50 * k, w, 30, 6)
        ink(ctx, hexc("#3A5A8A"), 4)


def bench(ctx, x, y, w=520):
    """Bench seat front, drawn over the seated characters' laps."""
    rrect(ctx, x - w / 2, y - 150, w, 34, 6)
    ink(ctx, hexc("#3A5A8A"), 4)
    for lx in (-w / 2 + 40, w / 2 - 40):
        rrect(ctx, x + lx - 10, y - 120, 20, 120, 4)
        ink(ctx, hexc("#2A2A30"), 3)


def sit_legs(ctx, px=None, bx=None):
    """Seated legs in front of the bench seat: knees over the seat edge, shins down to the platform, footwear.
    px = the calm man's x (white pajama, brown sandals), bx = the son's x (jeans, white sneakers)."""
    for x, cloth, shoe, s in ((px, hexc("#F2EEE4"), hexc("#6A3A1E"), MS), (bx, JEANS, hexc("#F0F0F0"), BS)):
        if x is None:
            continue
        for side in (-1, 1):
            kx = x + side * 52 * s
            ell(ctx, kx, FEET - 150, 46 * s, 34 * s)                       # knee over the seat edge
            ink(ctx, cloth, 3)
            limb(ctx, [(kx, FEET - 140), (kx + side * 6 * s, FEET - 22)], cloth, 52 * s)
            ell(ctx, kx + side * 10 * s, FEET - 12, 46 * s, 18 * s)          # shoe / sandal
            ink(ctx, shoe, 3)


def bag(ctx, x, y):
    rrect(ctx, x - 70, y - 110, 140, 110, 16)
    ink(ctx, hexc("#3A3A48"), 4)
    smooth(ctx, [(x - 40, y - 110), (x - 30, y - 150), (x + 30, y - 150), (x + 40, y - 110)], k=0.2, closed=False)
    rgba(ctx, hexc("#2A2A34"))
    ctx.set_line_width(8)
    ctx.stroke()


def forest_inside(ctx, t, u):
    """Memory picture: Shri Ram walking through the forest with the Kodanda bow (vanvaas)."""
    g = cairo.LinearGradient(0, 240, 0, 700)
    g.add_color_stop_rgb(0, *hexc("#F2A65A"))
    g.add_color_stop_rgb(1, *hexc("#3A5A2A"))
    ctx.set_source(g)
    ctx.paint()
    for k in range(5):
        tx = 400 + 100 * k
        line(ctx, [(tx, 700), (tx, 420)], hexc("#4A2E1E"), 14)
        circle(ctx, tx, 400, 60, hexc("#2E5A22"))
    shri_ram(ctx, lerp(500, 700, u), 670, 0.42, t, pose="bow")


# =============================================================================
# The calm stranger = Shri Ram in disguise: same long hair, Raghuvanshi tilak and gentle smile as Ram ji's
# picture, but a plain white kurta and saffron shawl - no crown, no bow.
# =============================================================================
def pathik(ctx, x, y, s, t, pose="sit", look=(0.0, 0.0), flip=False, a=1.0, glow_a=0.25, seated=True):
    def draw():
        if glow_a > 0:
            glow(ctx, x, y - 520 * s, 380 * s, GOLDEN, 0.4 * glow_a)
        place(ctx, x, y + (150 * s if seated else 0), s, t, flip)
        for side in (-1, 1):                                 # hair behind shoulders
            smooth(ctx, [(side * 70, -700), (side * 122, -620), (side * 138, -540), (side * 128, -470),
                         (side * 98, -480), (side * 88, -560)])
            ink(ctx, MAN_HAIR)
        if not seated:
            for side in (-1, 1):
                limb(ctx, [(side * 46, -300), (side * 50, -30)], hexc("#F2EEE4"), 50)
                ell(ctx, side * 56, -14, 40, 15)
                ink(ctx, hexc("#5A3A22"))
        smooth(ctx, [(-124, -520), (-60, -536), (60, -536), (124, -520), (140, -200), (-140, -200)], k=0.12)
        ink(ctx, hexc("#F2EEE4"))
        smooth(ctx, [(-126, -522), (-70, -536), (110, -330), (70, -300), (-130, -420)], k=0.1)   # saffron shawl
        ink(ctx, SAFF_SHAWL, 4)
        L, R = (-118, -500), (118, -500)
        if pose == "talk":
            arms = [(L, (-140, -400), (-60, -310)), (R, (170, -420), (176, -540 + 6 * math.sin(t * 3)))]
        else:
            arms = [(L, (-140, -400), (-60, -310)), (R, (140, -400), (60, -310))]
        for sh, el, hd in arms:
            limb(ctx, [sh, el], hexc("#F2EEE4"), 46)
            limb(ctx, [el, hd], MAN_SKIN, 36)
            hand(ctx, *hd, MAN_SKIN, 22)
        rrect(ctx, -30, -566, 60, 60, 14)
        ink(ctx, MAN_SKIN)
        for side in (-1, 1):
            ell(ctx, side * 98, -640, 18, 28)
            ink(ctx, MAN_SKIN)
        ell(ctx, 0, -640, 100, 110)
        ink(ctx, MAN_SKIN)
        sheen(ctx, -36, -690, 40, 26, 0.12)
        for side in (-1, 1):
            eye(ctx, side * 38, -646, 23, 27, t, look=look, iris=hexc("#2A1810"), seed=2)
            line(ctx, [(side * 14, -686), (side * 38, -697), (side * 64, -688)], MAN_HAIR, 7)
        line(ctx, [(2, -640), (-6, -618), (5, -613)], shade(MAN_SKIN, 0.65), 4)
        ctx.move_to(-22, -594)
        ctx.curve_to(-8, -582, 8, -582, 22, -594)
        ctx.set_line_width(4)
        rgba(ctx, hexc("#9A2A30"))
        ctx.stroke()
        line(ctx, [(0, -730), (0, -684)], RED, 7)            # Raghuvanshi tilak, same as the picture
        line(ctx, [(-6, -720), (-6, -690)], GOLD_HI, 3)
        line(ctx, [(6, -720), (6, -690)], GOLD_HI, 3)
        smooth(ctx, [(-104, -650), (-96, -740), (-40, -770), (40, -770), (96, -740), (104, -650), (70, -720),
                     (0, -738), (-70, -720)], k=0.12)        # hair, centre parting, no crown
        ink(ctx, MAN_HAIR, 2)
        ctx.restore()
    group(ctx, a, draw)


# =============================================================================
# Script (27 Nov): KikiVoice rules - every line action -> "to/aur" -> result, no nukta, no 1-2 word lines;
# the smiling face in Ram ji's picture is the last story beat. 9 scenes, ~84 words. Line 1 spans two scenes.
# =============================================================================
SPEC = [
    {"key": "hook", "text": "PAPA SE LADAAI",
     "visual": "Home at night: son and papa shout and point at each other, Ram ji's picture glows on the wall",
     "vo": [("build", [("पापा से लड़कर", "PAPA SE LADKAR")], 0.0)]},

    {"key": "station", "text": "AADHI RAAT",
     "visual": "Midnight platform: son walks in with a bag, clock near twelve, lamps, tracks",
     "vo": [("low", [("वो आधी रात को घर से निकला", "WO AADHI RAAT KO GHAR SE NIKLA"),
                     ("और स्टेशन पहुंच गया।", "AUR STATION PAHUNCH GAYA.")], 0.04)]},

    {"key": "bench", "text": "SHAANT AADMI",
     "visual": "Son sits on the bench; a calm man in white kurta and saffron shawl is suddenly sitting beside him",
     "vo": [("tell", [("बेंच पर एक", "BENCH PAR EK"),
                      ("शांत आदमी मिला", "SHAANT AADMI MILA")], 0.04)]},

    {"key": "puchha", "text": "PAPA NAHI SAMAJHTE",
     "visual": "Two-shot: the man asks gently, the son answers angrily",
     "vo": [("tell", [("लड़का बोला", "LADKA BOLA"),
                      ("पापा कभी नहीं समझते।", "PAPA KABHI NAHI SAMAJHTE.")], 0.04)]},

    {"key": "vachan", "text": "CHAUDAH SAAL",
     "visual": "The man speaks; a memory circle shows Shri Ram walking into the forest with his bow",
     "vo": [("awe", [("आदमी ने बस इतना कहा", "AADMI NE BAS ITNA KAHA"),
                     ("एक बेटा पिता के वचन पर", "EK BETA PITA KE VACHAN PAR"),
                     ("चौदह साल वन में रहा था।", "CHAUDAH SAAL VAN MEIN RAHA THA.")], 0.04)]},

    {"key": "daud", "text": "GHAR KI TARAF",
     "visual": "Son's eyes fill with tears, he jumps up and runs off with his bag",
     "vo": [("build", [("उसकी आंखें भर आईं", "USKI AANKHEN BHAR AAYIN"),
                       ("वो घर दौड़ा", "WO GHAR DAUDA")], 0.04)]},

    {"key": "ghar", "text": "PAPA BHOOKHE",
     "visual": "Door opens: papa sits at the table, his thali still covered, and looks up",
     "vo": [("tell", [("और दरवाजा खोला तो", "AUR DARWAJA KHOLA TO"),
                      ("पापा भूखे बैठे थे।", "PAPA BHOOKHE BAITHE THE.")], 0.04)]},

    {"key": "photo", "text": "WAHI CHEHRA",
     "visual": "Camera pushes into Ram ji's picture: the same face, smiling; golden light",
     "vo": [("awe", [("तभी राम जी की", "TABHI RAM JI KI"),
                     ("फोटो देखी उसमें", "PHOTO DEKHI USMEIN"),
                     ("वही चेहरा मुस्कुरा रहा था।", "WAHI CHEHRA MUSKURA RAHA THA.")], 0.04)]},

    {"key": "jai", "text": "JAI SHRI RAM",
     "visual": "Papa hugs his son, golden Shri Ram blesses them; loop into the hook",
     "vo": [("punch", [("जो मानता है वो लिखे", "JO MAANTA HAI WO LIKHE"),
                       ("जय श्री राम।", "JAI SHRI RAM.")], 0.0)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "PAPA": hexc("#9AD0FF"), "LADKAR": hexc("#FF5A5A"), "AADHI": hexc("#9AD0FF"), "STATION": GOLD_HI,
    "SHAANT": GOLD_HI, "SAMAJHTE": hexc("#FF5A5A"), "VACHAN": SAFF, "CHAUDAH": SAFF, "VAN": hexc("#9BE07A"),
    "AANKHEN": hexc("#9AD0FF"), "DAUDA": hexc("#9BE07A"), "BHOOKHE": GOLD_HI, "RAM": SAFF, "WAHI": GOLD_HI,
    "CHEHRA": GOLD_HI, "MUSKURA": GOLD_HI, "SHRI": SAFF,
})


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def events(self, d):
        return [(0.05, "thud"), (min(0.7, d * 0.5), "soft_thud")]

    def draw(self, ctx, t, d):
        shk = 6 * math.sin(t * 40) * math.exp(-t * 3)
        cam_begin(ctx, W / 2 + shk, FEET - 380, 1.08 + 0.05 * clamp(t / max(d, 0.1)), W / 2, H * 0.52)
        home_night(ctx, t, lit=0.7)
        papa(ctx, 300, FEET, PS, t, pose="point", mood="angry")
        boy(ctx, 780, FEET, BS, t, pose="point", mood="angry", look=(-0.8, 0.0), flip=True)
        cam_end(ctx)


class Station(Cued):
    def events(self, d):
        return [(0.1, "tick"), (min(1.4, d * 0.6), "tock")]

    def draw(self, ctx, t, d):
        u = ease_out_cubic(clamp(t / max(d * 0.8, 0.3)))
        station_bg(ctx, t, train=clamp(t / max(d, 0.1)))
        x = lerp(1140, 700, u)
        bag(ctx, x - 150, FEET)
        boy(ctx, x, FEET, BS, t * (1.0 if u < 0.98 else 0.2), pose="run" if u < 0.95 else "drop", mood="sad",
            look=(-0.6, 0.2), flip=True)


class Bench(Cued):
    def beats(self, d):
        return {"aadmi": self.cue("SHAANT", d * 0.6)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["aadmi"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        app = ease_out_cubic(clamp((t - b["aadmi"] + 0.4) / 0.7))
        station_bg(ctx, t)
        bench_back(ctx, 510, FEET, w=760)
        boy(ctx, 720, FEET, BS, t, pose="tired", mood="low", look=(0.0, 0.4), seated=True)
        pathik(ctx, 290, FEET, MS, t, pose="sit", look=(0.6, 0.1), a=app, glow_a=0.5 * app)
        if 0 < app < 1:
            sparkle_burst(ctx, 290, FEET - 380, app, c=GOLDEN, n=12, r=150)
        bench(ctx, 510, FEET, w=760)
        sit_legs(ctx, None, 720)
        if app > 0:
            group(ctx, app, lambda: sit_legs(ctx, 290, None))   # his legs appear with him
        bag(ctx, 960, FEET)


class Puchha(Cued):
    def beats(self, d):
        return {"bola": self.cue("LADKA", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["bola"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ans = t > b["bola"]
        cam_begin(ctx, 510, FEET - 420, 1.32, W / 2, H * 0.5)
        station_bg(ctx, t)
        bench_back(ctx, 510, FEET, w=760)
        pathik(ctx, 300, FEET, MS, t, pose="talk" if not ans else "sit", look=(0.8, 0.0), glow_a=0.3)
        boy(ctx, 720, FEET, BS, t, pose="point" if ans else "tired", mood="angry" if ans else "low",
            look=(-0.8, 0.0), flip=ans, seated=True)
        bench(ctx, 510, FEET, w=760)
        sit_legs(ctx, 300, 720)
        cam_end(ctx)


class Vachan(Cued):
    def beats(self, d):
        return {"vachan": self.cue("VACHAN", d * 0.35), "van": self.cue("CHAUDAH", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(b["vachan"], "shimmer"), (b["van"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        bub = ease_out_cubic(clamp((t - b["vachan"] + 0.3) / 0.6))
        station_bg(ctx, t)
        bench_back(ctx, 510, FEET, w=760)
        pathik(ctx, 290, FEET, MS, t, pose="talk", look=(0.8, 0.0), glow_a=0.45)
        boy(ctx, 720, FEET, BS, t, pose="drop", mood="shock" if t > b["van"] else "neutral", look=(-0.9, -0.2),
            seated=True)
        bench(ctx, 510, FEET, w=760)
        sit_legs(ctx, 290, 720)
        u = clamp((t - b["vachan"]) / max(d - b["vachan"], 0.5))
        memory_bubble(ctx, 600, 470, 230, t, bub, lambda: forest_inside(ctx, t, u))


class Daud(Cued):
    def beats(self, d):
        return {"dauda": self.cue("DAUDA", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["dauda"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        run = ease_out_cubic(clamp((t - b["dauda"]) / 1.1))
        station_bg(ctx, t)
        bench_back(ctx, 510, FEET, w=760)
        pathik(ctx, 290, FEET, MS, t, pose="sit", look=(0.6, 0.0), glow_a=0.5)
        bench(ctx, 510, FEET, w=760)
        sit_legs(ctx, 290, None)
        if t < b["dauda"]:
            boy(ctx, 720, FEET, BS, t, pose="tired", mood="cry", look=(-0.6, 0.0), seated=True)
            bench(ctx, 510, FEET, w=760)
            sit_legs(ctx, None, 720)
        else:
            boy(ctx, lerp(760, 1250, run), FEET, BS, t, pose="run", mood="cry", look=(0.8, 0.0))


class Ghar(Cued):
    def beats(self, d):
        return {"khola": self.cue("DARWAJA", 0.3), "papa": self.cue("BHOOKHE", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(b["khola"] + 0.2, "pick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        op = ease_out_cubic(clamp((t - b["khola"]) / 0.6))
        home_night(ctx, t, lit=0.6, door_open=op)
        papa(ctx, 360, FEET + 150 * PS, PS, t, pose="lap", mood="cry" if t > b["papa"] else "sad")
        dining_table(ctx, 360, FEET, t, cover=1.0)
        if op > 0.3:
            boy(ctx, 940, FEET, BS, t, pose="drop", mood="cry", look=(-0.9, 0.0), flip=True,
                a=clamp((op - 0.3) / 0.4))


class Photo(Cued):
    def beats(self, d):
        return {"chehra": self.cue("CHEHRA", d * 0.6), "muskura": self.cue("MUSKURA", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh"), (b["chehra"], "shimmer"), (b["muskura"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        push = ease_out_cubic(clamp(t / max(b["chehra"], 0.5)))
        lit = ease_out_cubic(clamp((t - b["chehra"] + 0.2) / 0.6))
        cam_begin(ctx, lerp(W / 2, 560, push), lerp(H * 0.5, 500, push), lerp(1.0, 2.3, push), W / 2, H * 0.42)
        home_night(ctx, t, lit=0.6 + 1.2 * lit)
        papa(ctx, 360, FEET + 150 * PS, PS, t, pose="lap", mood="cry")
        dining_table(ctx, 360, FEET, t)
        boy(ctx, 820, FEET, BS, t, pose="stand", mood="shock", look=(-0.6, -0.8), flip=True)
        if lit > 0:
            sparkle_burst(ctx, 560, 470, clamp((t - b["muskura"]) / 0.7), c=GOLDEN, n=14, r=120)
        cam_end(ctx)


class Jai(Cued):
    def events(self, d):
        return [(0.1, "ghanti")]

    def draw(self, ctx, t, d):
        rise = ease_out_cubic(clamp(t / 0.8))
        home_night(ctx, t, lit=1.4)
        ram_light(ctx, 820, 0.74, t, a=0.9 * rise)
        dv.petals(ctx, t, n=22, seed=23, a=0.8)
        papa(ctx, 250, FEET, PS, t, pose="hug", mood="cry")
        boy(ctx, 430, FEET, BS, t, pose="hug", mood="cry_closed", look=(-0.5, 0.0), flip=True)
        x = clamp((t - (d - 0.45)) / 0.45)
        if x > 0:
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(x)


SCENE_CLASSES = {"hook": Hook, "station": Station, "bench": Bench, "puchha": Puchha, "vachan": Vachan,
                 "daud": Daud, "ghar": Ghar, "photo": Photo, "jai": Jai}

UPLOAD = {
    "titles": [
        "Papa Se Lad Ke Ghar Chhoda... Station Par Kaun Mila? #shorts",
        "Aadhi Raat Ghar Chhod Ke Bhaga... Phir Ram Ji Ki Photo Dekhi #shorts",
        "Papa Nahi Samajhte Bola... Ek Line Ne Use Ghar Lauta Diya #shorts",
    ],
    "thumb_text": "KAUN THA?",
    "queries": [
        "ram ji ki kahani",
        "papa ki kahani",
        "emotional story hindi",
    ],
    "description": """
Ram ji ki kahani aur papa ki kahani ek saath: papa se ladkar wo aadhi raat ko ghar chhodkar station pahunch gaya.
Bench par ek shaant aadmi mila, jisne bas ek baat kahi - ek beta pita ke vachan par chaudah saal van mein raha tha.
Wo ghar bhaga to papa bhookhe baithe raah dekh rahe the... aur phir Ram ji ki photo mein jo dikha, wo aap khud dekhiye.

Kalpanik prerak katha. Jai Shri Ram.

Galti kiski thi - bete ki jo ghar chhod gaya, ya papa ki jo samajh nahi paaye? Comment mein likhiye.
""",
    "tags": [
        "ram ji ki kahani", "jai shri ram", "papa ki kahani", "father son story", "karm aur kripa",
        "emotional story hindi", "vanvaas", "pita ka vachan", "divya rahasya", "prerak katha", "shorts",
    ],
    "hashtags": ["#Shorts", "#JaiShriRam", "#Papa"],
    "pinned_comment": "Galti kiski thi - bete ki jo ghar chhod gaya, ya papa ki jo samajh nahi paaye? 🙏 Apni raay "
                      "neeche likho. Aur agar aapki bhi ghar mein kisi se baat band hai to likho, hum sab milke Ram "
                      "ji se prarthana karenge ki rishta phir se jud jaaye. Jai Shri Ram",
}


def thumbnail(ctx):
    station_bg(ctx, 0.5)
    bench_back(ctx, 510, FEET, w=760)
    boy(ctx, 720, FEET, BS, 0.5, pose="tired", mood="cry", look=(-0.6, 0.0), seated=True)
    pathik(ctx, 290, FEET, MS, 0.5, pose="talk", look=(0.8, 0.0), glow_a=0.9)
    bench(ctx, 510, FEET, w=760)
    sit_legs(ctx, 290, 720)
    ram_photo(ctx, 860, 560, 0.5, s=1.0, lit=1.2)
    text(ctx, "PAPA SE LADKAR", 540, 1330, 112, hexc("#FFFFFF"), font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "STATION PE KAUN?", 540, 1470, 118, SAFF, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=20)
