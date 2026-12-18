"""28 Din, 28 Geeta Niyam - Day 19: Rishton Mein Samman (~22 s, 6 scenes / 12 shots, loop). Slot Sun 20 Dec 5:30 PM.

Day 18 ended with "kal ka geeta niyam, rishton mein samman" - this episode answers it. New person: Papa (kurta, brown
Nehru vest, grey hair, moustache, gold-rim glasses), his own figure in the parivar kit.

  1. jhuka  - frame 0 = the payoff: Ankit on his knees, Papa's hand on his head, golden Krishna behind -> Papa's wet smile
  2. chidh  - Papa holds out his new phone, Ankit stays on his own -> close-up: Ankit snaps "aapse nahi hoga", Papa lowers it
  3. pankh  - a mor-pankh drifts down from the home altar -> it lands on the childhood photo: Papa teaching little Ankit to walk
  4. maafi  - Ankit's hands touch Papa's feet -> Papa pulls him into a hug, golden Krishna smiling behind
  5. call   - Ankit explains the phone with open hands -> Papa laughs on his first video call (Maa on the screen)
  6. kal    - Shri Krishna with a glowing white lotus and the Sudarshan: tomorrow's niyam; loop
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
from core.murti import GOLD_L, form, soft, stroke, tube

from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _film_grain
from kathas.geeta_niyam_15_sapna import backdrop, camera, flash, rays, shade, sparks
from kathas.geeta_niyam_16_parchi import mor_pankh, petals_gold
from kathas.krishna_virat_roop import chakra

TOPIC = "28 DIN 28 GEETA NIYAM DAY 19 RISHTON MEIN SAMMAN PAPA KA PHONE"
OUTPUTS = {"edge": "geeta_niyam_19_rishte_short.mp4", "files": "geeta_niyam_19_rishte_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 78
MUSIC_SEED = 1919
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45

SOURCES = [
    "Bhagavad Gita 17.15 (anudvega-karam vakyam satyam priya-hitam: speech that does not hurt, true, kind and helpful is the "
    "austerity of speech) - applied to talking with parents in simple words, not quoted as a verse in the Short.",
    "Bhagavad Gita 17.14 (honouring elders and teachers is the austerity of the body).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit and his Papa are fictional everyday characters).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("jhuka", "Ankit on his knees, Papa's hand on his head, golden Shri Krishna behind; Papa's wet smile",
       [("पापा के आगे अंकित को,", "PAPA KE AAGE ANKIT KO,"), ("कृष्ण ने", "KRISHNA NE"), ("क्यों झुका दिया।", "KYUN JHUKA DIYA.")], "build"),
    _s("chidh", "Papa holds out his new phone; Ankit snaps without looking up, Papa lowers the phone, hurt",
       [("पापा ने फोन", "PAPA NE PHONE"), ("सीखना चाहा,", "SEEKHNA CHAHA,"), ("तो अंकित बोला कि", "TO ANKIT BOLA KI"), ("आपसे नहीं होगा।", "AAPSE NAHI HOGA.")], "low"),
    _s("pankh", "A mor-pankh drifts down from the home altar and lands on the childhood photo: Papa teaching little Ankit to walk",
       [("तभी मोरपंख गिरा,", "TABHI MORPANKH GIRA,"), ("तो बचपन की", "TO BACHPAN KI"), ("फोटो दिखी।", "PHOTO DIKHI.")], "awe"),
    _s("maafi", "Ankit's hands touch Papa's feet; Papa pulls him into a hug, golden Shri Krishna smiling behind",
       [("अंकित ने पैर छूकर", "ANKIT NE PAIR CHHOOKAR"), ("माफी मांगी,", "MAAFI MAANGI,"), ("तो पापा ने", "TO PAPA NE"), ("गले लगा लिया।", "GALE LAGA LIYA.")]),
    _s("call", "Ankit explains the phone with open hands; Papa laughs on his first video call, Maa on the screen",
       [("फिर अंकित ने", "PHIR ANKIT NE"), ("प्यार से सिखाया,", "PYAAR SE SIKHAYA,"), ("तो पापा ने पहली", "TO PAPA NE PEHLI"), ("वीडियो कॉल कर ली।", "VIDEO CALL KAR LI.")], "punch"),
    _s("kal", "Shri Krishna holds a glowing white lotus, the Sudarshan spins; Ankit bows; cross-fade to scene 1",
       [("कल का गीता नियम,", "KAL KA GEETA NIYAM,"), ("माफ करने की ताकत।", "MAAF KARNE KI TAAKAT.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "ANKIT": hexc("#9AD0FF"), "PAPA": GOLD_A, "KYUN": SAFF, "JHUKA": SAFF, "NAHI": hexc("#FF8A80"),
    "AAPSE": hexc("#FF8A80"), "MORPANKH": hexc("#69F0AE"), "BACHPAN": GOLD_A, "MAAFI": hexc("#69F0AE"), "GALE": hexc("#69F0AE"),
    "PYAAR": hexc("#FF9AC8"), "VIDEO": hexc("#69F0AE"), "MAAF": GOLD_A, "TAAKAT": GOLD_A,
})

RED = hexc("#FF3A2A")

# =============================================================================
# Papa - a new person in the parivar kit (own face, hair, moustache, glasses, clothes)
# =============================================================================
PAPA_SKIN = (hexc("#E6B088"), hexc("#BC7C56"), hexc("#6A3C22"))
KURTA = (hexc("#FFF8EA"), hexc("#E4D6BC"), hexc("#8A7A60"))
VEST = (hexc("#A0643E"), hexc("#6E3A22"), hexc("#2E140A"))
PYJAMA = (hexc("#FFFFFF"), hexc("#E2DED6"), hexc("#8A867C"))
TEE = (hexc("#FFE07A"), hexc("#F2B83A"), hexc("#8A5A10"))


def _papa_head(ctx, t, young=False):
    hi, lo = (hexc("#4A3A34"), p.HAIR) if young else (hexc("#ECE8E2"), hexc("#8A8680"))
    form(ctx, [(-47, -4), (-53, -34), (-48, -62), (-28, -82), (0, -88), (28, -82), (48, -62), (53, -34), (47, -4), (44, -28), (38, -46), (22, -55),
               (0, -57), (-22, -55), (-38, -46), (-44, -28)], hi, lo, (-36, -84), (40, -30), k=0.15, w=1)
    for k in range(11):                                                       # combed back strands
        x0 = -38 + 7.6 * k
        ctx.move_to(x0 * 0.9, -58)
        ctx.curve_to(x0 * 0.95, -70, x0 * 0.85, -80, x0 * 0.6, -86)
        stroke(ctx, lo if k % 2 else hi, 1.4, 0.5)
    if young:                                                                 # a black moustache, no glasses yet
        form(ctx, [(-22, 31), (-12, 24), (0, 27), (12, 24), (22, 31), (12, 31), (0, 31), (-12, 31)], hexc("#3A2A24"), p.HAIR, (0, 24), (0, 32), k=0.2, w=0.8)
        return
    dark = PAPA_SKIN[2]
    for j in range(3):                                                        # forehead lines
        ctx.move_to(-22, -40 + 6 * j)
        ctx.curve_to(-8, -44 + 6 * j, 8, -44 + 6 * j, 22, -40 + 6 * j)
        stroke(ctx, dark, 1.0, 0.3)
    for d in (-1, 1):                                                         # smile lines
        ctx.move_to(d * 12, 20)
        ctx.curve_to(d * 20, 26, d * 22, 34, d * 21, 44)
        stroke(ctx, dark, 1.2, 0.3)
    form(ctx, [(-25, 32), (-14, 23), (-3, 24), (0, 26), (3, 24), (14, 23), (25, 32), (16, 33), (6, 31), (0, 32), (-6, 31), (-16, 33)],
         hexc("#E8E4DE"), hexc("#8A8680"), (0, 22), (0, 34), k=0.2, w=0.9)                     # grey moustache
    for d in (-1, 1):                                                         # gold-rim glasses
        rrect(ctx, d * 19 - 16, -14, 32, 24, 8)
        rgba(ctx, (0.86, 0.94, 1.0), 0.14)
        ctx.fill_preserve()
        stroke(ctx, hexc("#B8862A"), 2.4)
        line(ctx, [(d * 35, -6), (d * 47, -10)], hexc("#B8862A"), 2.2)
        soft(ctx, d * 19 - 6, -8, 6, 3, (1, 1, 1), 0.5)
    line(ctx, [(-3, -6), (3, -6)], hexc("#B8862A"), 2.2)


def _chhotu_head(ctx, t):
    form(ctx, [(-46, -16), (-51, -46), (-32, -78), (0, -88), (32, -78), (51, -46), (46, -16), (38, -42), (14, -56), (-16, -52), (-38, -40)],
         hexc("#4A3A34"), p.HAIR, (-36, -84), (40, -30), k=0.15, w=1)
    ctx.move_to(-4, -86)
    ctx.curve_to(-10, -104, 8, -110, 10, -96)                                 # the little tuft
    stroke(ctx, p.HAIR, 4)


p.CAST.update({"papa": (PAPA_SKIN, p.SARI, p.BLOUSE), "papa_y": (PAPA_SKIN, p.SARI, p.BLOUSE), "chhotu": (p.ANKIT_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"papa": lambda c, t: _papa_head(c, t, False), "papa_y": lambda c, t: _papa_head(c, t, True), "chhotu": _chhotu_head})


def papa(ctx, x, y, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), look=(0, 0), tear=0.0, talk=False, a=1.0, front=None, young=False, rot=0.0):
    """Papa: feet at y = 0, head centre -800 like Ankit. joints = (elbow, wrist, elbow, wrist), screen left arm first."""
    J = joints or ((-124, -566), (-110, -452), (124, -566), (110, -452))
    vest_on = not young

    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rot)
        ctx.scale(s, s)
        for d in (1, -1):                                                     # pyjama and chappals
            tube(ctx, [(d * 34, -300), (d * 38, -160), (d * 40, -34)], [40, 36, 32], PYJAMA, 14, 1.6)
            form(ctx, [(d * 40 - 22, -30), (d * 40 + 22, -30), (d * 48 + 26, -6), (d * 46 + 18, 6), (d * 40 - 24, 6), (d * 40 - 26, -10)],
                 PAPA_SKIN[0], PAPA_SKIN[2], (-40, -30), (60, 6), k=0.12)
            rrect(ctx, d * 40 - 30, 2, 64 + d * 4, 10, 4)
            rgba(ctx, hexc("#5A3418"))
            ctx.fill()
            line(ctx, [(d * 40 - 16, -18), (d * 40 + 18, -18)], hexc("#7A4A22"), 6)

        def body():
            form(ctx, [(-32, -728), (-84, -714), (-98, -684), (-86, -600), (-80, -470), (-96, -320), (-108, -250), (108, -250), (96, -320), (80, -470), (86, -600),
                       (98, -684), (84, -714), (32, -728)], m.mix(KURTA[1], KURTA[0], 0.5), KURTA[2], (-80, -700), (80, -260), k=0.1, w=1.6,
                 blobs=[(-44, -560, 40, 140, KURTA[0], 0.6), (76, -420, 30, 180, KURTA[2], 0.45), (0, -280, 90, 20, KURTA[2], 0.3)])
            line(ctx, [(0, -716), (0, -600)], KURTA[2], 2, 0.6)
            for k in range(3):
                circle(ctx, 0, -700 + 32 * k, 3.4, hexc("#C8A050"))
            if vest_on:
                for d in (-1, 1):
                    form(ctx, [(d * 12, -706), (d * 34, -732), (d * 86, -708), (d * 92, -650), (d * 80, -560), (d * 86, -420), (d * 10, -420), (d * 6, -600)],
                         VEST[0] if d < 0 else m.mix(VEST[0], VEST[1], 0.6), VEST[2], (-80, -720), (80, -430), k=0.1, w=1.6,
                         blobs=[(d * 50, -600, 20, 100, VEST[2] if d > 0 else VEST[0], 0.5)])
                    rrect(ctx, d * 62 - 18, -520, 36, 6, 2)
                    rgba(ctx, VEST[2], 0.8)
                    ctx.fill()
                for k in range(4):
                    circle(ctx, -14, -690 + 64 * k, 4, hexc("#E8C870"))

        body()
        p.sleeves(ctx, [((-86, -684), J[0], J[1]), ((86, -684), J[2], J[3])], KURTA, body, full=0.72)
        ctx.save()
        ctx.translate(0, -800 + (3 if mood in ("sad", "cry") else 0))
        ctx.rotate(0.015 * math.sin(t * 1.2 + 1) + (0.04 if mood in ("sad", "cry") else 0))
        p.face(ctx, t, "papa_y" if young else "papa", mood, look=look, tear=tear, talk=talk)
        ctx.restore()
        p.fore(ctx, J[0], J[1], KURTA, PAPA_SKIN, kinds[0], -1, 0.72)
        p.fore(ctx, J[2], J[3], KURTA, PAPA_SKIN, kinds[1], 1, 0.72)
        if front:
            front(ctx)
        ctx.restore()
    dv.group(ctx, a, draw)


def chhotu(ctx, x, y, s, t, wl=(-62, -330), wr=(62, -330), step=0.0):
    """Little Ankit, about two years old, arms up holding Papa's fingers (feet at y = 0)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):
        lift = max(0, d * step) * 16
        tube(ctx, [(d * 18, -120), (d * 20, -60 - lift * 0.5), (d * 22, -12 - lift)], [17, 15, 13], p.ANKIT_SKIN, 12, 1.2)
        form(ctx, [(d * 22 - 14, -16 - lift), (d * 22 + 16, -16 - lift), (d * 22 + 20, 0 - lift), (d * 22 - 14, 2 - lift)], hexc("#F4F4F8"), hexc("#8A8C9C"), (0, -16), (0, 2), k=0.2)
    form(ctx, [(-42, -160), (42, -160), (46, -104), (6, -100), (0, -116), (-6, -100), (-46, -104)], hexc("#5A86C8"), hexc("#1E3A6A"), (0, -160), (0, -100), k=0.1)
    form(ctx, [(-30, -262), (30, -262), (46, -234), (44, -150), (-44, -150), (-46, -234)], TEE[0], TEE[2], (-40, -260), (40, -150), k=0.14,
         blobs=[(-20, -220, 16, 40, TEE[0], 0.6)])
    for d, wv in ((-1, wl), (1, wr)):
        tube(ctx, [(d * 38, -244), ((d * 38 + wv[0]) / 2 + d * 8, (wv[1] - 244) / 2), wv], [13, 11, 9], p.ANKIT_SKIN, 12, 1.2)
        circle(ctx, wv[0], wv[1], 11, p.ANKIT_SKIN[1])
    ctx.save()
    ctx.translate(0, -322)
    ctx.scale(0.92, 0.92)
    p.face(ctx, t, "chhotu", "joy", look=(0.2, -0.6))
    ctx.restore()
    ctx.restore()


