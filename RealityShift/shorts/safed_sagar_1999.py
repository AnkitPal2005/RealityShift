"""Reality Shift Short - "Operation Safed Sagar 1999: Mirage-2000 & Kargil IAF" (~21.5 s, 5 scenes / 10 shots).

Slot: Tue 22 Dec 2026, 4:30 PM (Battles, Covert Ops & Geopolitics).
Fresh angle focused on the Indian Air Force's Operation Safed Sagar (26 May - July 1999):
high-altitude air strikes at 16,000-18,000 ft, Mirage-2000 laser-guided Paveway II strikes on
Tiger Hill & Muntho Dhalo bunkers, and 3-hit ego-roast + debate format (AGENTS.md #19, #20).

Facts (see SOURCES):
  - Operation Safed Sagar launched on 26 May 1999 as the IAF air component of the Kargil War.
  - World's highest-altitude air warfare (~16,000-18,000 ft peaks in Dras-Kargil-Batalik).
  - IAF Mirage-2000 aircraft used Litening targeting pods and laser-guided bombs to destroy
    entrenched hilltop bunkers on Tiger Hill and Muntho Dhalo.
"""

import math
import sys

import cairo

from core import airwar as aw
from core import delivery
from core import engine
from core import figures as fg
from core import himalaya as hm
from core import lego
from core.engine import *  # noqa: F401,F403
from core.figures import camera, contact, flash, form, mix, person, soft, stroke, vgrad
from shorts.chabahar import Cued

TOPIC = "OPERATION SAFED SAGAR 1999 KARGIL IAF MIRAGE 2000 LASER BOMB"
OUTPUTS = {"edge": "safed_sagar_1999_short.mp4", "files": "safed_sagar_1999_short.mp4"}
LEGO = {"header": "clean", "caption": "typewriter", "transition": "shutter", "palette": "glacier", "ending": "poll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 126
MUSIC_STYLE = "tension"
MUSIC_VOLUME = 0.16
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 26.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")
WHITE = (1, 1, 1)

SOURCES = [
    "IAF Operation Safed Sagar (26 May - July 1999): high-altitude air operations in Kargil (~16,000-18,000 ft).",
    "IAF Mirage-2000H with Litening pod and Paveway II LGBs destroyed bunkers on Tiger Hill and Muntho Dhalo.",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "accent": GOLD, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Payoff snow peaks: Mirage-2000 banking past icy ridge with bunker explosion; close-up of IAF pilot",
       [("रजाई में बैठकर रील घिसने वालो,", "RAJAAI MEIN BAITHKAR REEL GHISNE WALO,"), ("सोलह हजार फीट पर", "SOLAH HAZAAR FEET PAR"), ("मिराज ने कहर बरपाया।", "MIRAGE NE KAHAR BARPAAYA.")], "build"),
    _s("high", "Airfield scramble at dawn: Mirage-2000 climbing over snow valleys; close-up of wingman cockpit",
       [("पहाड़ों में उड़ना कठिन था,", "PAHAADON MEIN UDNA KATHIN THA,"), ("पर वायुसेना ने", "PAR VAAYUSENA NE"), ("सफेद सागर छेड़ा।", "SAFED SAAGAR CHHEDA.")], "tell"),
    _s("strike", "Mirage-2000 releasing laser-guided bomb onto Tiger Hill bunker; close-up explosion & debris",
       [("मिराज दो हजार ने लेजर बम से,", "MIRAGE DO HAZAAR NE LASER BOM SE,"), ("टाइगर हिल के बंकर", "TIGER HILL KE BUNKER"), ("उड़ा दिए।", "UDA DIYE.")], "punch"),
    _s("roast", "High-altitude snow valley flight through flak clouds; close-up of determined IAF squadron leader",
       [("तुम कमरे में बैठे रहो,", "TUM KAMRE MEIN BAITHE RAHO,"), ("पायलटों ने बर्फ पर", "PILOTON NE BARF PAR"), ("बाजी लगाई।", "BAAZI LAGAAYI.")], "build"),
    _s("debate", "Twin Mirage-2000s flying over tricolor-lit Kargil peaks; close-up of IAF officer saluting",
       [("अब बताओ,", "AB BATAO,"), ("कारगिल का बड़ा मोड़ कौन था,", "KARGIL KA BADA MOD KAUN THA,"), ("मिराज या बोफोर्स।", "MIRAGE YA BOFORS.")], "punch"),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "MIRAGE": SKY, "SOLAH": GOLD, "KAHAR": RED, "SAFED": WHITE,
    "SAAGAR": SKY, "LASER": GOLD, "TIGER": SAFFRON, "BUNKER": RED,
    "BAAZI": GREEN, "KARGIL": SAFFRON, "BOFORS": GOLD,
}

