"""28 Din, 28 Geeta Niyam - Day 12: Man Ko Shant Rakhne Ka Geeta Sutra (~24s, 6 scenes, rooftop + Kurukshetra wind).

  1. din12  - Night rooftop over city lights: restless Ankit, Shri Krishna standing calm beside him
  2. bhaag  - Ankit's room: phone buzzing, notifications and grey worry clouds spinning round his head
  3. arjun  - Kurukshetra in a howling wind: banners whip, Arjun tells Krishna the mind is restless like the wind
  4. vani   - Still moonlit lake: radiant Shri Krishna, wind streaks slow down and the water goes calm
  5. dhyan  - Sunrise rooftop: Ankit in padmasana, eyes closed, breath rings, worry clouds melt away
  6. loop   - Sunrise rooftop darshan: Krishna blessing, Ankit namaste, cross-fade into Scene 1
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
from kathas.geeta_niyam_01_phone import GOLD_A, MAN_S, MAN_Y, PANT_M, PHONE_BLUE, SAFF, ankit, dawn_wash, notif
from kathas.geeta_niyam_02_chinta import ankit_day2, worry_cloud
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from kathas.geeta_niyam_09_ahankar import _lotus_glow
from kathas.geeta_niyam_11_faisla import breath_rings, golden_krishna
from kathas.krishna_shastra_pratigya import _kurukshetra_bg
from longform.mahabharat_3_shrap import _grad_poly, adult_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "28 DIN 28 GEETA NIYAM DAY 12 MAN KO SHANT RAKHNE KA SUTRA"
OUTPUTS = {"edge": "geeta_niyam_12_shanti_short.mp4", "files": "geeta_niyam_12_shanti_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 74
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 6.34 (Arjuna: the mind is restless, turbulent and strong; controlling it is as hard as the wind).",
    "Bhagavad Gita 6.35 (Shri Krishna: the mind is controlled by abhyasa - practice - and vairagya - detachment).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din12",
        "text": "",
        "visual": "Night rooftop over city lights: restless Ankit, Shri Krishna standing calm beside him",
        "vo": [
            ("build", [("मन बेचैन रहता है,", "MAN BECHAIN REHTA HAI,"),
                       ("तो गीता का बारहवां नियम सुनें।", "TO GEETA KA BAARAHVAN NIYAM SUNEIN.")], 0.04),
        ],
    },
    {
        "key": "bhaag",
        "text": "",
        "visual": "Ankit's room: phone buzzing, notifications and grey worry clouds spinning round his head",
        "vo": [
            ("tell", [("फोन बजा तो अंकित का मन,", "PHONE BAJA TO ANKIT KA MAN,"),
                      ("फिर से भागने लगा।", "PHIR SE BHAAGNE LAGA.")], 0.04),
        ],
    },
    {
        "key": "arjun",
        "text": "",
        "visual": "Kurukshetra in a howling wind: banners whip, Arjun tells Krishna the mind is restless like the wind",
        "vo": [
            ("low", [("अर्जुन ने भी कहा था,", "ARJUN NE BHI KAHA THA,"),
                     ("कि मन हवा जैसा चंचल है।", "KI MAN HAWA JAISA CHANCHAL HAI.")], 0.04),
        ],
    },
    {
        "key": "vani",
        "text": "",
        "visual": "Still moonlit lake: radiant Shri Krishna, wind streaks slow down and the water goes calm",
        "vo": [
            ("awe", [("तब श्री कृष्ण बोले,", "TAB SHRI KRISHNA BOLE,"),
                     ("अभ्यास से मन वश में होता है।", "ABHYAAS SE MAN VASH MEIN HOTA HAI.")], 0.04),
        ],
    },
    {
        "key": "dhyan",
        "text": "",
        "visual": "Sunrise rooftop: Ankit in padmasana, eyes closed, breath rings, worry clouds melt away",
        "vo": [
            ("awe", [("अंकित ने रोज पांच मिनट ध्यान किया,", "ANKIT NE ROZ PAANCH MINUTE DHYAAN KIYA,"),
                     ("तो मन शांत हो गया।", "TO MAN SHAANT HO GAYA.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Sunrise rooftop darshan: Krishna blessing, Ankit namaste; seamless loop into Scene 1",
        "vo": [
            ("punch", [("जो आज ध्यान करेगा,", "JO AAJ DHYAAN KAREGA,"),
                       ("वो राधे राधे लिखे,", "WO RADHE RADHE LIKHE,"),
                       ("और याद रखे कि", "AUR YAAD RAKHE KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "BECHAIN": hexc("#FF8A80"), "GEETA": GOLD_A, "BAARAHVAN": SAFF, "NIYAM": GOLD_A, "PHONE": hexc("#9AD0FF"),
    "BHAAGNE": hexc("#FF8A80"), "ARJUN": hexc("#69F0AE"), "HAWA": hexc("#9AD0FF"), "CHANCHAL": hexc("#FF8A80"),
    "KRISHNA": hexc("#82C4FF"), "ABHYAAS": GOLD_A, "VASH": hexc("#69F0AE"), "DHYAAN": GOLD_A,
    "SHAANT": hexc("#82C4FF"), "RADHE": GOLD_A,
})


# =============================================================================
# Backgrounds
# =============================================================================
def _rooftop_bg(ctx, t, dawn=0.0):
    """City rooftop: night (dawn=0) with lit windows -> sunrise (dawn=1). Railing + water tank + tulsi pot."""
    g = cairo.LinearGradient(0, 0, 0, H)
    night = ((0.0, "#070A1C"), (0.5, "#18204A"), (0.75, "#33305E"), (1.0, "#14121C"))
    day = ((0.0, "#2A4C8C"), (0.5, "#F09A5A"), (0.75, "#FFD08A"), (1.0, "#4A3628"))
    for (at, c1), (_, c2) in zip(night, day):
        a1, a2 = hexc(c1), hexc(c2)
        g.add_color_stop_rgb(at, *(lerp(a1[i], a2[i], dawn) for i in range(3)))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    if dawn > 0:
        glow(ctx, 540, 820, 380, GOLD_A, 0.45 * dawn)
        circle(ctx, 540, 840, 70, hexc("#FFE0A0"), dawn)
    else:
        glow(ctx, 860, 300, 150, hexc("#E8EEFF"), 0.3)
        circle(ctx, 860, 300, 48, hexc("#F4F1E6"))
    # City skyline with windows
    for i in range(14):
        bx = -60 + i * 85
        bh = 180 + (i * 67) % 230
        rgba(ctx, hexc("#10142A") if dawn < 0.5 else hexc("#5A4058"), 1)
        ctx.rectangle(bx, 1000 - bh, 78, bh)
        ctx.fill()
        for wy in range(int(1000 - bh) + 20, 980, 34):
            for wx in (bx + 14, bx + 44):
                on = ((wx * 7 + wy * 3 + i) % 5) < 2
                if on:
                    rgba(ctx, hexc("#FFD27A"), 0.75 * (1 - dawn))
                    ctx.rectangle(wx, wy, 16, 18)
                    ctx.fill()
    # Rooftop floor + railing
    ctx.set_source_rgb(*(hexc("#2C2830") if dawn < 0.5 else hexc("#6A5448")))
    ctx.rectangle(-80, 1000, W + 160, H)
    ctx.fill()
    for x in range(-60, W + 80, 60):
        line(ctx, [(x, 1000), (x, 920)], hexc("#454050"), 6)
    line(ctx, [(-80, 920), (W + 80, 920)], hexc("#5A5468"), 10)
    # Tulsi pot at the left edge (Bhagwan's presence)
    rgba(ctx, hexc("#A0522D"))
    rrect(ctx, 40, 1060, 100, 90, 14)
    ctx.fill()
    for k in range(7):
        ang = -math.pi / 2 + (k - 3) * 0.28 + 0.05 * math.sin(t * 2 + k)
        line(ctx, [(90, 1060), (90 + 80 * math.cos(ang), 1060 + 80 * math.sin(ang))], hexc("#2E7D32"), 6)
        ell(ctx, 90 + 80 * math.cos(ang), 1060 + 80 * math.sin(ang), 12, 8)
        rgba(ctx, hexc("#43A047"))
        ctx.fill()


def _room_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#141826"), (0.6, "#262A3E"), (1.0, "#181620")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    # Window with city lights
    rgba(ctx, hexc("#0A0E1E"))
    rrect(ctx, 640, 460, 340, 360, 10)
    ctx.fill()
    for i in range(10):
        rgba(ctx, hexc("#FFD27A"), 0.5)
        ctx.rectangle(670 + (i * 61) % 280, 560 + (i * 47) % 220, 14, 16)
        ctx.fill()
    line(ctx, [(810, 460), (810, 820)], hexc("#3A3F55"), 10)
    line(ctx, [(640, 640), (980, 640)], hexc("#3A3F55"), 10)
    ctx.set_source_rgb(*hexc("#2A2430"))
    ctx.rectangle(-80, FEET - 30, W + 160, H)
    ctx.fill()


def _still_lake_bg(ctx, t, calm=0.0):
    """Moonlit lake: ripples and wind streaks fade as calm -> 1."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0A1230"), (0.5, "#22306A"), (0.68, "#3C4A86"), (1.0, "#0E1530")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    glow(ctx, 540, 380, 200, hexc("#E8EEFF"), 0.35)
    circle(ctx, 540, 380, 60, hexc("#F4F1E6"))
    ctx.set_source_rgb(*hexc("#1A2858"))
    ctx.rectangle(-80, 900, W + 160, 300)
    ctx.fill()
    # Moon reflection: broken when windy, a clean column when calm
    for i in range(10):
        wob = (1 - calm) * 40 * math.sin(t * 6 + i)
        rgba(ctx, hexc("#F4F1E6"), 0.25 + 0.25 * calm)
        ctx.rectangle(500 + wob, 920 + i * 26, 80 - i * 3, 6)
        ctx.fill()
    # Wind streaks
    for i in range(14):
        k = (t * 1.6 + i * 0.13) % 1.0
        y = 450 + (i * 61) % 450
        x = -100 + k * (W + 200)
        line(ctx, [(x, y), (x + 140, y - 6)], hexc("#CFE3FF"), 3, a=0.35 * (1 - calm))
    ctx.set_source_rgb(*hexc("#20283E"))
    ctx.rectangle(-80, FEET - 35, W + 160, H)
    ctx.fill()