# =============================================================================
# Props
# =============================================================================
def maa_screen(ctx, t):
    g = cairo.LinearGradient(0, -98, 0, 98)
    g.add_color_stop_rgb(0, *hexc("#FFE6C0")[:3])
    g.add_color_stop_rgb(1, *hexc("#E8A070")[:3])
    ctx.set_source(g)
    ctx.paint()
    ctx.save()
    ctx.translate(0, -6)
    ctx.scale(0.86, 0.86)
    p.face(ctx, t, "maa", "joy", look=(0, 0.2), talk=True)
    ctx.restore()
    circle(ctx, 0, 80, 11, hexc("#E8323E"))
    rrect(ctx, 28, -92, 22, 30, 4)                                            # Papa's own little window
    rgba(ctx, hexc("#C8D8E8"))
    ctx.fill()


def smartphone(ctx, x, y, s, t, ang=0.0, screen=None, lit=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if lit > 0:
        glow(ctx, 0, 0, 160, hexc("#BFE0FF"), 0.35 * lit)
    rrect(ctx, -60, -110, 120, 220, 16)
    rgba(ctx, hexc("#16181E"))
    ctx.fill_preserve()
    stroke(ctx, hexc("#5A5E6A"), 2)
    rrect(ctx, -52, -98, 104, 196, 10)
    ctx.save()
    ctx.clip()
    if screen:
        screen(ctx, t)
    else:
        g = cairo.LinearGradient(0, -98, 0, 98)
        g.add_color_stop_rgb(0, *m.mix(hexc("#14203A"), hexc("#4A8AD8"), lit)[:3])
        g.add_color_stop_rgb(1, *m.mix(hexc("#0A0E1A"), hexc("#1E3A7A"), lit)[:3])
        ctx.set_source(g)
        ctx.paint()
        for k in range(3):
            for j in range(3):
                rrect(ctx, -38 + 28 * j, -70 + 30 * k, 18, 18, 5)
                rgba(ctx, hexc(("#FF8A5A", "#69F0AE", "#FFD54F")[(k + j) % 3]), 0.9 * lit)
                ctx.fill()
    ctx.restore()
    ctx.restore()


def bachpan_photo(ctx, x, y, s, t, warm=0.0):
    """Old framed photo: young Papa holds little Ankit's fingers, his first steps."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    soft(ctx, 10, 16, 260, 320, (0, 0, 0), 0.5)
    for o, c in ((0, "#3A1C0C"), (14, "#B07A3A"), (22, "#5A2E12")):
        rrect(ctx, -240 + o, -300 + o, 480 - 2 * o, 600 - 2 * o, 8)
        rgba(ctx, hexc(c))
        ctx.fill()
    rrect(ctx, -212, -272, 424, 544, 2)
    rgba(ctx, hexc("#F4EAD6"))
    ctx.fill()
    ctx.rectangle(-196, -256, 392, 512)
    ctx.save()
    ctx.clip()
    g = cairo.LinearGradient(0, -256, 0, 256)
    for at, col in ((0, "#9AC8EA"), (0.55, "#E8F0D8"), (0.6, "#7AAA5A"), (1, "#4A7A34")):
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    ctx.set_source(g)
    ctx.paint()
    for k in range(3):
        soft(ctx, -150 + 150 * k, -40, 90, 50, hexc("#5A8A4A"), 0.7)
    step = math.sin(t * 3)
    papa(ctx, 0, 236, 0.46, t, mood="joy", young=True, look=(0, 0.6),
         joints=((-150, -560), (-96, -400), (150, -560), (96, -400)), kinds=("fist", "fist"))
    chhotu(ctx, 0, 250, 0.58, t, wl=(-75, -305), wr=(75, -305), step=step)
    ctx.set_operator(cairo.OPERATOR_HSL_COLOR)                               # old sepia print, warming up as the feather lands
    rgba(ctx, m.mix(hexc("#B08850"), hexc("#E8B070"), warm), 0.85 * (1 - 0.6 * warm))
    ctx.paint()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.restore()
    ctx.restore()


def white_lotus(ctx, x, y, s, t):
    glow(ctx, x, y - 30 * s, 220 * s, hexc("#FFF4D8"), 0.7)
    dv.lotus(ctx, x, y, s, hexc("#FFF0F4"))
    dv.lotus(ctx, x, y + 4 * s, s * 0.7, hexc("#FFC8DA"))


def golden_krishna(ctx, x, y, s, t, a=0.55, look=-0.4):
    glow(ctx, x, y - 760 * s, 520 * s, hexc("#FFD27A"), 0.55)
    m.krishna(ctx, x, y, s, t, pose="bless", a=a, look=look)


# =============================================================================
# Shots
# =============================================================================
def hook_wide(ctx, t):
    """Frame 0 = the payoff: Ankit kneels, Papa's hand on his head, golden Krishna behind."""
    p.room(ctx, t, 0.2, 0.0, altar=0.9)
    rays(ctx, 820, 620, t, 0.4)
    golden_krishna(ctx, 860, 1520, 1.0, t, a=0.5, look=-0.5)
    soft(ctx, 640, 1712, 190, 28, (0, 0, 0), 0.55)
    p.ankit(ctx, 640, 1712, 1.05, t, pose="namaste", mood="cry", down=1, tear=0.9, look=(-0.6, -0.5))
    soft(ctx, 330, 1662, 200, 28, (0, 0, 0), 0.55)
    papa(ctx, 330, 1662, 1.05, t, mood="smile", tear=0.8, look=(0.6, 0.4),
         joints=((-124, -566), (-110, -452), (176, -570), (272, -626)), kinds=("relaxed", "open"))
    sparks(ctx, t, 18, GOLD_L, a=0.7)


class Jhuka(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("KYUN", d * 0.55) - 0.1)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, ease_in_out(clamp(t / c))), 500, 1100)
            hook_wide(ctx, t)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            backdrop(ctx, t, z=1.9, fx=700, dark=0.25, wind=0.0, veil=0.35)
            glow(ctx, 980, 560, 600, hexc("#FFD27A"), 0.6)
            rays(ctx, 980, 520, t, 0.5)
            s = lerp(2.35, 2.5, u)
            papa(ctx, 380, 720 + 800 * s, s, t, mood="smile", tear=0.6 + 0.4 * u, look=(0.6, 0.5))
            s2 = 1.9
            p.ankit(ctx, 840, 1080 + 574 * s2, s2, t, pose="namaste", mood="cry", down=1, tear=1.0, look=(-0.7, -0.6))
            sparks(ctx, t, 16, GOLD_L, a=0.7)
        hook_text(ctx, t, "KRISHNA NE PAPA KE AAGE", "KYUN JHUKAYA?", hold=2.6, fade=0.3, y=196)
        _film_grain(ctx, t)