_CACHE = {}


def cached(key, fn):
    if key not in _CACHE:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        fn(c)
        _CACHE[key] = s
    return _CACHE[key]


def stamp(ctx, surf):
    ctx.set_source_surface(surf, 0, 0)
    ctx.paint()


# =============================================================================
# 3 Full-Bleed Painted Worlds
# =============================================================================
def _kargil_peaks(ctx):
    vgrad(ctx, [(0.0, "#081226"), (0.35, "#1A3460"), (0.68, "#4A78A8"), (1.0, "#1E2836")])
    # 3 snow-capped Himalayan ridge layers
    form(ctx, [(-120, 920), (140, 560), (420, 820), (680, 480), (960, 780), (1200, 920), (1200, 1140), (-120, 1140)],
         hexc("#DCE8F4"), hexc("#4A6482"), (-120, 480), (1200, 1140), w=1.0)
    form(ctx, [(-120, 1020), (260, 740), (540, 880), (860, 700), (1200, 980), (1200, 1160), (-120, 1160)],
         hexc("#8AA2BE"), hexc("#2E3E54"), (-120, 700), (1200, 1160), w=0.8)
    # snowfield floor y=1040..H
    form(ctx, [(-140, 1040), (W + 140, 1040), (W + 140, H + 140), (-140, H + 140)],
         hexc("#C8D8E8"), hexc("#2A384C"), (-140, 1040), (W + 140, H + 140), w=1.0)


def _dawn_airbase(ctx):
    vgrad(ctx, [(0.0, "#121830"), (0.35, "#3E4A72"), (0.68, "#E89858"), (1.0, "#242834")])
    circle(ctx, 540, 540, 160, GOLD, 0.20)
    form(ctx, [(-120, 880), (240, 740), (580, 830), (920, 720), (1200, 880), (1200, 1080), (-120, 1080)],
         hexc("#323C54"), hexc("#161C28"), (-120, 720), (1200, 1080), w=0.8)
    # runway y=1040..H
    form(ctx, [(-140, 1040), (W + 140, 1040), (W + 140, H + 140), (-140, H + 140)],
         hexc("#3A404C"), hexc("#12161E"), (-140, 1040), (W + 140, H + 140), w=1.0)


def _tiger_ridge(ctx):
    vgrad(ctx, [(0.0, "#0A0E1C"), (0.40, "#1E2C48"), (0.76, "#584440"), (1.0, "#1C1A20")])
    # steep dark rock peak with bunker
    form(ctx, [(-140, 1080), (180, 780), (540, 560), (880, 760), (1220, 1080), (1220, H + 140), (-140, H + 140)],
         hexc("#4C5462"), hexc("#141820"), (-140, 560), (1220, H + 140), w=1.2)
    # bunker on peak
    form(ctx, [(470, 540), (610, 540), (630, 585), (450, 585)], hexc("#6E7278"), hexc("#282A2E"), (450, 540), (630, 585), w=1.2)


# =============================================================================
# Equipment: IAF Mirage-2000 Delta-Wing Fighter & Laser-Guided Bomb
# =============================================================================
def _mirage2000(ctx, x, y, ang=0.0, s=1.0, afterburner=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if afterburner:
        form(ctx, [(-165, 0), (-95, -14), (-95, 14)], hexc("#FFF6C0"), hexc("#FF8820"), (-165, -14), (-95, 14), w=0.4)
    # delta wings
    form(ctx, [(-85, -10), (35, -8), (-78, -96), (-98, -90)], hexc("#8894A4"), hexc("#46505E"), (-98, -96), (35, -8), w=1.0)
    form(ctx, [(-85, 10), (35, 8), (-78, 96), (-98, 90)], hexc("#7E8A9A"), hexc("#3E4856"), (-98, 8), (35, 96), w=1.0)
    # fuselage + radome
    form(ctx, [(-96, -14), (68, -12), (118, 0), (68, 12), (-96, 14)], hexc("#B0BCC8"), hexc("#54606E"), (-96, -14), (118, 14), w=1.2)
    # canopy
    form(ctx, [(28, -9), (64, -7), (76, 0), (64, 7), (28, 9)], hexc("#A8DCFF"), hexc("#284868"), (28, -9), (76, 9), w=0.9)
    # IAF tricolor fin flash
    for i, col in enumerate(("#FF9933", "#FFFFFF", "#138808")):
        ctx.rectangle(-76 + i * 7, -6, 7, 12)
        rgba(ctx, hexc(col), 0.95)
        ctx.fill()
    ctx.restore()


def _lgb_bomb(ctx, x, y, ang, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-42, -9), (28, -9), (48, 0), (28, 9), (-42, 9)], hexc("#708268"), hexc("#2E3828"), (-42, -9), (48, 9), w=1.0)
    form(ctx, [(-42, -18), (-24, -9), (-24, 9), (-42, 18)], hexc("#586850"), hexc("#242C20"), (-42, -18), (-24, 18), w=0.8)
    ctx.restore()


