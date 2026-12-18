"""28 Din, 28 Geeta Niyam - Day 17: Kaun Sa Dost Chhodna Hai (~22 s, 6 scenes / 12 shots, loop). 18 Dec 2026.

Day 16 ended with "kal Krishna batayenge, kaun sa dost chhodna hai" - this episode answers it.

  1. kheench - a red-eyed friend's shadow pulls Ankit's one hand, Shri Krishna holds the other -> Ankit's torn face
  2. raat     - the night before the interview: books open, Vikki's shadow laughs at him -> his hurt face
  3. bole     - Shri Krishna speaks from the altar light -> the shadow sinks while gold light lifts Ankit
  4. cut      - his thumb cuts Vikki's call -> he studies all night, the clock runs to dawn
  5. pass     - morning: Ankit raises the job letter, Shri Krishna smiling behind -> close-up of the letter, mor-pankh on it
  6. kal      - an hourglass glows in Krishna's hands: tomorrow's niyam; loop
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
from core import murti as m
from core import parivar as p
import core.devta as dv
from core.kurukshetra import cloud
from core.murti import GOLD_L, form, soft, stroke, tube

from kathas.geeta_niyam_01_phone import GOLD_A, SAFF, wall_clock
from kathas.geeta_niyam_07_fal import _film_grain
from kathas.geeta_niyam_15_sapna import backdrop, camera, flash, rays, shade, sparkle_burst, sparks
from kathas.geeta_niyam_16_parchi import blue_palm, dost, mor_pankh, offer_letter, petals_gold

TOPIC = "28 DIN 28 GEETA NIYAM DAY 17 BURI SANGAT KAUN SA DOST CHHODNA HAI"
OUTPUTS = {"edge": "geeta_niyam_17_dost_short.mp4", "files": "geeta_niyam_17_dost_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 70
MUSIC_SEED = 1717
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45

SOURCES = [
    "Bhagavad Gita 6.5-6.6 (uddhared atmanatmanam: lift yourself up, never drag yourself down; the mind is your friend or your enemy) - "
    "applied to friendship in simple words; the line 'jo neeche kheenche vo dost nahi hota' is our paraphrase, not a verse.",
    "Bhagavad Gita 2.62-2.63 (what we keep company with grows into desire, anger and confusion).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit and Vikki are fictional everyday characters).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("kheench", "A red-eyed friend's shadow pulls one of Ankit's hands, Shri Krishna holds the other; Ankit's torn face",
       [("कृष्ण ने आज अंकित को,", "KRISHNA NE AAJ ANKIT KO,"), ("उसके पक्के दोस्त से", "USKE PAKKE DOST SE"), ("दूर क्यों किया।", "DOOR KYUN KIYA.")], "build"),
    _s("raat", "Night before the interview, books open; Vikki's shadow laughs at him; his hurt face",
       [("इंटरव्यू से पहली रात,", "INTERVIEW SE PEHLI RAAT,"), ("विक्की ने कहा कि", "VIKKI NE KAHA KI"), ("तू कुछ नहीं कर पाएगा।", "TU KUCH NAHI KAR PAAYEGA.")], "low"),
    _s("bole", "Shri Krishna speaks from the altar light; the shadow sinks while gold light lifts Ankit",
       [("तब कृष्ण बोले,", "TAB KRISHNA BOLE,"), ("नीचे खींचे", "NEECHE KHEENCHE"), ("वो दोस्त नहीं होता।", "VO DOST NAHI HOTA.")], "awe"),
    _s("cut", "His thumb cuts Vikki's call; he studies all night as the clock runs to dawn",
       [("अंकित ने विक्की का", "ANKIT NE VIKKI KA"), ("फोन काटा,", "PHONE KAATA,"), ("तो रात भर", "TO RAAT BHAR"), ("पढ़ाई हो पाई।", "PADHAI HO PAAYI.")]),
    _s("pass", "Morning: Ankit raises his job letter, Shri Krishna smiles behind him; the letter with a mor-pankh on it",
       [("अगले दिन इंटरव्यू में,", "AGLE DIN INTERVIEW MEIN,"), ("वो पास हो गया।", "VO PAAS HO GAYA.")], "punch"),
    _s("kal", "An hourglass glows in Shri Krishna's hands; cross-fade to scene 1",
       [("कल का गीता नियम,", "KAL KA GEETA NIYAM,"), ("समय की असली कीमत।", "SAMAY KI ASLI KEEMAT.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "ANKIT": hexc("#9AD0FF"), "DOST": hexc("#FF8A80"), "DOOR": SAFF, "KYUN": SAFF, "VIKKI": hexc("#FF8A80"),
    "KUCH": hexc("#FF8A80"), "NEECHE": hexc("#FF8A80"), "NAHI": hexc("#FF8A80"), "KAATA": SAFF, "PADHAI": hexc("#69F0AE"), "PAAS": hexc("#69F0AE"),
    "SAMAY": GOLD_A, "KEEMAT": GOLD_A, "INTERVIEW": GOLD_A,
})

RED = hexc("#FF3A2A")


# =============================================================================
# Props
# =============================================================================
def phone(ctx, x, y, s, t, ring=1.0, cut=0.0):
    """His phone, Vikki calling; cut = 0..1 the red button is pressed and the screen goes dark."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -120, -230, 240, 460, 34)
    rgba(ctx, hexc("#14161E"))
    ctx.fill()
    rrect(ctx, -108, -214, 216, 428, 26)
    g = cairo.LinearGradient(0, -214, 0, 214)
    g.add_color_stop_rgb(0, *hexc("#3A1A2A")[:3])
    g.add_color_stop_rgb(1, *hexc("#120A14")[:3])
    ctx.set_source(g)
    ctx.fill()
    on = 1 - cut
    if on > 0:
        r = 52 + 8 * math.sin(t * 12) * ring
        circle(ctx, 0, -90, r, hexc("#2A1218"), on)
        m.silhouette(ctx, lambda: (circle(ctx, 0, -112, 22, (0, 0, 0)), circle(ctx, 0, -60, 36, (0, 0, 0))), hexc("#08040A"), None)
        for d in (-1, 1):
            soft(ctx, d * 8, -114, 6, 4, RED, 0.9 * on)
        text(ctx, "VIKKI", 0, 10, 44, (1, 1, 1), font=CAPTION_FONT, bold=False, a=on)
        text(ctx, "CALLING", 0, 52, 26, hexc("#C8B8C8"), font=CAPTION_FONT, bold=False, a=on)
    for dx, col in ((-56, "#E8323E"), (56, "#2EB85A")):
        circle(ctx, dx, 150, 32 - (8 * cut if dx < 0 else 0), hexc(col), on if dx > 0 else 1)
        line(ctx, [(dx - 14, 150), (dx + 14, 150)], (1, 1, 1), 5, on if dx > 0 else 1)
    ctx.restore()