class Chidh(Cued):
    def beats(self, d):
        b = max(1.5, self.cue("BOLA", d * 0.5) - 0.05)
        return {"b": b, "n": max(b + 0.3, self.cue("AAPSE", d * 0.75))}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "pop"), (b["b"], "whoosh"), (b["n"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["b"]:
            u = ease_in_out(clamp(t / b["b"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 1100)
            p.room(ctx, t, 0.35, 0.0, altar=0.8)
            soft(ctx, 300, 1640, 200, 28, (0, 0, 0), 0.5)
            reach = ease_out_back(clamp(t / 0.8))
            papa(ctx, 300, 1640, 1.02, t, mood="hope", talk=True, look=(0.7, 0),
                 joints=((-124, -566), (-110, -452), (150, -600), (lerp(150, 262, reach), lerp(-560, -640, reach))), kinds=("relaxed", "fist"),
                 front=lambda c: smartphone(c, lerp(150, 268, reach), lerp(-610, -700, reach), 0.62, t, 0.15))
            soft(ctx, 770, 1660, 200, 28, (0, 0, 0), 0.5)
            p.ankit(ctx, 770, 1660, 1.04, t, mood="calm", look=(0, 0.6), joints=((-130, -572), (-48, -604)), kind="fist",
                    front=lambda c: smartphone(c, 0, -650, 0.5, t))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["b"]) / (d - b["b"])))
            backdrop(ctx, t, z=1.8, fx=420, dark=0.55, wind=0.0, veil=0.4)
            sad = clamp((t - b["n"]) / 0.6)
            papa(ctx, 230, 900 + 800 * 1.45, 1.45, t, mood="hope" if sad <= 0 else "sad", tear=sad * 0.9, look=(0.6, 0.2 + 0.4 * sad),
                 joints=((-124, -566), (-110, -452), (150, -600), (lerp(240, 150, sad), lerp(-650, -470, sad))), kinds=("relaxed", "fist"),
                 front=lambda c: smartphone(c, lerp(244, 156, sad), lerp(-710, -530, sad), 0.62, t, 0.3 * sad, lit=1 - 0.7 * sad))
            shade(ctx, "#0A0610", 0.35)
            s = lerp(2.3, 2.45, u)
            p.ankit(ctx, 700, 760 + 800 * s, s, t, mood="anger", talk=t < b["n"] + 0.9, look=(lerp(0, -0.5, u), 0.3))
            flash(ctx, t, b["n"], "#FF3A2A", 0.22, 0.25)
        _film_grain(ctx, t)


class Pankh(Cued):
    def beats(self, d):
        return {"b": max(1.4, self.cue("BACHPAN", d * 0.5) - 0.1)}

    def events(self, d):
        return [(0.05, "ghanti"), (self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        if t < b:
            u = clamp(t / b)
            ctx.save()
            camera(ctx, lerp(1.8, 1.95, ease_in_out(u)), 800, 600, 560, 640)
            p.room(ctx, t, 0.4, 0.0, altar=1.0)
            ctx.restore()
            glow(ctx, 560, 600, 560, hexc("#FFD27A"), 0.55)
            rays(ctx, 560, 560, t, 0.5)
            fx = 560 + 120 * math.sin(u * 5.5)
            fy = lerp(760, 1120, u)
            soft(ctx, fx, fy, 70, 70, hexc("#9AF0C8"), 0.5)
            mor_pankh(ctx, fx, fy, 1.9, 0.5 * math.sin(u * 5.5 + 0.8))
            sa = 1.75
            p.ankit(ctx, 250, 1110 + 800 * sa, sa, t, mood="shock", look=(0.7, -0.7), lit=0.2)
        else:
            u = ease_in_out(clamp((t - b) / (d - b)))
            backdrop(ctx, t, z=2.3, fx=300, fy=820, dark=0.45, wind=0.0, veil=0.5)
            glow(ctx, 500, 760, 560, hexc("#FFD9A0"), 0.5)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 480, 760)
            bachpan_photo(ctx, 470, 760, 1.18, t, warm=u)
            mor_pankh(ctx, 640, 470, 1.5, 0.7)
            ctx.restore()
            sa = 1.6
            p.ankit(ctx, 880, 1060 + 800 * sa, sa, t, mood="cry", tear=clamp(u * 1.3), look=(-0.7, -0.4))
            sparks(ctx, t, 14, GOLD_L, a=0.6)
        _film_grain(ctx, t)


def touch_hands(ctx, t, u):
    """Ankit's two arms come in from the right and his fingers rest on Papa's feet."""
    for k, (fx, fy) in enumerate(((452, 1586), (590, 1590))):
        sx, sy = 1180 + 40 * k, 1060 + 120 * k
        ex, ey = lerp(sx, fx, u), lerp(sy, fy, u)
        mx, my = (sx + ex) / 2 + 20, (sy + ey) / 2 - 60
        tube(ctx, [(sx, sy), (mx, my)], [62, 52], p.SHIRT, 14, 1.8)
        tube(ctx, [(mx, my), ((mx + ex) / 2, (my + ey) / 2), (ex, ey)], [36, 32, 26], p.ANKIT_SKIN, 16, 1.5)
        m.hand(ctx, ex, ey, math.atan2(ey - my, ex - mx) + math.pi / 2, p.ANKIT_SKIN, "relaxed", 2.0, 1)


class Maafi(Cued):
    def beats(self, d):
        return {"g": max(1.6, self.cue("PAPA", d * 0.55) - 0.05)}

    def events(self, d):
        return [(0.2, "soft_thud"), (self.beats(d)["g"], "shimmer"), (self.beats(d)["g"] + 0.1, "ghanti")]

    def draw(self, ctx, t, d):
        g = self.beats(d)["g"]
        if t < g:
            u = clamp(t / g)
            backdrop(ctx, t, z=2.0, fx=540, fy=1300, dark=0.2, wind=0.0, veil=0.2)
            glow(ctx, 540, 1500, 520, hexc("#FFD27A"), 0.45)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 500, 1500)
            papa(ctx, 420, 1640, 2.55, t, mood="sad", look=(0.5, 0.8),
                 joints=((-124, -566), (-110, -452), (124, -566), (lerp(110, 150, u), lerp(-452, -430, u))), kinds=("relaxed", "open"))
            touch_hands(ctx, t, ease_in_out(clamp(u * 1.6)))
            mor_pankh(ctx, 760, 1700, 1.3, -1.2)
            ctx.restore()
            # his bowed head comes into frame from the right
            ctx.save()
            ctx.translate(lerp(1180, 900, ease_in_out(clamp(u * 1.4))), 980)
            ctx.rotate(-0.55)
            ctx.scale(1.9, 1.9)
            form(ctx, [(-110, 60), (110, 60), (130, 260), (-130, 260)], p.SHIRT[1], p.SHIRT[2], (0, 60), (0, 260), k=0.2)
            p.face(ctx, t, "ankit", "cry", look=(-0.4, 0.8), tear=clamp(u * 1.5))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - g) / (d - g)))
            pull = ease_out_back(clamp((t - g) / 0.6))
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, u), 540, 1050)
            p.room(ctx, t, 0.0, 0.0, altar=1.0)
            rays(ctx, 540, 700, t, 0.5)
            golden_krishna(ctx, 560, 1460, 1.0, t, a=0.5, look=0.0)
            ax = lerp(720, 650, pull)
            soft(ctx, ax, 1680, 200, 28, (0, 0, 0), 0.5)
            ctx.save()
            ctx.translate(ax, 1680)
            ctx.rotate(-0.06 * pull)
            p.ankit(ctx, 0, 0, 1.05, t, mood="smile", tear=1.0, look=(-0.6, 0))
            ctx.restore()
            soft(ctx, 400, 1676, 200, 28, (0, 0, 0), 0.5)
            hx = (ax + 92 * 1.05 - 400) / 1.05
            papa(ctx, 400, 1676, 1.05, t, mood="joy", tear=0.9, look=(0.6, 0), rot=0.05 * pull,
                 joints=((-124, -566), (-110, -452), (lerp(124, 200, pull), lerp(-566, -720, pull)), (lerp(110, hx, pull), lerp(-452, -690, pull))),
                 kinds=("relaxed", "open"))
            ctx.restore()
            dv.petals(ctx, t, n=18, seed=19, a=0.8 * u)
            flash(ctx, t, g, "#FFF0C0", 0.45, 0.3)
        _film_grain(ctx, t)