IAF_BLUE = (hexc("#4E6E98"), hexc("#2A4264"), hexc("#101E32"))
fg.WHO.update({
    "iaf_pilot_1": {"skin": fg.TAN, "cloth": IAF_BLUE, "hat": "helmet", "hatc": (hexc("#D8DCE4"), hexc("#8A929E"), hexc("#3A404A")),
                    "tache": "#1C1614", "hair": "#1C1614", "age": 0.25, "rank": True, "iris": "#3A2414", "medals": 1},
    "iaf_wingman": {"skin": fg.DEEP, "cloth": IAF_BLUE, "hat": "helmet", "hatc": (hexc("#C8D0DC"), hexc("#7A8494"), hexc("#2E3440")),
                    "hair": "#17131C", "age": 0.15, "iris": "#3A2414"},
    "iaf_sqn_ldr": {"skin": fg.FAIR, "cloth": IAF_BLUE, "hat": "beret", "hatc": (hexc("#385888"), hexc("#1C3254"), hexc("#0A1628")),
                    "tache": "#2A221E", "beard": "#2A221E", "hair": "#2A221E", "age": 0.45, "rank": True, "iris": "#3A2414", "medals": 3},
})


def _hook_banner(ctx, t, top, bot):
    if t >= 3.0:
        return
    a = 1.0 if t < 2.5 else clamp((3.0 - t) / 0.5, 0.0, 1.0)
    ctx.save()
    text(ctx, top, 540, 235, 56, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=10, a=a)
    text(ctx, bot, 540, 305, 64, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=10, a=a)
    ctx.restore()


# =============================================================================
# 5 Scenes (2 shots each)
# =============================================================================
class Hook(Cued):
    accent = RED
    def beats(self, d):
        return {"c": self.cue("MIRAGE", d * 0.48)}

    def events(self, d):
        return [(0.15, "whoosh"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 680)
            stamp(ctx, cached("rs_ss_peaks", _kargil_peaks))
            _mirage2000(ctx, lerp(180, 820, u), lerp(520, 380, u), ang=-0.22, s=1.45)
            fg.flash(ctx, 540, 740, 130, GOLD, 0.65 * u)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 740)
            stamp(ctx, cached("rs_ss_peaks", _kargil_peaks))
            person(ctx, 540, 1480, 1.20, t, "iaf_pilot_1", pose="point", mood="firm", look=(-0.3, -0.1))
            ctx.restore()
        _hook_banner(ctx, t, "OP SAFED SAGAR 1999", "MIRAGE-2000 AT 16,000 FT")


class High(Cued):
    accent = SKY
    def beats(self, d):
        return {"c": self.cue("SAFED", d * 0.52)}

    def events(self, d):
        return [(0.15, "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 700)
            stamp(ctx, cached("rs_ss_airbase", _dawn_airbase))
            _mirage2000(ctx, lerp(200, 860, u), lerp(920, 440, u), ang=-0.52, s=1.35)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 740)
            stamp(ctx, cached("rs_ss_airbase", _dawn_airbase))
            person(ctx, 540, 1480, 1.20, t, "iaf_wingman", pose="guard", mood="firm", look=(0.4, -0.1))
            ctx.restore()


class Strike(Cued):
    accent = SAFFRON
    def beats(self, d):
        return {"c": self.cue("BUNKER", d * 0.52)}

    def events(self, d):
        return [(0.15, "whoosh"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 640)
            stamp(ctx, cached("rs_ss_tiger", _tiger_ridge))
            _mirage2000(ctx, lerp(160, 480, u), 320, ang=0.05, s=1.2)
            bx = lerp(340, 540, u)
            by = lerp(340, 560, u * u)
            _lgb_bomb(ctx, bx, by, math.atan2(560 - 340, 540 - 340), 1.05)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.05, 1.15, u), 540, 560)
            stamp(ctx, cached("rs_ss_tiger", _tiger_ridge))
            fg.flash(ctx, 540, 560, 220, GOLD, 0.9 * (1.0 - 0.4 * u))
            fg.dust(ctx, t, y=580, c=hexc("#8A8E96"), a=0.45)
            ctx.restore()


