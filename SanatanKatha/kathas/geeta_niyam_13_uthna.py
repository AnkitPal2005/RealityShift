"""28 Din, 28 Geeta Niyam - Day 13: Haar Ke Baad Dobara Kaise Uthein (~24s, 7 scenes, loop).

  1. dhanush - Kurukshetra dusk: Arjun's Gandiva slips from his hand, he sinks to his knees; Krishna beside him
  2. haar    - Office steps at dusk: Ankit walks out of the glass doors with his file and sits down, head in hands
  3. utho    - Close Kurukshetra shot: Krishna points and commands "utho", a golden ring bursts, Arjun looks up
  4. niyam   - Same office steps: Kanha's golden form beside Ankit; on "uthna" Ankit stands up again
  5. subah   - Sunrise room with home altar: Ankit, ready again, walks to the table for his file
  6. morpankh- Close-up: a mor-pankh lies glowing on his file, altar diya bokeh behind
  7. loop    - Sunrise office steps darshan: Krishna blessing, Ankit namaste with file; cross-fade into Scene 1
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
from core.devta import ell, group, smooth  # noqa: F401

from kathas.arjun_vs_karna_astra import chariot_prow, warrior_archer
from kathas.daadi_morpankh import FEET, home_altar
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, MAN_S, MAN_Y, PANT_M, SAFF, SKIN_M, ankit, dawn_wash, side_table
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from kathas.geeta_niyam_11_faisla import golden_krishna
from kathas.geeta_niyam_12_shanti import whipping_banner, wind_streaks
from kathas.krishna_shastra_pratigya import _kurukshetra_bg
from longform.mahabharat_3_shrap import _anat_arm, _anat_leg, _grad_poly, _mor_pankh, adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 13 HAAR KE BAAD DOBARA UTHNA"
OUTPUTS = {"edge": "geeta_niyam_13_uthna_short.mp4", "files": "geeta_niyam_13_uthna_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 80
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 1.47 (Arjuna casts aside his bow and arrows and sits down on the chariot, overwhelmed by grief).",
    "Bhagavad Gita 2.3 (Shri Krishna: do not yield to this unmanliness, it does not befit you; give up this petty "
    "weakness of heart and stand up - uttishtha parantapa).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "dhanush",
        "text": "",
        "visual": "Kurukshetra dusk: Gandiva slips from Arjun's hand, he sinks to his knees; Krishna beside him",
        "vo": [
            ("build", [("अर्जुन जैसा योद्धा भी,", "ARJUN JAISA YODDHA BHI,"),
                       ("एक दिन धनुष छोड़कर बैठ गया था।", "EK DIN DHANUSH CHHODKAR BAITH GAYA THA.")], 0.04),
        ],
    },
    {
        "key": "haar",
        "text": "",
        "visual": "Office steps at dusk: Ankit walks out of the glass doors with his file and sits, head in hands",
        "vo": [
            ("tell", [("इंटरव्यू में ना सुनकर,", "INTERVIEW MEIN NA SUNKAR,"),
                      ("अंकित भी सीढ़ियों पर बैठ गया।", "ANKIT BHI SEEDHIYON PAR BAITH GAYA.")], 0.04),
        ],
    },
    {
        "key": "utho",
        "text": "",
        "visual": "Close Kurukshetra shot: Krishna points and commands, golden ring bursts, kneeling Arjun looks up",
        "vo": [
            ("awe", [("तब श्री कृष्ण बोले,", "TAB SHRI KRISHNA BOLE,"),
                     ("उठो ये कमजोरी तुम्हें शोभा नहीं देती।", "UTHO YE KAMZORI TUMHE SHOBHA NAHI DETI.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Office steps: Kanha's golden form beside Ankit; on 'uthna' Ankit stands up again",
        "vo": [
            ("awe", [("गीता का तेरहवां नियम है,", "GEETA KA TERAHVAN NIYAM HAI,"),
                     ("गिरकर फिर से उठना।", "GIRKAR PHIR SE UTHNA.")], 0.04),
        ],
    },
    {
        "key": "subah",
        "text": "",
        "visual": "Sunrise room with home altar: Ankit, ready again, walks to the table and reaches for his file",
        "vo": [
            ("awe", [("अगली सुबह वो फिर इंटरव्यू देने चला,", "AGLI SUBAH WO PHIR INTERVIEW DENE CHALA,")], 0.04),
        ],
    },
    {
        "key": "morpankh",
        "text": "",
        "visual": "Close-up of the table: a mor-pankh lies glowing on the blue file, altar diya bokeh behind",
        "vo": [
            ("awe", [("तो फाइल पर मोरपंख रखा मिला।", "TO FILE PAR MORPANKH RAKHA MILA.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Sunrise office steps darshan: Krishna blessing, Ankit namaste with file; loop into Scene 1",
        "vo": [
            ("punch", [("जो आज फिर से उठेगा,", "JO AAJ PHIR SE UTHEGA,"),
                       ("वो राधे राधे लिखे,", "WO RADHE RADHE LIKHE,"),
                       ("और याद रखे कि", "AUR YAAD RAKHE KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "ARJUN": hexc("#69F0AE"), "YODDHA": SAFF, "DHANUSH": GOLD_A, "BAITH": hexc("#FF8A80"),
    "INTERVIEW": hexc("#9AD0FF"), "NA": hexc("#FF8A80"), "ANKIT": hexc("#9AD0FF"),
    "KRISHNA": hexc("#82C4FF"), "UTHO": GOLD_A, "KAMZORI": hexc("#FF8A80"),
    "GEETA": GOLD_A, "TERAHVAN": SAFF, "NIYAM": GOLD_A, "UTHNA": hexc("#69F0AE"),
    "MORPANKH": hexc("#4DD0E1"), "UTHEGA": hexc("#69F0AE"), "RADHE": GOLD_A,
})

FILE_BLUE = hexc("#2F6FB5")
STEP_TOPS = (1100, 1030, 960)       # three stairs up to the office door; Ankit sits on the middle one


# =============================================================================
# Ankit with real legs: walk, sit on a step, rise back up (k = 0 sitting -> 1 standing)
# =============================================================================
def ankit_body(ctx, x, s, t, k=1.0, walk=0.0, pose="stand", mood="calm", hold_file=False, a=1.0):
    """Feet stay on the ground line (FEET). k blends a seated pose (hips 190 units up) into standing (430).
    walk > 0 swings the legs for a walking step. The upper body is the shared series rig (legs=False)."""
    hip_l = lerp(190, 430, ease_in_out(k))
    y_rig = FEET + (430 - hip_l) * s

    def draw():
        ankit(ctx, x, y_rig, s, t, pose=pose, mood=mood, legs=False)
        ctx.save()
        ctx.translate(x, FEET)
        ctx.scale(s, s)
        for side in (-1, 1):
            sx = side * 32
            swing = walk * 26 * math.sin(t * 7.5 + (0 if side < 0 else math.pi))
            knee = (lerp(side * 108, sx + side * 4, k) + swing * 0.5, lerp(-268, -230, k))
            ankle = (lerp(side * 86, sx + side * 5, k) + swing, -14 - max(0.0, walk * 14 * math.sin(t * 7.5 + (0 if side < 0 else math.pi))))
            _anat_leg(ctx, sx, -hip_l, knee[0], knee[1], ankle[0], ankle[1], SKIN_M, PANT_M)
        if hold_file:
            rrect(ctx, -150, -520, 90, 120, 6)
            rgba(ctx, FILE_BLUE)
            ctx.fill()
        ctx.restore()

    group(ctx, a, draw)


def file_prop(ctx, x, y, s=1.0, ang=0.0, glow_a=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if glow_a > 0:
        glow(ctx, 0, 0, 160, GOLD_A, glow_a)
    rrect(ctx, -80, -56, 160, 112, 8)
    rgba(ctx, FILE_BLUE)
    ctx.fill()
    rrect(ctx, -80, -56, 160, 112, 8)
    rgba(ctx, hexc("#1B3F6E"))
    ctx.set_line_width(3)
    ctx.stroke()
    rrect(ctx, -64, -44, 128, 8, 3)
    rgba(ctx, hexc("#E8EEF6"), 0.8)
    ctx.fill()
    ctx.restore()


def lying_bow(ctx, x, y, s, ang):
    """Gandiva dropped from the hand: a thick gold-brown bow in its own frame, upright (ang 0) -> lying flat."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    glow(ctx, 30, 0, 150, GOLD_A, 0.25)
    ctx.move_to(0, -190)
    ctx.curve_to(80, -120, 80, 120, 0, 190)
    rgba(ctx, hexc("#6B3E1A"))
    ctx.set_line_width(16)
    ctx.stroke()
    ctx.move_to(0, -190)
    ctx.curve_to(80, -120, 80, 120, 0, 190)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(5)
    ctx.stroke()
    line(ctx, [(0, -190), (0, 190)], hexc("#F2E6D0"), 2.5)
    rrect(ctx, 48, -22, 22, 44, 6)
    rgba(ctx, GOLD_A)
    ctx.fill()
    ctx.restore()