class Call(Cued):
    def beats(self, d):
        return {"c": max(1.5, self.cue("PEHLI", d * 0.5) - 0.1)}

    def events(self, d):
        return [(0.1, "tick"), (self.beats(d)["c"], "dingdong"), (self.beats(d)["c"] + 0.15, "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 1050)
            p.room(ctx, t, 0.1, 0.0, altar=1.0)
            soft(ctx, 330, 1650, 200, 28, (0, 0, 0), 0.5)
            papa(ctx, 330, 1650, 1.05, t, mood="hope", look=(0.2, 0.7),
                 joints=((-120, -560), (-40, -610), (120, -560), (40, -610)), kinds=("fist", "fist"),
                 front=lambda cc: smartphone(cc, 0, -660, 0.62, t))
            soft(ctx, 730, 1660, 200, 28, (0, 0, 0), 0.5)
            gest = 30 * math.sin(t * 5)
            p.ankit(ctx, 730, 1660, 1.05, t, mood="smile", talk=True, look=(-0.7, 0.3),
                    joints=((-150, -560), (-180, -640 + gest)), kind="open")
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            pop = ease_out_back(clamp((t - c) / 0.4))
            backdrop(ctx, t, z=1.8, fx=620, dark=0.0, wind=0.0, veil=0.15)
            glow(ctx, 960, 420, 460, hexc("#FFD27A"), 0.6)
            golden_krishna(ctx, 960, 1320, 0.8, t, a=0.42, look=-0.4)
            sa = 1.55
            p.ankit(ctx, 150, 1020 + 800 * sa, sa, t, mood="joy", look=(0.7, -0.2))
            s = lerp(2.2, 2.35, u)
            papa(ctx, 430, 720 + 800 * s, s, t, mood="joy", look=(0.7, 0.1))
            ph = lerp(0.6, 1.0, pop)
            smartphone(ctx, 820, 930, 2.0 * ph, t, -0.12, screen=maa_screen)
            for k in range(2):                                                # Papa's fingers on the phone
                m.hand(ctx, 700 + 230 * k, 1130, 0.3 - 0.6 * k, PAPA_SKIN, "fist", 2.2, 1 if k else -1)
            petals_gold(ctx, t)
            flash(ctx, t, c, "#FFF6D0", 0.5, 0.3)
        _film_grain(ctx, t)


class Kal(Cued):
    def events(self, d):
        return [(0.1, "shimmer"), (0.7, "ghanti")]

    def draw(self, ctx, t, d):
        u = clamp(t / d)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, col in ((0, "#1A2A58"), (0.5, "#6A4A8A"), (0.75, "#F0A86A"), (1, "#2A1410")):
            g.add_color_stop_rgb(at, *hexc(col)[:3])
        ctx.set_source(g)
        ctx.paint()
        rays(ctx, 600, 820, t, 0.6)
        ctx.save()
        camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 1000)
        m.krishna(ctx, 640, 1600, 1.12, t, joints=((-140, -560), (-74, -520), (140, -560), (74, -520)), kinds=("open", "open"), look=-0.3,
                  front=lambda c: (white_lotus(c, 0, -520, 2.4, t), chakra(c, 150, -900, 30, t)))
        soft(ctx, 220, 1690, 170, 26, (0, 0, 0), 0.5)
        p.ankit(ctx, 220, 1690, 0.95, t, pose="namaste", mood="smile", look=(0.7, -0.6), lit=0.2)
        ctx.restore()
        sparks(ctx, t, 24, GOLD_L)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0)
            hook_text(ctx, 0.0, "KRISHNA NE PAPA KE AAGE", "KYUN JHUKAYA?", y=196)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Jhuka, Chidh, Pankh, Maafi, Call, Kal]