def hourglass(ctx, x, y, s, t, u=0.5):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, 0, 260, GOLD_L, 0.6)
    for d in (-1, 1):
        form(ctx, [(-90, d * 150), (90, d * 150), (90, d * 130), (-90, d * 130)], hexc("#E8B060"), hexc("#7A4A10"), (0, d * 150), (0, d * 130), k=0.02, w=1.4)
    for d in (-1, 1):
        line(ctx, [(d * 80, -130), (d * 80, 130)], hexc("#8A5A1E"), 8)
    ctx.move_to(-70, -130)
    ctx.curve_to(-70, -40, -10, -20, -8, 0)
    ctx.curve_to(-10, 20, -70, 40, -70, 130)
    ctx.line_to(70, 130)
    ctx.curve_to(70, 40, 10, 20, 8, 0)
    ctx.curve_to(10, -20, 70, -40, 70, -130)
    ctx.close_path()
    rgba(ctx, hexc("#D8F0FF"), 0.35)
    ctx.fill_preserve()
    stroke(ctx, hexc("#FFFFFF"), 2, 0.7)
    top = 120 * (1 - u)
    m.smooth(ctx, [(-60 * (1 - u) - 6, -14 - top), (60 * (1 - u) + 6, -14 - top), (6, -10), (-6, -10)], k=0.1)
    rgba(ctx, hexc("#FFC84A"))
    ctx.fill()
    m.smooth(ctx, [(-70, 128), (70, 128), (40 * u + 4, 128 - 110 * u), (-40 * u - 4, 128 - 110 * u)], k=0.2)
    rgba(ctx, hexc("#FFC84A"))
    ctx.fill()
    line(ctx, [(0, -6), (0, 128 - 100 * u)], hexc("#FFE08A"), 3, 0.8 + 0.2 * math.sin(t * 20))
    ctx.restore()