def arjun_seated(ctx, x, s, t, k=0.0, mood="sad"):
    """Arjun sinking down to sit cross-legged on the ground (k = 1 standing, 0 seated), bow already dropped.
    Upper body = the shared warrior_archer rig clipped at the waist and lowered; bent legs while sinking, then
    crossed legs under a white dhoti."""
    y0 = FEET + 10
    if k >= 0.999:
        warrior_archer(ctx, x, y0, s, t, who="arjun", pose="stand", mood=mood)
        return
    kk = ease_in_out(k)
    hip_l = lerp(95, 440, kk)
    drop = (440 - hip_l) * s
    skin = hexc("#D89E72")
    ctx.save()
    ctx.rectangle(-300, -300, W + 600, y0 - 445 * s + drop + 8 + 300)
    ctx.clip()
    ctx.translate(0, drop)
    warrior_archer(ctx, x, y0, s, t, who="arjun", pose="stand", mood=mood)
    ctx.restore()
    ctx.save()
    ctx.translate(x, y0)
    ctx.scale(s, s)
    if kk > 0.4:                                             # still sinking: knees bend outwards
        for side in (-1, 1):
            _anat_leg(ctx, side * 34, -hip_l, side * lerp(120, 40, kk), lerp(-hip_l + 40, -230, kk),
                      side * lerp(70, 42, kk), -14, skin)
        _grad_poly(ctx, [(-66, -hip_l - 10), (66, -hip_l - 10), (80, -hip_l + 150), (-80, -hip_l + 150)],
                   hexc("#F8FAFC"), hexc("#CBD5E1"), 0, -hip_l, 0, -hip_l + 150, k=0.1)
    else:                                                    # seated cross-legged
        for side in (-1, 1):
            _grad_poly(ctx, [(side * 160, -10), (side * 40, -hip_l + 10), (-side * 80, -40), (-side * 70, 12),
                             (side * 160, 26)], hexc("#F8FAFC"), hexc("#CBD5E1"), 0, -hip_l, 0, 26, k=0.2)
        for side in (-1, 1):
            ell(ctx, -side * 72, 4, 34, 14)
            rgba(ctx, skin)
            ctx.fill()
        _grad_poly(ctx, [(-66, -hip_l - 12), (66, -hip_l - 12), (74, -hip_l + 40), (-74, -hip_l + 40)],
                   hexc("#F8FAFC"), hexc("#CBD5E1"), 0, -hip_l, 0, -hip_l + 40, k=0.1)
    line(ctx, [(-66, -hip_l - 12), (66, -hip_l - 12)], GOLD_A, 9)
    ctx.restore()