def wind_streaks(ctx, t, a=1.0):
    for i in range(22):
        k = (t * 2.2 + i * 0.09) % 1.0
        y = 380 + (i * 53) % 760
        x = -150 + k * (W + 300)
        line(ctx, [(x, y), (x + 180, y - 10)], hexc("#F2E6D0"), 3, a=0.35 * a)


def whipping_banner(ctx, x, y, t, col):
    line(ctx, [(x, y), (x, y + 360)], hexc("#5D3A1A"), 8)
    ctx.move_to(x, y)
    for k in range(9):
        ctx.line_to(x + k * 22, y + 12 * math.sin(t * 12 + k * 0.9))
    for k in range(8, -1, -1):
        ctx.line_to(x + k * 22, y + 70 + 12 * math.sin(t * 12 + k * 0.9))
    ctx.close_path()
    rgba(ctx, col)
    ctx.fill()


def seated_ankit(ctx, x, s, t, eyes_closed=True, mood="calm"):
    """Ankit in padmasana on the floor: upper body from the shared rig + crossed legs in front."""
    hip_y = FEET - 40
    ankit(ctx, x, hip_y + 430 * s, s, t, pose="stand", mood=mood, eyes_closed=eyes_closed, legs=False)
    ctx.save()
    ctx.translate(x, hip_y)
    ctx.scale(s, s)
    for side in (-1, 1):
        _grad_poly(ctx, [(side * 150, 10), (side * 40, -30), (-side * 70, 0), (-side * 60, 40), (side * 150, 55)],
                   PANT_M, hexc("#14182A"), 0, -30, 0, 55, k=0.2)
    for side in (-1, 1):
        ell(ctx, -side * 60, 8, 34, 14)
        rgba(ctx, hexc("#CE966C"))
        ctx.fill()
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Din12(Cued):
    def beats(self, d):
        return {"g": self.cue("GEETA", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["g"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _rooftop_bg(ctx, t, dawn=0.0)
        _rim_edge(ctx, 780, 740, 280, GOLD_A, 0.30)
        _contact_shadow(ctx, 360, FEET, rx=95, a=0.5)
        _contact_shadow(ctx, 780, FEET, rx=95, a=0.38)
        pace = 30 * math.sin(t * 2.0)
        ankit(ctx, 360 + pace, MAN_Y - 80, MAN_S * 0.95, t, pose="stressed", mood="sad")
        adult_krishna(ctx, 790, MAN_Y - 80, 0.76, t, pose="flute", flip=True, face="sundar")
        sparkle_burst(ctx, 790, 600, clamp((t - b["g"]) / 0.7), n=12, r=220)
        _film_grain(ctx, t)


class Bhaag(Cued):
    def beats(self, d):
        return {"p": self.cue("PHONE", 0.2), "b": self.cue("BHAAGNE", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["p"] + 0.1, "beep"), (b["p"] + 0.5, "beep"), (b["b"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _room_bg(ctx, t)
        home_altar(ctx, 820, 900, t, lit=0.7)
        shake = 6 * math.sin(t * 40) if t > b["p"] else 0
        _contact_shadow(ctx, 380, FEET, rx=100, a=0.5)
        ankit(ctx, 380 + shake * 0.3, MAN_Y - 75, MAN_S, t, pose="phone" if t < b["b"] else "stressed", mood="sad")
        for i in range(4):
            notif(ctx, 150 + (i % 2) * 460, 560 + i * 80, clamp((t - b["p"] - i * 0.25) / 0.3))
        spin = clamp((t - b["b"]) / 0.6)
        for i in range(5):
            ang = t * 2.4 + i * math.tau / 5
            worry_cloud(ctx, 380 + 230 * math.cos(ang), 400 + 50 * math.sin(ang), t, a=spin, phase=i)
        _film_grain(ctx, t)


class Arjun(Cued):
    def beats(self, d):
        return {"h": self.cue("HAWA", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["h"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        gust = 0.5 + 0.5 * clamp((t - b["h"]) / 0.5)
        sh = 5 * gust * math.sin(t * 31)
        ctx.save()
        ctx.translate(sh, 0)
        _kurukshetra_bg(ctx, t, dusk=1.0)
        whipping_banner(ctx, 120, 520, t, hexc("#FF9933"))
        whipping_banner(ctx, 900, 560, t + 0.4, hexc("#C62828"))
        chariot_prow(ctx, 540, FEET - 30, 0.9, t)
        _contact_shadow(ctx, 330, FEET, rx=95, a=0.45)
        _contact_shadow(ctx, 760, FEET, rx=95, a=0.40)
        warrior_archer(ctx, 330, FEET + 10, 0.74, t, who="arjun", pose="stand", mood="sad")
        adult_krishna(ctx, 760, FEET + 10, 0.76, t, pose="bless", flip=True, face="sundar")
        wind_streaks(ctx, t, a=gust)
        ctx.restore()
        _film_grain(ctx, t)


class Vani(Cued):
    def beats(self, d):
        return {"a": self.cue("ABHYAAS", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["a"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        calm = ease_in_out(clamp((t - b["a"]) / 1.2))
        _still_lake_bg(ctx, t, calm=calm)
        _lotus_glow(ctx, 540, 700, 320, t, a=0.5 + 0.3 * calm)
        _rim_edge(ctx, 540, 740, 330, GOLD_A, 0.36)
        _contact_shadow(ctx, 540, FEET, rx=115, a=0.40)
        s = lerp(0.76, 0.84, ease_out_back(clamp(t / 0.8)))
        adult_krishna(ctx, 540, MAN_Y - 75, s, t, pose="bless", face="sundar")
        sparkle_burst(ctx, 540, 600, calm, n=16, r=300)
        _film_grain(ctx, t)


class Dhyan(Cued):
    def beats(self, d):
        return {"s": self.cue("SHAANT", d * 0.6)}

    def events(self, d):
        return [(self.beats(d)["s"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        dawn = ease_in_out(clamp(t / max(d * 0.8, 0.5)))
        _rooftop_bg(ctx, t, dawn=dawn)
        golden_krishna(ctx, 800, 0.74, t, a=0.25 + 0.35 * dawn, flip=True)
        calm = clamp((t - b["s"]) / 0.8)
        for i in range(4):
            ang = t * 0.8 + i * math.tau / 4
            worry_cloud(ctx, 430 + 220 * math.cos(ang), 600 + 60 * math.sin(ang), t, a=1.0 - calm, phase=i)
        _contact_shadow(ctx, 430, FEET, rx=150, a=0.45)
        seated_ankit(ctx, 430, MAN_S, t, eyes_closed=True)
        breath_rings(ctx, 430, 720, (t % 2.4) / 2.0)
        sparkle_burst(ctx, 430, 640, calm, n=14, r=240)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"r": self.cue("RADHE", d * 0.45)}

    def events(self, d):
        return [(self.beats(d)["r"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _rooftop_bg(ctx, t, dawn=1.0)
        _rim_edge(ctx, 540, 740, 320, GOLD_A, 0.40)
        _contact_shadow(ctx, 540, FEET, rx=110, a=0.40)
        _contact_shadow(ctx, 860, FEET, rx=90, a=0.42)
        adult_krishna(ctx, 540, MAN_Y - 80, 0.82, t, pose="bless", face="sundar")
        ankit_day2(ctx, 870, MAN_Y - 80, MAN_S * 0.9, t, pose="namaste", mood="happy")
        sparkle_burst(ctx, 540, 560, clamp((t - b["r"]) / 0.7), n=12, r=240)
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Din12().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Din12, Bhaag, Arjun, Vani, Dhyan, Loop]
SCENE_CLASSES = {"din12": Din12, "bhaag": Bhaag, "arjun": Arjun, "vani": Vani, "dhyan": Dhyan, "loop": Loop}

UPLOAD = {
    "titles": [
        "Man Bechain Rehta Hai? Ye Geeta Sutra Roz 5 Minute Karo | 28 Din 28 Geeta Niyam Day 12 #shorts",
        "Arjun Ne Bhi Kaha Tha Man Hawa Jaisa Chanchal Hai... Krishna Ka Jawab | Day 12 #shorts",
        "Day 12: Man Ko Shant Kaise Karein? Shri Krishna Ka Sutra #shorts",
    ],
    "thumb_text": "DAY 12: MAN SHANT",
    "queries": ["man ko shant kaise kare geeta", "geeta gyan man chanchal", "28 din 28 geeta niyam"],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 12. Arjun ne Shri Krishna se kaha tha ki man hawa jaisa chanchal hai, "
        "ise rokna bahut mushkil hai (Gita 6.34). Shri Krishna ne jawab diya: abhyas aur vairagya se man vash "
        "mein hota hai (Gita 6.35).\n\n"
        "Aaj ka niyam: roz 5 minute aankhein band karke baitho aur apni saans par dhyan do. Ankit ek kalpanik "
        "kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!\n\n"
        "#Shorts #GeetaGyan #Krishna #Dhyan #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "man ko shant kaise kare", "man chanchal hai",
        "krishna motivation", "dhyan", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 12 haajiri: aaj 5 minute phone door rakhkar dhyan karoge? 🙏 "
        "Haan bolne wale 'Radhe Radhe' likho, aur batao tumhara man sabse zyada kahan bhaagta hai!"
    ),
}


def thumbnail(ctx):
    _rooftop_bg(ctx, 0.5, dawn=0.55)
    golden_krishna(ctx, 790, 0.84, 0.5, a=0.9, flip=True)
    _contact_shadow(ctx, 330, FEET, rx=150, a=0.45)
    seated_ankit(ctx, 330, 0.9, 0.5, eyes_closed=True)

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
    big("MAN BECHAIN?", 230, 132, GOLD_A, 18)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 12", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