def pull_arm(ctx, x0, y0, x1, y1, t):
    """The shadow friend's dark arm gripping Ankit's wrist."""
    tube(ctx, [(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 20 + 6 * math.sin(t * 9)), (x1, y1)], [30, 26, 20], (hexc("#2A1020"), hexc("#18060E"), hexc("#06020A")), 10, 0)
    soft(ctx, x1, y1, 30, 26, hexc("#18060E"), 0.95)


# =============================================================================
# Shots
# =============================================================================
def hook_wide(ctx, t):
    """The tug of war: the red-eyed shadow pulls Ankit's left hand, Shri Krishna holds his right."""
    p.room(ctx, t, 0.55, 0.0, altar=0.6)
    soft(ctx, 120, 760, 420, 760, hexc("#2A0410"), 0.55)                      # the dark side
    glow(ctx, 900, 760, 640, hexc("#FFD27A"), 0.6)
    rays(ctx, 920, 700, t, 0.45)
    tug = 10 * math.sin(t * 5)
    soft(ctx, 70, 1600, 180, 28, (0, 0, 0), 0.6)
    dost(ctx, 70 - tug * 0.5, 1600, 1.02, t, bad=True, seed=3)
    soft(ctx, 520, 1640, 220, 32, (0, 0, 0), 0.6)
    p.ankit(ctx, 520 - tug * 0.3, 1640, 1.05, t, pose="stand", mood="sad", look=(-0.5, 0), joints=((-150, -640), (-246, -650)), kind="fist", lit=0.2)
    pull_arm(ctx, 160 - tug * 0.5, 905, 520 - tug * 0.3 - 246 * 1.05, 1640 - 650 * 1.05, t)
    soft(ctx, 930, 1560, 210, 30, (0, 0, 0), 0.5)
    m.krishna(ctx, 930, 1560, 1.04, t, joints=((-130, -640), (-170, -580), (124, -570), (106, -466)), kinds=("open", "relaxed"), look=-0.6)
    sparks(ctx, t, 20, GOLD_L, a=0.7)


class Kheench(Cued):
    def beats(self, d):
        return {"c": max(1.3, self.cue("USKE", d * 0.4) - 0.05)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, ease_in_out(clamp(t / c))), 540, 900)
            hook_wide(ctx, t)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            backdrop(ctx, t, z=2.0, fx=500, dark=0.7, wind=0.0, veil=0.4)
            soft(ctx, 80, 700, 420, 700, hexc("#3A0410"), 0.6)
            glow(ctx, 1000, 700, 600, hexc("#FFC860"), 0.55)
            s = lerp(2.5, 2.75, u)
            p.ankit(ctx, 540, 720 + 800 * s, s, t, mood="sad", look=(lerp(-0.7, 0.7, u), 0), lit=0.15)
        hook_text(ctx, t, "KRISHNA NE DOST SE", "DOOR KYUN KIYA?", hold=2.6, fade=0.3, y=196)
        _film_grain(ctx, t)


def vikki_laugh(ctx, x, y, s, t):
    dost(ctx, x, y, s, t, bad=True, seed=5)
    q = abs(math.sin(t * 9))
    m.smooth(ctx, [(x - 16 * s, y - 770 * s), (x + 16 * s, y - 770 * s), (x + 10 * s, y - (758 - 10 * q) * s), (x - 10 * s, y - (758 - 10 * q) * s)], k=0.2)
    rgba(ctx, RED, 0.9)
    ctx.fill()