class Roast(Cued):
    accent = GOLD
    def beats(self, d):
        return {"c": self.cue("BARF", d * 0.52)}

    def events(self, d):
        return [(0.15, "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 680)
            stamp(ctx, cached("rs_ss_peaks", _kargil_peaks))
            _mirage2000(ctx, lerp(180, 820, u), 480, ang=-0.12, s=1.2)
            _mirage2000(ctx, lerp(100, 740, u), 620, ang=-0.12, s=1.0)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 740)
            stamp(ctx, cached("rs_ss_peaks", _kargil_peaks))
            person(ctx, 540, 1480, 1.20, t, "iaf_sqn_ldr", pose="show", mood="firm", look=(-0.2, 0.0))
            ctx.restore()


class Debate(Cued):
    accent = GREEN
    def beats(self, d):
        return {"c": self.cue("MIRAGE", d * 0.48)}

    def events(self, d):
        return [(0.2, "boom")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 680)
            stamp(ctx, cached("rs_ss_peaks", _kargil_peaks))
            _mirage2000(ctx, 380, 440, ang=-0.20, s=1.25)
            _mirage2000(ctx, 680, 560, ang=-0.20, s=1.05)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 740)
            stamp(ctx, cached("rs_ss_peaks", _kargil_peaks))
            person(ctx, 540, 1480, 1.20, t, "iaf_pilot_1", pose="salute", mood="firm", look=(0.0, 0.0))
            ctx.restore()


SCENES = [Hook(), High(), Strike(), Roast(), Debate()]
SCENE_CLASSES = {"hook": Hook, "high": High, "strike": Strike, "roast": Roast, "debate": Debate}

UPLOAD = {
    "titles": [
        "Operation Safed Sagar 1999: 16,000 Ft Par Mirage-2000 Ne Kargil Kaise Palta? #shorts",
        "Kargil 1999: Jab IAF Ke Mirage-2000 Ne Laser Bomb Se Bunker Uda Diye #shorts",
        "Operation Safed Sagar: Duniya Ki Sabse Oonchi Air War Ka Sach #shorts",
    ],
    "thumb_text": "MIRAGE-2000 AT 16,000 FT",
    "queries": ["operation safed sagar 1999", "mirage 2000 kargil", "indian air force kargil"],
    "description": (
        "26 May 1999 ko Indian Air Force ne Operation Safed Sagar shuru kiya. 16,000-18,000 feet ki oonchai par "
        "Mirage-2000 aircraft ne laser-guided bombs se Tiger Hill aur Muntho Dhalo ke bunkers tabah kar diye.\n\n"
        "Aapke hisaab se Kargil jeet ka sabse bada turning point kya tha: IAF Mirage-2000 ya Bofors Artillery? Comment mein likhein!\n\n"
        "#operationsafedsagar #kargil1999 #indianairforce #mirage2000 #realityshift #shorts"
    ),
    "tags": [
        "operation safed sagar", "kargil war 1999", "mirage 2000 iaf", "indian air force",
        "tiger hill kargil", "reality shift", "defence shorts", "shorts",
    ],
    "hashtags": ["#Shorts", "#SafedSagar", "#Kargil1999"],
    "pinned_comment": "Kargil War 1999 ka sabse bada game-changer kaun tha: IAF KA MIRAGE-2000 (laser strike) ya BOFORS ARTILLERY? Apni raay likho!",
}


def thumbnail(ctx):
    stamp(ctx, cached("rs_ss_tiger", _tiger_ridge))
    _mirage2000(ctx, 560, 420, ang=-0.22, s=1.45)
    fg.flash(ctx, 540, 560, 180, GOLD, 0.85)
    text(ctx, "OP SAFED SAGAR 1999", 540, 250, 62, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=10)
    text(ctx, "MIRAGE-2000 AT 16,000 FT", 540, 330, 50, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=10)


if __name__ == "__main__":
    run(sys.argv[1:])