# =============================================================================
# Backgrounds
# =============================================================================
def _steps_bg(ctx, t, day=0.0):
    """Office entrance: glass doors on a landing, three stairs, street-side shrine with a diya on the left."""
    g = cairo.LinearGradient(0, 0, 0, H)
    dusk = ((0.0, "#141A36"), (0.45, "#3A2E5A"), (0.7, "#8A4A52"), (1.0, "#1A1418"))
    sun = ((0.0, "#3E6FB0"), (0.45, "#F2A862"), (0.7, "#FFD892"), (1.0, "#4A3628"))
    for (at, c1), (_, c2) in zip(dusk, sun):
        a1, a2 = hexc(c1), hexc(c2)
        g.add_color_stop_rgb(at, *(lerp(a1[i], a2[i], day) for i in range(3)))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    if day > 0:
        glow(ctx, 860, 360, 300, GOLD_A, 0.45 * day)
        circle(ctx, 860, 360, 62, hexc("#FFE0A0"), day)
    # Building facade
    face_t = hexc("#2A2E44") if day < 0.5 else hexc("#8A7A80")
    face_b = hexc("#1A1C2C") if day < 0.5 else hexc("#5E5058")
    fg = cairo.LinearGradient(0, 260, 0, 960)
    fg.add_color_stop_rgb(0, *face_t)
    fg.add_color_stop_rgb(1, *face_b)
    ctx.set_source(fg)
    ctx.rectangle(120, 260, 840, 700)
    ctx.fill()
    for row in range(3):                                     # office windows (some lit at dusk)
        for col in range(5):
            wx, wy = 160 + col * 160, 300 + row * 120
            on = (row * 5 + col) % 3 == 0
            rgba(ctx, hexc("#FFD27A") if on and day < 0.5 else hexc("#9FC4E8"), 0.65 if on else 0.35)
            ctx.rectangle(wx, wy, 110, 80)
            ctx.fill()
    # Glass doors
    rgba(ctx, hexc("#7FB2D8"), 0.35 + 0.2 * day)
    rrect(ctx, 400, 700, 280, 260, 6)
    ctx.fill()
    line(ctx, [(540, 700), (540, 960)], hexc("#C8D6E4"), 5)
    rrect(ctx, 400, 700, 280, 260, 6)
    rgba(ctx, hexc("#C8D6E4"))
    ctx.set_line_width(6)
    ctx.stroke()
    # Stairs (landing + 3 steps) down to the street
    step_c = (hexc("#5A5660"), hexc("#6A6670"), hexc("#7A7680"))
    for i, top in enumerate(STEP_TOPS[::-1]):
        ctx.set_source_rgb(*step_c[i])
        ctx.rectangle(-80, top, W + 160, 80)
        ctx.fill()
        line(ctx, [(-80, top), (W + 80, top)], hexc("#A8A4AE"), 4, a=0.7)
    ctx.set_source_rgb(*(hexc("#2E2A30") if day < 0.5 else hexc("#6A5A50")))
    ctx.rectangle(-80, FEET, W + 160, H)
    ctx.fill()
    # Street-side shrine with a diya (Bhagwan's presence)
    rgba(ctx, hexc("#B23A2A"))
    rrect(ctx, 20, 900, 110, 130, 10)
    ctx.fill()
    smooth(ctx, [(14, 900), (75, 840), (136, 900)], k=0.05)
    rgba(ctx, hexc("#D4942A"))
    ctx.fill()
    glow(ctx, 75, 990, 90, GOLD_A, 0.5 + 0.1 * math.sin(t * 5))
    dv.diya(ctx, 75, 1010, 0.5, t, a=1.0)