class Raat(Cued):
    def beats(self, d):
        return {"v": max(1.4, self.cue("VIKKI", d * 0.4) - 0.05)}

    def events(self, d):
        return [(0.1, "tick"), (self.beats(d)["v"], "soft_thud")]

    def draw(self, ctx, t, d):
        v = self.beats(d)["v"]
        if t < v:
            u = clamp(t / v)
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 500, 1100)
            p.room(ctx, t, 0.9, 0.0, altar=0.5)
            rrect(ctx, 200, 1390, 680, 40, 8)                                 # his desk
            rgba(ctx, hexc("#6A3E1E"))
            ctx.fill()
            for x in (230, 830):
                ctx.rectangle(x, 1420, 24, 300)
                rgba(ctx, hexc("#4A2A12"))
                ctx.fill()
            p.ankit(ctx, 540, 1720, 1.0, t, pose="read", mood="calm", look=(0, 0.5))
            p.kitab(ctx, 780, 1240, 0.8)
            ctx.restore()
            p.lamplight(ctx, 540, 1100, 1100, dark=0.5)
        else:
            u = ease_in_out(clamp((t - v) / (d - v)))
            backdrop(ctx, t, z=1.9, fx=520, dark=0.95, wind=0.0, veil=0.5)
            q = ease_out_back(clamp((t - v) / 0.5))
            vikki_laugh(ctx, 830, 1900 - 80 * q, 1.7, t)
            s = lerp(2.45, 2.65, u)
            p.ankit(ctx, 420, 740 + 800 * s, s, t, mood="sad" if u < 0.5 else "cry", tear=clamp(u * 1.4 - 0.3), look=(0.5, 0.3), lit=0.15)
            flash(ctx, t, v, "#FF3A2A", 0.25, 0.25)
        _film_grain(ctx, t)


class Bole(Cued):
    def beats(self, d):
        return {"n": max(1.2, self.cue("NEECHE", d * 0.4) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "shimmer"), (b["n"], "ghanti")]

    def draw(self, ctx, t, d):
        n = self.beats(d)["n"]
        if t < n:
            u = ease_in_out(clamp(t / n))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 640, 900)
            p.room(ctx, t, 0.6, 0.0, altar=1.0)
            glow(ctx, 760, 720, 720, hexc("#FFD27A"), 0.7)
            rays(ctx, 760, 700, t, 0.6)
            soft(ctx, 760, 1560, 220, 30, (0, 0, 0), 0.5)
            m.krishna(ctx, 760, 1560, 1.1, t, joints=((-146, -600), (-222, -628), (124, -570), (106, -466)), kinds=("open", "relaxed"), look=-0.5,
                      mouth=0.25 + 0.25 * math.sin(t * 11))
            soft(ctx, 280, 1640, 220, 30, (0, 0, 0), 0.5)
            p.ankit(ctx, 280, 1640, 1.08, t, pose="namaste", mood="hope", look=(0.7, -0.5), lit=0.3)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - n) / (d - n)))
            g = cairo.LinearGradient(0, 0, 0, H)
            for at, col in ((0, "#FFE8B0"), (0.45, "#F2B060"), (0.62, "#5A2A3A"), (1, "#0A040C")):
                g.add_color_stop_rgb(at, *hexc(col)[:3])
            ctx.set_source(g)
            ctx.paint()
            rays(ctx, 540, 300, t, 0.8)
            for k in range(6):
                cloud(ctx, -40 + 220 * k + 10 * math.sin(t + k), 420 + 60 * rnd(k, 3), 1.0, hexc("#FFF4DC"), hexc("#E0A870"), seed=k + 40)
            sink = 700 * u
            ctx.save()                                                        # the shadow friend sinks into the dark
            ctx.rectangle(-200, -200, W + 400, 1460)
            ctx.clip()
            vikki_laugh(ctx, 760, 1700 + sink, 1.25, t)
            ctx.restore()
            soft(ctx, 540, 1460, 900, 80, hexc("#0A040C"), 0.8)
            lift = 160 * u
            glow(ctx, 330, 1000 - lift, 380, hexc("#FFE08A"), 0.6)
            p.ankit(ctx, 330, 1450 - lift, 1.0, t, pose="stand", mood="hope", look=(0.4, -0.7), lit=0.4)
            blue_palm(ctx, 520, 980 - lift, 0.5)
            sparks(ctx, t, 30, GOLD_L)
        _film_grain(ctx, t)