SCENE_CLASSES = {"jhuka": Jhuka, "chidh": Chidh, "pankh": Pankh, "maafi": Maafi, "call": Call, "kal": Kal}

UPLOAD = {
    "titles": [
        "Krishna Ne Ankit Ko Papa Ke Aage Kyun Jhukaya? | Geeta Niyam 19 #shorts",
        "Papa Ko Kaha Aapse Nahi Hoga... Phir Krishna Ne Dikhayi Bachpan Ki Photo | Geeta Niyam 19 #shorts",
        "Papa Ki Pehli Video Call... Krishna Ka Rishton Wala Niyam | Geeta Niyam 19 #shorts",
    ],
    "title": "Krishna Ne Ankit Ko Papa Ke Aage Kyun Jhukaya? | Geeta Niyam 19 #shorts",
    "thumb_text": "PAPA KE AAGE KYUN",
    "queries": ["krishna geeta niyam", "papa ka samman", "rishton mein samman geeta"],
    "description": (
        "Krishna Geeta Niyam 19: Krishna ne Ankit ko Papa ke aage kyun jhukaya? Papa ne naya phone seekhna chaha, to Ankit ne bina dekhe keh diya: "
        "aapse nahi hoga. Tabhi mandir se mor-pankh gira aur bachpan ki photo dikhi, jismein Papa ne usse chalna sikhaya tha. "
        "Ankit ne pair chhookar maafi maangi, Papa ne gale laga liya, aur phir pyaar se seekh kar Papa ne apni pehli video call kar li.\n\n"
        "Bhagavad Gita (17.15) kehti hai: aisi baat bolo jo dukh na de, sach ho, pyaari ho aur bhala kare. Rishton mein samman yahin se shuru hota hai.\n\n"
        "Aaj ka niyam: ghar ke bade kuch poochhein, to jawab dene se pehle ek pal ruko aur pyaar se samjhao.\n\n"
        "28 Din, 28 Geeta Niyam - Day 19. Kalpanik prerak katha: Ankit aur uske Papa kalpanik kirdaar hain."
    ),
    "tags": ["geeta niyam", "krishna", "28 din 28 geeta niyam", "papa ka samman", "rishton mein samman", "mata pita ki seva", "bhagavad gita 17.15",
             "geeta gyan", "divya rahasya"],
    "hashtags": ["#Shorts", "#GeetaGyan", "#Krishna"],
    "pinned_comment": (
        "Mummy Papa naya phone seekhte waqt ek hi baat baar baar poochhein to kya karein: TURANT sikhayein, ya FURSAT mein baith ke aaram se? "
        "🙏 Apna jawab likho, aur hum sab milke prarthana karenge ki har ghar mein ye samman bana rahe."
    ),
}


def thumbnail(ctx):
    hook_wide(ctx, 0.4)
    hook_text(ctx, 0.0, "KRISHNA NE PAPA KE AAGE", "KYUN JHUKAYA?", y=196)
    text(ctx, "GEETA NIYAM - DAY 19", 540, 1690, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