def _room_sunrise_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#3A2C3E"), (0.5, "#8A5A48"), (1.0, "#2A1E1A")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    # Window with sunrise
    wg = cairo.LinearGradient(0, 380, 0, 760)
    wg.add_color_stop_rgb(0, *hexc("#F2A862"))
    wg.add_color_stop_rgb(1, *hexc("#FFE0A0"))
    ctx.set_source(wg)
    rrect(ctx, 120, 380, 320, 380, 10)
    ctx.fill()
    circle(ctx, 280, 660, 52, hexc("#FFF2C8"))
    line(ctx, [(280, 380), (280, 760)], hexc("#5A3A2A"), 10)
    line(ctx, [(120, 570), (440, 570)], hexc("#5A3A2A"), 10)
    # Sun beam across the room
    ctx.move_to(440, 400)
    ctx.line_to(1120, 900)
    ctx.line_to(1120, 1180)
    ctx.line_to(440, 760)
    ctx.close_path()
    rgba(ctx, hexc("#FFD892"), 0.12)
    ctx.fill()
    ctx.set_source_rgb(*hexc("#3A2A22"))
    ctx.rectangle(-80, FEET - 30, W + 160, H)
    ctx.fill()


# =============================================================================
# Scenes
# =============================================================================
class Dhanush(Cued):
    def beats(self, d):
        return {"c": self.cue("CHHODKAR", d * 0.55), "b": self.cue("BAITH", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["c"] + 0.45, "thud"), (b["b"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _kurukshetra_bg(ctx, t, dusk=0.9)
        whipping_banner(ctx, 120, 470, t, hexc("#FF9933"))
        chariot_prow(ctx, 560, FEET - 30, 0.85, t)
        ax, s = 330, 0.76
        sat = t >= b["b"]
        _contact_shadow(ctx, ax, FEET, rx=100, a=0.45)
        _contact_shadow(ctx, 780, FEET, rx=100, a=0.40)
        # Gandiva: in his hand until "chhodkar", then it slips and lies on the ground; on "baith" he sinks down
        if t < b["c"]:
            warrior_archer(ctx, ax, FEET + 10, s, t, who="arjun", pose="shot", mood="sad")
        else:
            u = ease_in_out(clamp((t - b["c"]) / 0.45))
            arjun_seated(ctx, ax, s, t, k=1.0 - clamp((t - b["b"]) / 0.5), mood="sad")
            bx = lerp(ax + 215 * s, ax + 250, u)
            by = lerp(FEET + 10 - 660 * s, FEET - 30, u)
            lying_bow(ctx, bx, by, s, lerp(0.0, math.pi / 2, u))
        if sat:
            dv.group(ctx, 1.0 - clamp((t - b["b"]) / 0.6), lambda: glow(ctx, ax, FEET - 20, 140, hexc("#D8C8A8"), 0.5))
        adult_krishna(ctx, 790, MAN_Y - 80, 0.78, t, pose="bless", flip=True, face="sundar")
        _film_grain(ctx, t)


class Haar(Cued):
    def beats(self, d):
        return {"n": self.cue("NA", d * 0.30), "b": self.cue("BAITH", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["n"], "thud"), (b["b"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _steps_bg(ctx, t, day=0.0)
        # Walks out of the door (from x 620 to 470), then sits down on the step
        wu = ease_in_out(clamp(t / max(b["b"] - 0.2, 0.4)))
        x = lerp(640, 470, wu)
        sit = ease_in_out(clamp((t - b["b"]) / 0.55))
        walking = 1.0 if 0.0 < wu < 1.0 else 0.0
        _contact_shadow(ctx, x, FEET, rx=95, a=0.5)
        ankit_body(ctx, x, MAN_S, t, k=1.0 - sit, walk=walking,
                   pose="stressed" if sit > 0.6 else "stand", mood="sad", hold_file=sit < 0.6)
        if sit >= 0.6:
            file_prop(ctx, x + 170, FEET - 40, 0.8, 0.12)
        _film_grain(ctx, t)


class Utho(Cued):
    def beats(self, d):
        return {"u": self.cue("UTHO", d * 0.42), "k": self.cue("KAMZORI", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["u"], "boom"), (b["k"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ring = clamp((t - b["u"]) / 0.9)
        shake = 7 * math.sin(t * 40) * math.exp(-max(0.0, t - b["u"]) * 4) if t >= b["u"] else 0.0
        ctx.save()
        ctx.translate(540 + shake, 960)
        ctx.scale(1.12, 1.12)                                 # closer camera than the hook
        ctx.translate(-540, -960)
        _kurukshetra_bg(ctx, t, dusk=1.0)
        whipping_banner(ctx, 900, 520, t + 0.4, hexc("#C62828"))
        _rim_edge(ctx, 740, 740, 330, GOLD_A, 0.32 + 0.3 * ring)
        _contact_shadow(ctx, 330, FEET, rx=100, a=0.45)
        _contact_shadow(ctx, 740, FEET, rx=105, a=0.40)
        lying_bow(ctx, 540, FEET - 30, 0.80, math.pi / 2)
        arjun_seated(ctx, 330, 0.76, t, k=0.0, mood="calm" if t >= b["u"] else "sad")
        adult_krishna(ctx, 740, MAN_Y - 80, 0.80, t, pose="command" if t >= b["u"] - 0.3 else "bless",
                      flip=True, face="sundar")
        if 0 < ring < 1:
            ctx.arc(740, 620, 80 + 620 * ring, 0, math.tau)
            rgba(ctx, GOLD_A, 0.6 * (1 - ring))
            ctx.set_line_width(14)
            ctx.stroke()
        sparkle_burst(ctx, 330, 640, clamp((t - b["k"]) / 0.7), n=12, r=200)
        wind_streaks(ctx, t, a=0.5)
        ctx.restore()
        _film_grain(ctx, t)


class Niyam(Cued):
    def beats(self, d):
        return {"g": self.cue("GEETA", 0.2), "u": self.cue("UTHNA", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["g"], "ghanti"), (b["u"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _steps_bg(ctx, t, day=0.15)
        appear = ease_in_out(clamp((t - b["g"]) / 0.9))
        golden_krishna(ctx, 790, 0.78, t, a=0.15 + 0.6 * appear, flip=True)
        rise = ease_out_back(clamp((t - b["u"] + 0.25) / 0.7))
        _contact_shadow(ctx, 430, FEET, rx=95, a=0.5)
        ankit_body(ctx, 430, MAN_S, t, k=clamp(rise, 0.0, 1.05),
                   pose="stressed" if rise < 0.4 else "stand", mood="sad" if rise < 0.6 else "calm")
        file_prop(ctx, 600, FEET - 40, 0.8, 0.12, glow_a=0.3 * rise)
        sparkle_burst(ctx, 430, 620, clamp((t - b["u"]) / 0.7), n=14, r=240)
        _film_grain(ctx, t)


class Subah(Cued):
    def beats(self, d):
        return {"s": self.cue("SUBAH", 0.2)}

    def events(self, d):
        return [(self.beats(d)["s"], "ghanti")]

    def draw(self, ctx, t, d):
        _room_sunrise_bg(ctx, t)
        home_altar(ctx, 860, 720, t, lit=1.0)
        side_table(ctx, 800, 960)
        file_prop(ctx, 800, 925, 0.75, 0.0)
        walk = ease_in_out(clamp(t / max(d * 0.55, 0.6)))
        x = lerp(300, 560, walk)
        reach = clamp((t - d * 0.55) / max(d * 0.35, 0.4))
        _contact_shadow(ctx, x, FEET, rx=100, a=0.5)
        if reach <= 0:
            ankit_body(ctx, x, MAN_S, t, k=1.0, walk=1.0 if walk < 1 else 0.0, mood="calm")
        else:
            ankit(ctx, x, MAN_Y - 80, MAN_S, t, pose="reach", reach=reach, mood="calm")
        _film_grain(ctx, t)


class Morpankh(Cued):
    def beats(self, d):
        return {"m": self.cue("MORPANKH", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["m"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        m = clamp((t - b["m"]) / 0.6)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#2A1E2E"), (0.5, "#6A4438"), (1.0, "#1E1612")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        for i, (bx, by, r) in enumerate(((220, 420, 90), (820, 360, 120), (560, 260, 70), (940, 620, 60))):
            glow(ctx, bx, by, r, GOLD_A, 0.28 + 0.06 * math.sin(t * 2 + i))   # altar diya bokeh
        dv.diya(ctx, 820, 560, 1.1, t, a=0.9)
        # Table top, very close
        tg = cairo.LinearGradient(0, 820, 0, FEET + 40)
        tg.add_color_stop_rgb(0, *hexc("#7A4E2C"))
        tg.add_color_stop_rgb(1, *hexc("#4A2E1A"))
        ctx.set_source(tg)
        ctx.rectangle(-80, 820, W + 160, H)
        ctx.fill()
        zoom = 1.0 + 0.06 * ease_in_out(clamp(t / max(d, 0.5)))
        ctx.save()
        ctx.translate(540, 900)
        ctx.scale(zoom, zoom)
        file_prop(ctx, 0, 40, 3.0, -0.06, glow_a=0.2 + 0.5 * m)
        glow(ctx, 0, 0, 260, hexc("#4DD0E1"), 0.2 + 0.4 * m)
        _mor_pankh(ctx, -10, 20, -1.25, 3.6)
        ctx.restore()
        sparkle_burst(ctx, 540, 880, m, n=18, r=300)
        # Ankit's hand entering from the left
        ex = lerp(-120, 60, ease_in_out(clamp(t / 0.8)))
        ctx.save()
        ctx.translate(ex, 1010)
        ctx.scale(2.2, 2.2)
        _anat_arm(ctx, -300, 40, -110, 18, 40, 0, SKIN_M, sleeve_col=hexc("#2F5F9E"))
        ctx.restore()
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"r": self.cue("RADHE", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["r"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _steps_bg(ctx, t, day=1.0)
        dawn_wash(ctx, 0.6, GOLD_A, 0.12)
        _rim_edge(ctx, 690, 740, 320, GOLD_A, 0.40)
        _contact_shadow(ctx, 690, FEET, rx=110, a=0.40)
        _contact_shadow(ctx, 300, FEET, rx=95, a=0.45)
        adult_krishna(ctx, 700, MAN_Y - 80, 0.82, t, pose="bless", flip=True, face="sundar")
        ankit_body(ctx, 300, MAN_S * 0.92, t, k=1.0, pose="namaste", mood="happy")
        sparkle_burst(ctx, 700, 560, clamp((t - b["r"]) / 0.7), n=12, r=240)
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Dhanush().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Dhanush, Haar, Utho, Niyam, Subah, Morpankh, Loop]
SCENE_CLASSES = {"dhanush": Dhanush, "haar": Haar, "utho": Utho, "niyam": Niyam, "subah": Subah, "morpankh": Morpankh, "loop": Loop}

UPLOAD = {
    "titles": [
        "Arjun Ne Bhi Dhanush Chhod Diya Tha... Krishna Ne Kaha UTHO | 28 Din 28 Geeta Niyam Day 13 #shorts",
        "Haar Ke Baad Dobara Kaise Uthein? Geeta Ka 13va Niyam #shorts",
        "Interview Mein Reject? Krishna Ka Ye Ek Shabd Yaad Rakho | Day 13 #shorts",
    ],
    "thumb_text": "ARJUN BHI BAITH GAYA THA",
    "queries": ["haar ke baad kaise uthe geeta", "arjun ne dhanush kyun chhoda", "28 din 28 geeta niyam"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 13. Kurukshetra mein Arjun jaisa yoddha bhi dhanush chhodkar rath par "
        "baith gaya tha (Gita 1.47). Tab Shri Krishna ne kaha: ye kamzori tumhe shobha nahi deti, utho! "
        "(Gita 2.3 - uttishtha parantapa).\n\n"
        "Aaj ka niyam: girna galat nahi, gire rehna galat hai. Aaj ek kaam phir se shuru karo jo haar ke baad "
        "chhod diya tha. Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #Krishna #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "haar ke baad kaise uthe", "arjun vishad yog",
        "krishna motivation", "uttishtha parantapa", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 13 haajiri 🙏 Sach batao: haar ke baad tumhe kya zyada uthata hai, "
        "apni mehnat ya Kanha par bharosa? 'Radhe Radhe' likhkar apna jawab do!"
    ),
}


def thumbnail(ctx):
    _kurukshetra_bg(ctx, 0.5, dusk=0.9)
    _rim_edge(ctx, 760, 740, 320, GOLD_A, 0.45)
    _contact_shadow(ctx, 320, FEET, rx=100, a=0.45)
    lying_bow(ctx, 530, FEET - 30, 0.82, math.pi / 2)
    arjun_seated(ctx, 320, 0.78, 0.5, k=0.0, mood="sad")
    adult_krishna(ctx, 760, MAN_Y - 80, 0.82, 0.5, pose="command", flip=True, face="sundar")

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.78)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("ARJUN BHI", 200, 120, (1.0, 1.0, 1.0), 15)
    big("BAITH GAYA THA", 335, 128, GOLD_A, 18)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 13", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