class Cut(Cued):
    HARD_CUT = True

    def beats(self, d):
        k = max(1.0, self.cue("KAATA", d * 0.35))
        return {"k": k, "r": max(k + 0.4, self.cue("RAAT", d * 0.55) - 0.1)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "beep"), (b["k"], "pop"), (b["r"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["r"]:
            backdrop(ctx, t, z=2.2, fx=540, dark=0.95, wind=0.0, veil=0.55)
            cut = ease_in_out(clamp((t - b["k"] + 0.1) / 0.3))
            buzz = 6 * math.sin(t * 50) * (1 - cut)
            tube(ctx, [(640, 2100), (600, 1500), (560, 1200)], [130, 110, 90], p.ANKIT_SKIN, 22, 2)
            phone(ctx, 540 + buzz, 880, 1.9, t, 1 - cut, cut)
            press = lerp(260, 140, ease_in_out(clamp((t - b["k"] + 0.45) / 0.4)))
            tube(ctx, [(300, 1500), (380, 1290), (430 + 0.2 * (260 - press), 880 + 150 * 1.9 * 0.82 + press * 0.2)], [56, 44, 30], p.ANKIT_SKIN, 18, 2)
            if cut > 0:
                sparkle_burst(ctx, 434, 1165, clamp((t - b["k"]) / 0.5), n=14, r=180)
        else:
            u = clamp((t - b["r"]) / (d - b["r"]))
            ctx.save()
            camera(ctx, 1.0, 540, 1000)
            p.room(ctx, t, 1 - u, 0.0, altar=0.6)
            soft(ctx, 205, 540, 600, 600, hexc("#FFD890"), 0.6 * u)
            rrect(ctx, 200, 1390, 680, 40, 8)
            rgba(ctx, hexc("#6A3E1E"))
            ctx.fill()
            p.ankit(ctx, 540, 1720, 1.0, t, pose="read", mood="firm", look=(0, 0.5))
            p.kitab(ctx, 790, 1240, 0.8)
            ctx.restore()
            wall_clock(ctx, 860, 420, t, spin=u * 8)
            p.lamplight(ctx, 540, 1100, 1100, dark=0.5 * (1 - u))
        _film_grain(ctx, t)


def morning(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, col in ((0, "#3A8AD8"), (0.45, "#A8D8F4"), (0.7, "#FFE9B8"), (1, "#F2C890")):
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    ctx.set_source(g)
    ctx.paint()
    glow(ctx, 860, 380, 520, hexc("#FFF0B0"), 0.9)
    circle(ctx, 860, 380, 80, hexc("#FFF8D8"))
    for k in range(4):
        cloud(ctx, -40 + 330 * k + (t * 20) % 60, 260 + 90 * rnd(k, 5), 0.9, hexc("#FFFFFF"), hexc("#B8D8F0"), seed=k + 50)
    for k in range(7):                                                        # city skyline
        x, w, h = -40 + 170 * k, 140, 260 + 220 * rnd(k, 6)
        ctx.rectangle(x, 1300 - h, w, h + 10)
        rgba(ctx, m.mix(hexc("#8AA8C8"), hexc("#FFFFFF"), 0.3 * rnd(k, 7)))
        ctx.fill()
        for j in range(int(h // 60)):
            for i in range(3):
                ctx.rectangle(x + 20 + 40 * i, 1300 - h + 24 + 60 * j, 22, 30)
                rgba(ctx, hexc("#E8F4FF"), 0.7)
                ctx.fill()
    g = cairo.LinearGradient(0, 1300, 0, H)
    for at, col in ((0, "#C8B8A0"), (1, "#6A5A48")):
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    ctx.rectangle(-200, 1300, W + 400, H)
    ctx.set_source(g)
    ctx.fill()


class Pass(Cued):
    def beats(self, d):
        return {"p": max(1.2, self.cue("PAAS", d * 0.55) - 0.1)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["p"], "kaching"), (self.beats(d)["p"] + 0.1, "shimmer")]

    def draw(self, ctx, t, d):
        q = self.beats(d)["p"]
        if t < q:
            u = ease_in_out(clamp(t / q))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 1000)
            morning(ctx, t)
            soft(ctx, 540, 1700, 240, 32, (0, 0, 0), 0.5)
            p.ankit(ctx, 540, 1700, 1.1, t, pose="carry", mood="firm", walk=0.6, look=(0, -0.2))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - q) / (d - q)))
            pop = ease_out_back(clamp((t - q) / 0.4))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 1000)
            morning(ctx, t)
            m.krishna(ctx, 800, 1500, 1.0, t, a=0.55, joints=((-146, -600), (-204, -690), (124, -570), (106, -466)), kinds=("open", "relaxed"), look=-0.5)
            hop = abs(math.sin(t * 7))
            soft(ctx, 420, 1720, 230 - 50 * hop, 32, (0, 0, 0), 0.5)
            ctx.save()
            ctx.translate(420, 1720 - 50 * hop * pop)
            p.ankit(ctx, 0, 0, 1.18, t, mood="joy", joints=((-156, -742), (-142, -862)), kind="fist",
                    front=lambda c: (offer_letter(c, 148, -930, 0.95, 0.14), mor_pankh(c, 176, -990, 0.55, 0.4)))
            ctx.restore()
            ctx.restore()
            petals_gold(ctx, t)
            flash(ctx, t, q, "#FFF6D0", 0.6, 0.3)
        _film_grain(ctx, t)


class Kal(Cued):
    def events(self, d):
        return [(0.1, "tick"), (0.6, "tock")]

    def draw(self, ctx, t, d):
        u = clamp(t / d)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, col in ((0, "#1A1A48"), (0.5, "#5A3A7A"), (0.75, "#E89A5A"), (1, "#2A1410")):
            g.add_color_stop_rgb(at, *hexc(col)[:3])
        ctx.set_source(g)
        ctx.paint()
        rays(ctx, 540, 820, t, 0.6)
        ctx.save()
        camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 540, 900)
        m.krishna(ctx, 540, 1600, 1.15, t, joints=((-140, -560), (-74, -520), (140, -560), (74, -520)), kinds=("open", "open"), look=0.0,
                  front=lambda c: hourglass(c, 0, -480, 0.55, t, 0.2 + 0.6 * u))
        ctx.restore()
        sparks(ctx, t, 24, GOLD_L)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0)
            hook_text(ctx, 0.0, "KRISHNA NE DOST SE", "DOOR KYUN KIYA?", y=196)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Kheench, Raat, Bole, Cut, Pass, Kal]
SCENE_CLASSES = {"kheench": Kheench, "raat": Raat, "bole": Bole, "cut": Cut, "pass": Pass, "kal": Kal}

UPLOAD = {
    "titles": [
        "Krishna Ne Ankit Ko Pakke Dost Se Door Kyun Kiya? | Geeta Niyam 17 #shorts",
        "Jo Neeche Kheenche Vo Dost Nahi... Krishna Ka Jawab | Geeta Niyam 17 #shorts",
        "Interview Se Pehli Raat Dost Ne Kaha Tu Kuch Nahi Kar Payega | Geeta Niyam 17 #shorts",
    ],
    "title": "Krishna Ne Ankit Ko Pakke Dost Se Door Kyun Kiya? | Geeta Niyam 17 #shorts",
    "thumb_text": "DOST SE DOOR KYUN",
    "queries": ["krishna geeta niyam", "buri sangat geeta", "sachcha dost kaun"],
    "description": (
        "Krishna Geeta Niyam 17: Krishna ne Ankit ko uske pakke dost se door kyun kiya? Interview se pehli raat dost Vikki ne kaha, "
        "tu kuch nahi kar payega. Tab Krishna ki seekh yaad aayi: jo neeche kheenche, vo dost nahi hota. Bhagavad Gita (6.5) kehti hai: "
        "khud ko upar uthao, kabhi neeche mat girao. Ankit ne phone kaata, raat bhar padha, aur agle din interview mein pass ho gaya.\n\n"
        "Aaj ka niyam: jo baat baat par aapko chhota mehsoos karaye, us sangat se thodi doori banao.\n\n"
        "28 Din, 28 Geeta Niyam - Day 17. Kalpanik prerak katha: Ankit aur Vikki kalpanik kirdaar hain."
    ),
    "tags": ["geeta niyam", "krishna", "28 din 28 geeta niyam", "buri sangat", "sachcha dost", "bhagavad gita 6.5", "geeta gyan", "interview motivation",
             "divya rahasya"],
    "hashtags": ["#Shorts", "#GeetaGyan", "#Krishna"],
    "pinned_comment": (
        "Bachpan ka dost baar baar neeche kheenche to kya karein: DOORI bana lein, ya ek baar SAMJHAYEIN? 🙏 Apna jawab aur wajah likho!"
    ),
}


def thumbnail(ctx):
    hook_wide(ctx, 0.4)
    hook_text(ctx, 0.0, "KRISHNA NE DOST SE", "DOOR KYUN KIYA?", y=196)
    text(ctx, "GEETA NIYAM - DAY 17", 540, 1690, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
