"""28 Din, 28 Geeta Niyam - Day 18: Samay Ki Asli Keemat (~23 s, 6 scenes / 13 shots, loop). 18 Dec 2026, slot Sat 19 Dec 5:30 PM.

Day 17 ended with "kal ka geeta niyam, samay ki asli keemat" - this episode answers it.

  1. neend   - payoff glimpse: Ankit squeezes through the closing exam gate under the 7:59 clock -> asleep in bed, alarm ringing
  2. alarm   - top-down: his sleepy hand reaches for the phone -> close-up: thumb on SNOOZE, a mor-pankh blazes on the screen -> eyes snap open
  3. bhaga   - he runs down the morning road, Shri Krishna's golden form above -> the gate closes right behind him (payoff ~10 s)
  4. baba    - the hooded gatekeeper baba speaks, one finger up -> close-up, late students stuck outside the bars
  5. mudkar  - Ankit turns back in shock -> the shawl falls, Shri Krishna stands there with the bansuri and Sudarshan, smiling
  6. kal     - Ankit bows to Maa, the altar glows: tomorrow's niyam; loop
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

from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _film_grain
from kathas.geeta_niyam_15_sapna import camera, flash, rays, shade, sparkle_burst, sparks
from kathas.geeta_niyam_16_parchi import dost, mor_pankh, petals_gold
from kathas.krishna_virat_roop import chakra

TOPIC = "28 DIN 28 GEETA NIYAM DAY 18 SAMAY KI ASLI KEEMAT AALAS KA EK MINUT"
OUTPUTS = {"edge": "geeta_niyam_18_samay_short.mp4", "files": "geeta_niyam_18_samay_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 86
MUSIC_SEED = 1818
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45

SOURCES = [
    "Bhagavad Gita 6.16-6.17 (yoga is not for one who sleeps too much; regulated sleep and waking remove sorrow).",
    "Bhagavad Gita 14.8 and 18.39 (tamas binds through negligence, laziness and sleep; the 'happiness' of oversleeping is tamasic) - "
    "the gatekeeper's line 'aalas ka ek minut poora saal chheen leta hai' is our paraphrase, not a verse.",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit and the gatekeeper baba are fictional everyday characters).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("neend", "Payoff glimpse: Ankit squeezes through the closing exam gate under a 7:59 clock; then asleep in bed, alarm ringing",
       [("कान्हा ने अंकित को,", "KANHA NE ANKIT KO,"), ("सोने क्यों नहीं दिया।", "SONE KYUN NAHI DIYA.")], "build"),
    _s("alarm", "Top-down bed: his sleepy hand reaches for the phone; close-up thumb on SNOOZE, a mor-pankh blazes on the screen; eyes snap open",
       [("परीक्षा की सुबह वो", "PAREEKSHA KI SUBAH VO"), ("अलार्म बंद करने लगा,", "ALARM BAND KARNE LAGA,"), ("तो फोन पर", "TO PHONE PAR"),
        ("मोर पंख चमक उठा।", "MOR PANKH CHAMAK UTHA.")], "low"),
    _s("bhaga", "He runs down the morning road under Shri Krishna's golden form; the exam gate closes right behind him",
       [("वो उठकर भागा,", "VO UTHKAR BHAAGA,"), ("तो गेट बंद होने से", "TO GATE BAND HONE SE"), ("पहले अंदर पहुंच गया।", "PEHLE ANDAR PAHUNCH GAYA.")], "punch"),
    _s("baba", "The hooded gatekeeper baba speaks with one finger up; close-up, late students stuck outside the bars",
       [("गेट वाले बाबा बोले,", "GATE WALE BABA BOLE,"), ("आलस का एक मिनट", "AALAS KA EK MINUT"), ("पूरा साल छीन लेता है।", "POORA SAAL CHHEEN LETA HAI.")], "awe"),
    _s("mudkar", "Ankit turns back in shock; the shawl falls and Shri Krishna stands at the gate with bansuri and Sudarshan, smiling",
       [("अंकित ने मुड़कर देखा,", "ANKIT NE MUDKAR DEKHA,"), ("तो बाबा की जगह", "TO BABA KI JAGAH"), ("कृष्ण मुस्कुरा रहे थे।", "KRISHNA MUSKURA RAHE THE.")], "awe"),
    _s("kal", "Ankit bows to Maa at the home altar; cross-fade to scene 1",
       [("कल का गीता नियम,", "KAL KA GEETA NIYAM,"), ("रिश्तों में सम्मान।", "RISHTON MEIN SAMMAAN.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KANHA": hexc("#82C4FF"), "KRISHNA": hexc("#82C4FF"), "ANKIT": hexc("#9AD0FF"), "SONE": SAFF, "KYUN": SAFF, "ALARM": hexc("#FF8A80"), "BAND": hexc("#FF8A80"),
    "MOR": hexc("#69F0AE"), "PANKH": hexc("#69F0AE"), "BHAAGA": SAFF, "GATE": GOLD_A, "PAHUNCH": hexc("#69F0AE"), "BABA": GOLD_A,
    "AALAS": hexc("#FF8A80"), "MINUT": GOLD_A, "SAAL": hexc("#FF8A80"), "MUSKURA": hexc("#69F0AE"), "SAMMAAN": GOLD_A, "RISHTON": GOLD_A,
})

RED = hexc("#FF3A2A")
BABA_SKIN = (hexc("#E9B68C"), hexc("#B97C52"), hexc("#683C20"))
SHAWL = (hexc("#B4583C"), hexc("#7A2A1A"), hexc("#2E0C08"))
KURTA = (hexc("#F6EEDE"), hexc("#CDBFA4"), hexc("#6E624E"))
p.CAST["baba"] = (BABA_SKIN, SHAWL, KURTA)
_BABA = {"shadow": 0.0, "pankh": 1.0}


# =============================================================================
# The gatekeeper baba (Shri Krishna in disguise): hooded shawl, white beard, lathi
# =============================================================================
def baba_head(ctx, t):
    w1, w2 = hexc("#FFFFFF"), hexc("#A8B0C2")
    for d in (-1, 1):                                                         # white hair at the temples
        form(ctx, [(d * 40, -44), (d * 54, -20), (d * 56, 16), (d * 46, 30), (d * 42, 0)], w1, w2, (0, -40), (0, 30), w=0.8)
    m.white_beard(ctx)
    for j in range(3):                                                        # the years on his forehead
        ctx.move_to(-24, -40 + 7 * j)
        ctx.curve_to(-8, -44 + 7 * j, 8, -44 + 7 * j, 24, -40 + 7 * j)
        stroke(ctx, BABA_SKIN[2], 1.1, 0.35)
    outer = [(-84, 100), (-70, 24), (-68, -58), (-44, -104), (0, -118), (44, -104), (68, -58), (70, 24), (84, 100)]
    inner = [(54, 100), (52, 24), (50, -36), (32, -66), (0, -74), (-32, -66), (-50, -36), (-52, 24), (-54, 100)]
    form(ctx, outer + inner, SHAWL[0], SHAWL[2], (-60, -110), (70, 90), k=0.12, w=1.6,
         blobs=[(-50, -60, 30, 60, SHAWL[0], 0.5), (56, 10, 22, 80, SHAWL[2], 0.6)])
    for c, w in ((hexc("#8A5A10"), 6), (hexc("#E8B84A"), 3)):                 # woven border on the hood edge
        m.smooth(ctx, inner, k=0.12)
        stroke(ctx, c, w)
    if _BABA["pankh"] > 0:                                                    # the hint: a mor-pankh tucked in the hood
        mor_pankh(ctx, 44, -112, 0.5, 0.35)
    if _BABA["shadow"] > 0:
        soft(ctx, 0, -22, 62, 36, hexc("#1A0A06"), 0.45 * _BABA["shadow"])


p.HEADS["baba"] = baba_head


def lathi(ctx, x0, y0, x1, y1):
    for c, w in ((hexc("#2A1608"), 16), (hexc("#7A4E26"), 10), (hexc("#B07A44"), 3)):
        line(ctx, [(x0, y0), (x1, y1)], c, w)


def baba(ctx, x, y, s, t, mood="calm", talk=False, look=(0, 0), hand=0.0, push=0.0, a=1.0, shadow=0.0, pankh=1.0):
    """hand 0..1 raises his left hand with one finger up; push 0..1 = right hand on the gate."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        lx = lerp(168, 230, push)
        lathi(ctx, lx - 10, -880, lx + 20, 0)
        for d in (-1, 1):
            tube(ctx, [(d * 30, -440), (d * 34, -240), (d * 36, -40)], [46, 38, 30], KURTA, 16, 1.6)
            form(ctx, [(d * 36 - 24, -30), (d * 36 + 22, -30), (d * 44 + 30, -4), (d * 42 + 18, 8), (d * 36 - 26, 8)], hexc("#8A5A30"), hexc("#3A200C"),
                 (0, -30), (0, 8), k=0.12)
        form(ctx, [(-30, -732), (-84, -712), (-96, -660), (-92, -520), (-108, -300), (108, -300), (92, -520), (96, -660), (84, -712), (30, -732)],
             KURTA[0], KURTA[2], (-80, -700), (90, -320), k=0.12, blobs=[(-40, -600, 40, 120, KURTA[0], 0.6), (70, -480, 30, 160, KURTA[2], 0.5)])
        el = (lerp(-122, -176, hand), lerp(-570, -640, hand))
        wr = (lerp(-108, -214, hand), lerp(-452, -772, hand))
        m.arm(ctx, (-86, -690), el, wr, BABA_SKIN, kind="open" if hand > 0.5 else "relaxed", side=-1, bangle=False, armlet=False)
        m.arm(ctx, (86, -690), (lerp(134, 170, push), lerp(-590, -620, push)), (lx - 4, lerp(-520, -560, push)), BABA_SKIN, kind="fist", bangle=False, armlet=False)
        for d, e in ((-1, el), (1, (lerp(134, 170, push), lerp(-590, -620, push)))):
            tube(ctx, [(d * 86, -690), ((d * 86 + e[0]) / 2, (-690 + e[1]) / 2), e], [34, 30, 26], KURTA, 14, 1.4)
        sway = 6 * math.sin(t * 1.3)
        for d in (-1, 1):                                                     # the shawl over both shoulders, hanging in front
            form(ctx, [(d * 20, -760), (d * 92, -728), (d * 118, -640), (d * 112, -470), (d * 104 + sway, -330), (d * 62 + sway, -340), (d * 54, -520), (d * 40, -660)],
                 SHAWL[0], SHAWL[2], (d * 30, -700), (d * 110, -400), k=0.14, w=1.6, blobs=[(d * 80, -560, 26, 140, SHAWL[2], 0.5)])
            for c, w in ((hexc("#8A5A10"), 7), (hexc("#E8B84A"), 3)):
                ctx.move_to(d * 54, -520)
                ctx.curve_to(d * 56, -440, d * 60 + sway, -380, d * 62 + sway, -340)
                stroke(ctx, c, w)
        ctx.save()
        ctx.translate(0, -800)
        _BABA["shadow"], _BABA["pankh"] = shadow, pankh
        p.face(ctx, t, "baba", mood, look=look, talk=talk)
        ctx.restore()
        ctx.restore()
    dv.group(ctx, a, draw)


def fallen_shawl(ctx, x, y, s, u=1.0):
    """The empty shawl and the lathi lying where the baba stood."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * lerp(1.0, 0.5, u))
    form(ctx, [(-170, 0), (-120, -90), (-40, -130), (60, -120), (150, -70), (190, 0), (60, 20), (-60, 22)], SHAWL[0], SHAWL[2], (-100, -120), (120, 20), k=0.2,
         blobs=[(-20, -60, 60, 30, SHAWL[0], 0.6), (80, -20, 50, 20, SHAWL[2], 0.6)])
    ctx.restore()
    lathi(ctx, x - 230 * s, y + 10 * s, x + 220 * s, y - 20 * s)


# =============================================================================
# Ankit asleep, seen from above
# =============================================================================
BED_X, BED_Y, BED_S, BED_TH = 960, 1010, 1.0, -math.pi / 2 + 0.10
PHONE_AT = (340, 560)


def to_local(sx, sy):
    dx, dy = (sx - BED_X) / BED_S, (sy - BED_Y) / BED_S
    c, s_ = math.cos(-BED_TH), math.sin(-BED_TH)
    return dx * c - dy * s_, dx * s_ + dy * c


def small_phone(ctx, x, y, t, ring=1.0, peacock=0.0):
    buzz = 4 * math.sin(t * 60) * ring
    ctx.save()
    ctx.translate(x + buzz, y)
    ctx.rotate(0.18)
    if ring > 0:
        for k in range(3):
            q = (t * 1.6 + k / 3) % 1
            ctx.new_sub_path()
            ctx.arc(0, 0, 90 + 90 * q, 0, math.tau)
            stroke(ctx, hexc("#FFE6A0"), 4, 0.5 * (1 - q) * ring)
    glow(ctx, 0, 0, 200, hexc("#FFD27A") if peacock > 0 else hexc("#9AC8FF"), 0.5 + 0.4 * peacock)
    rrect(ctx, -52, -96, 104, 192, 16)
    rgba(ctx, hexc("#14161E"))
    ctx.fill()
    rrect(ctx, -44, -86, 88, 172, 12)
    rgba(ctx, m.mix(hexc("#5A7AB8"), hexc("#FFE08A"), peacock))
    ctx.fill()
    if peacock > 0:
        mor_pankh(ctx, 0, 20, 0.7, 0.1)
    ctx.restore()


def bedside(ctx, t, ring=1.0, peacock=0.0):
    """The side table: Kanha's little frame, a diya, a mor-pankh and the phone."""
    rrect(ctx, 40, 380, 470, 360, 26)
    rgba(ctx, hexc("#3A2210"))
    ctx.fill()
    rrect(ctx, 54, 392, 442, 332, 20)
    g = cairo.LinearGradient(0, 392, 0, 724)
    g.add_color_stop_rgb(0, *hexc("#8A5A30")[:3])
    g.add_color_stop_rgb(1, *hexc("#5A3618")[:3])
    ctx.set_source(g)
    ctx.fill()
    rrect(ctx, 86, 420, 130, 170, 10)                                         # Kanha's frame
    rgba(ctx, hexc("#C8962E"))
    ctx.fill()
    rrect(ctx, 98, 432, 106, 146, 6)
    rgba(ctx, hexc("#FFE6B0"))
    ctx.fill()
    ctx.save()
    ctx.rectangle(98, 432, 106, 146)
    ctx.clip()
    m.krishna(ctx, 151, 640, 0.20, t, pose="flute")
    ctx.restore()
    p.diya(ctx, 150, 660, 0.5, t, halo=0.6)
    mor_pankh(ctx, 250, 650, 0.6, -1.2)
    small_phone(ctx, PHONE_AT[0], PHONE_AT[1], t, ring, peacock)


def bedroom_top(ctx, t, reach=0.0, lid=1.0, mood="calm", ring=1.0, peacock=0.0, dark=0.55):
    g = cairo.LinearGradient(0, -200, 0, H + 200)
    for at, col in ((0, "#6A4428"), (1, "#3A2414")):
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    ctx.rectangle(-300, -300, W + 600, H + 600)
    ctx.set_source(g)
    ctx.fill()
    for k in range(-2, 14):                                                   # floor planks
        line(ctx, [(-300, 120 * k), (W + 300, 120 * k + 30)], hexc("#2A160A"), 3, 0.5)
    bedside(ctx, t, ring, peacock)
    rrect(ctx, 0, 760, 1120, 560, 30)                                         # the bed
    rgba(ctx, hexc("#2E1A0E"))
    ctx.fill()
    rrect(ctx, 20, 780, 1100, 520, 24)
    rgba(ctx, hexc("#C8D8EE"))
    ctx.fill()
    form(ctx, [(70, 820), (300, 810), (320, 1000), (300, 1190), (70, 1180), (50, 1000)], hexc("#FFFFFF"), hexc("#B8C4D8"), (60, 820), (300, 1180), k=0.25)
    ctx.save()
    ctx.translate(BED_X, BED_Y)
    ctx.rotate(BED_TH)
    ctx.scale(BED_S, BED_S)
    p.ankit(ctx, 0, 0, 1.0, t, pose="stand", mood=mood, look=(0, 0))
    if lid > 0:                                                               # closed eyelids
        ctx.save()
        ctx.translate(0, -800)
        ctx.rotate(0.02 * math.sin(t * 1.4))
        for d in (-1, 1):
            soft(ctx, d * 19, -3, 17, 12, m.mix(p.ANKIT_SKIN[1], p.ANKIT_SKIN[0], 0.5), lid)
            soft(ctx, d * 19, -3, 15, 10, m.mix(p.ANKIT_SKIN[1], p.ANKIT_SKIN[0], 0.5), lid)
            ctx.move_to(d * 19 - 12, 0)
            ctx.curve_to(d * 19 - 5, 6, d * 19 + 5, 6, d * 19 + 12, 0)
            stroke(ctx, hexc("#1A0C0C"), 2.4, lid)
        ctx.restore()
    breathe = 6 * math.sin(t * 2.2)
    form(ctx, [(-190, -712), (-60, -726 - breathe), (60, -726 - breathe), (190, -712), (200, -300), (190, 60), (-190, 60), (-200, -300)],
         hexc("#E86A5A"), hexc("#7A1E22"), (-150, -700), (150, 40), k=0.10, w=2,
         blobs=[(-120, -400, 60, 300, hexc("#7A1E22"), 0.35), (60, -500, 50, 200, hexc("#FF9A80"), 0.35)])
    for k in range(4):                                                        # quilt stitches
        line(ctx, [(-180, -560 + 150 * k), (180, -560 + 150 * k)], hexc("#FFD0B0"), 2, 0.4)
    if reach > 0:                                                             # his hand creeps out for the phone
        tx, ty = to_local(PHONE_AT[0] - 10, PHONE_AT[1] + 70)
        sh = (100, -680)
        wr = (lerp(160, tx, reach), lerp(-640, ty, reach))
        el = ((sh[0] + wr[0]) / 2 + 60, (sh[1] + wr[1]) / 2 + 30)
        m.arm(ctx, sh, el, wr, p.ANKIT_SKIN, r=(24, 19, 12), kind="relaxed", bangle=False, armlet=False)
        tube(ctx, [sh, ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2), el], [34, 31, 28], p.SHIRT, 14, 1.4)
    ctx.restore()
    shade(ctx, "#0A1430", 0.45 * dark)
    glow(ctx, 200, 600, 360, hexc("#FFC25A"), 0.35)


# =============================================================================
# The exam gate (camera inside the compound, looking out at the street)
# =============================================================================
def ghadi(ctx, x, y, r, mins):
    """Round clock showing 7:mm (mins 60 = 8:00)."""
    glow(ctx, x, y, r * 1.8, hexc("#FFF0B0"), 0.35)
    circle(ctx, x, y, r + 12, hexc("#3A2410"))
    circle(ctx, x, y, r + 6, hexc("#C8962E"))
    circle(ctx, x, y, r, hexc("#FBF6EA"))
    for i in range(12):
        an = i * math.tau / 12
        line(ctx, [(x + (r - 14) * math.sin(an), y - (r - 14) * math.cos(an)), (x + (r - 4) * math.sin(an), y - (r - 4) * math.cos(an))], hexc("#2A1A10"), 4 if i % 3 == 0 else 2)
    ha = (7 + mins / 60) * math.tau / 12
    ma = mins * math.tau / 60
    line(ctx, [(x, y), (x + r * 0.5 * math.sin(ha), y - r * 0.5 * math.cos(ha))], hexc("#2A1A10"), 8)
    line(ctx, [(x, y), (x + r * 0.82 * math.sin(ma), y - r * 0.82 * math.cos(ma))], RED if mins >= 59 else hexc("#2A1A10"), 5)
    circle(ctx, x, y, 7, hexc("#2A1A10"))


def street(ctx, t, shift=0.0):
    g = cairo.LinearGradient(0, -200, 0, 1400)
    for at, col in ((0, "#3C8AD8"), (0.5, "#A8D6F4"), (1, "#FFE8B8")):
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    ctx.rectangle(-400, -400, W + 800, 1900)
    ctx.set_source(g)
    ctx.fill()
    glow(ctx, 820, 760, 520, hexc("#FFF0B0"), 0.8)
    circle(ctx, 820, 760, 70, hexc("#FFF8DA"))
    for k in range(4):
        cloud(ctx, -60 + 340 * k + (t * 16) % 60, 300 + 80 * rnd(k, 5), 0.9, hexc("#FFFFFF"), hexc("#B8D8F0"), seed=k + 60)
    for k in range(10):                                                       # far city and trees across the road
        x, w, h = -260 + 170 * k - shift % 170, 150, 200 + 260 * rnd(k, 6)
        ctx.rectangle(x, 1340 - h, w, h + 10)
        rgba(ctx, m.mix(hexc("#9AB4CC"), hexc("#FFFFFF"), 0.3 * rnd(k, 7)))
        ctx.fill()
        for j in range(int(h // 64)):
            for i in range(3):
                ctx.rectangle(x + 20 + 42 * i, 1340 - h + 24 + 64 * j, 22, 30)
                rgba(ctx, hexc("#EAF4FF"), 0.7)
                ctx.fill()
    for k in range(8):
        x = -200 + 200 * k - shift * 1.4 % 200
        soft(ctx, x, 1260, 90, 110, hexc("#3E7A3A"), 0.95)
        soft(ctx, x + 20, 1220, 60, 70, hexc("#6AA84A"), 0.8)
    g = cairo.LinearGradient(0, 1340, 0, 1520)
    g.add_color_stop_rgb(0, *hexc("#8A8A90")[:3])
    g.add_color_stop_rgb(1, *hexc("#5A5A62")[:3])
    ctx.rectangle(-400, 1340, W + 800, 200)
    ctx.set_source(g)
    ctx.fill()


def gate_world(ctx, t, close=0.0, mins=58.0, late=0.0, aura=0.0):
    street(ctx, t)
    if late > 0:                                                              # students who came one minute late
        for k, x in enumerate((360, 520, 690)):
            dost(ctx, x, 1500, 0.52, t + k, bad=False, seed=k + 7)
            for d in (-1, 1):
                tube(ctx, [(x + d * 40, 1500 - 380), (x + d * 54, 1500 - 470 * late)], [10, 8], (hexc("#2A2034"), hexc("#140E22"), hexc("#06040C")), 8, 0)
    gap = 290 * (1 - close)
    for d in (-1, 1):                                                         # sliding iron gate halves
        x0 = 540 - d * gap if d > 0 else 540 + gap
        xa, xb = (540 - 290 - gap, 540 - gap) if d < 0 else (540 + gap, 540 + 290 + gap)
        for y in (990, 1240, 1480):
            ctx.rectangle(xa, y - 10, xb - xa, 20)
            rgba(ctx, hexc("#2A3040"))
            ctx.fill()
        for k in range(9):
            bx = xa + 12 + (xb - xa - 24) * k / 8
            line(ctx, [(bx, 990), (bx, 1490)], hexc("#2A3040"), 12)
            line(ctx, [(bx - 3, 990), (bx - 3, 1490)], hexc("#6A7890"), 3)
            ctx.move_to(bx - 10, 990)
            ctx.line_to(bx, 960)
            ctx.line_to(bx + 10, 990)
            ctx.close_path()
            rgba(ctx, hexc("#2A3040"))
            ctx.fill()
        _ = x0
    for xa, xb in ((-400, 250), (830, W + 400)):                              # boundary walls
        ctx.rectangle(xa, 900, xb - xa, 600)
        rgba(ctx, hexc("#F0DCB4"))
        ctx.fill()
        for k in range(6):
            line(ctx, [(xa, 980 + 90 * k), (xb, 980 + 90 * k)], hexc("#C8A878"), 2, 0.6)
        ctx.rectangle(xa, 884, xb - xa, 30)
        rgba(ctx, hexc("#A0402A"))
        ctx.fill()
    for px in (190, 830):                                                     # pillars + arch beam
        form(ctx, [(px, 640), (px + 60, 640), (px + 60, 1500), (px, 1500)], hexc("#FFF0D0"), hexc("#B89A70"), (px, 0), (px + 60, 0), k=0.0, w=1.4)
    form(ctx, [(170, 600), (910, 600), (910, 680), (170, 680)], hexc("#C0503A"), hexc("#6A1E14"), (0, 600), (0, 680), k=0.0, w=1.4)
    line(ctx, [(180, 640), (900, 640)], hexc("#F2C04A"), 4)
    ghadi(ctx, 540, 600, 84, mins)
    if aura > 0:
        glow(ctx, 900, 1000, 420, hexc("#FFD27A"), 0.5 * aura)
    g = cairo.LinearGradient(0, 1500, 0, 2300)                                # compound floor
    g.add_color_stop_rgb(0, *hexc("#C8B8A0")[:3])
    g.add_color_stop_rgb(1, *hexc("#7A6A54")[:3])
    ctx.rectangle(-400, 1500, W + 800, 900)
    ctx.set_source(g)
    ctx.fill()
    for k in range(-6, 8):
        line(ctx, [(540 + 90 * k, 1500), (540 + 260 * k, 2300)], hexc("#6A5A44"), 2, 0.4)
    for k in range(5):
        line(ctx, [(-400, 1560 + 90 * k * (1 + 0.4 * k)), (W + 400, 1560 + 90 * k * (1 + 0.4 * k))], hexc("#6A5A44"), 2, 0.4)


def runner(ctx, x, y, s, t, mood="firm", lean=0.08, look=(0, 0)):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(lean)
    soft(ctx, 0, 0, 200 * s, 26 * s, (0, 0, 0), 0.5)
    p.ankit(ctx, 0, 0, s, t * 1.6, pose="carry", mood=mood, walk=1.6, look=look)
    ctx.restore()


def hook_wide(ctx, t):
    """Payoff glimpse: Ankit squeezes through the closing gate under the 7:59 clock, the baba pushing the gate."""
    ctx.save()
    camera(ctx, 1.12, 540, 1150)
    gate_world(ctx, t, close=0.84, mins=59, aura=0.6)
    baba(ctx, 900, 1640, 0.92, t, mood="calm", push=1.0, shadow=0.6, look=(-0.5, 0))
    runner(ctx, 520, 1760, 1.12, t, mood="shock", lean=0.05, look=(0, -0.2))
    ctx.restore()
    for k in range(10):                                                       # speed streaks
        y = 900 + 90 * k
        line(ctx, [(60 + 40 * rnd(k, 3), y), (220 + 40 * rnd(k, 3), y)], (1, 1, 1), 3, 0.35)
        line(ctx, [(860 - 40 * rnd(k, 4), y + 30), (1020 - 40 * rnd(k, 4), y + 30)], (1, 1, 1), 3, 0.35)


class Neend(Cued):
    def beats(self, d):
        return {"c": max(1.2, self.cue("SONE", d * 0.45) - 0.05)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["c"], "alarm")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, ease_in_out(clamp(t / c))), 540, 1100)
            hook_wide(ctx, t)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            ctx.save()
            camera(ctx, lerp(1.9, 2.15, u), 190, 820, 540, 820)
            bedroom_top(ctx, t, lid=1.0, mood="calm", ring=1.0)
            ctx.restore()
        hook_text(ctx, t, "KRISHNA NE ANKIT KO", "SONE KYUN NAHI DIYA?", hold=2.6, fade=0.3, y=196)
        _film_grain(ctx, t)


def big_phone(ctx, x, y, s, t, ring=1.0, peacock=0.0):
    ctx.save()
    ctx.translate(x + 5 * math.sin(t * 55) * ring * (1 - peacock), y)
    ctx.scale(s, s)
    glow(ctx, 0, 0, 420, hexc("#FFD27A"), 0.9 * peacock)
    rrect(ctx, -150, -290, 300, 580, 40)
    rgba(ctx, hexc("#14161E"))
    ctx.fill()
    rrect(ctx, -136, -274, 272, 548, 30)
    g = cairo.LinearGradient(0, -274, 0, 274)
    g.add_color_stop_rgb(0, *m.mix(hexc("#2A3A6A"), hexc("#FFF0C0"), peacock)[:3])
    g.add_color_stop_rgb(1, *m.mix(hexc("#0E1228"), hexc("#FFB84A"), peacock)[:3])
    ctx.set_source(g)
    ctx.fill()
    on = 1 - peacock
    if on > 0:
        text(ctx, "6:00", 0, -120, 120, (1, 1, 1), font=CAPTION_FONT, bold=False, a=on)
        text(ctx, "ALARM", 0, -30, 34, hexc("#C8D4F0"), font=CAPTION_FONT, bold=False, a=on)
        rrect(ctx, -110, 120, 220, 80, 40)
        rgba(ctx, hexc("#3A4A7A"), on)
        ctx.fill()
        text(ctx, "SNOOZE", 0, 160, 40, (1, 1, 1), font=CAPTION_FONT, bold=False, a=on)
    if peacock > 0:
        rays(ctx, 0, -20, t, 0.6 * peacock, n=18, r=500)
        mor_pankh(ctx, 0, 60, 2.3 * ease_out_back(clamp(peacock)), 0.08 * math.sin(t * 3))
    ctx.restore()


class Alarm(Cued):
    HARD_CUT = True

    def beats(self, d):
        a = max(1.2, self.cue("TO PHONE", d * 0.5) - 0.1)
        mo = max(a + 0.5, self.cue("MOR", d * 0.72) - 0.05)
        return {"a": a, "m": mo, "e": max(mo + 0.6, d - 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "alarm"), (b["a"], "tick"), (b["m"], "shimmer"), (b["m"] + 0.05, "ghanti"), (b["e"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["a"]:
            u = ease_in_out(clamp(t / b["a"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, u), 420, 820)
            bedroom_top(ctx, t, reach=ease_in_out(clamp(t / b["a"] * 1.2)), lid=1.0, mood="sad", ring=1.0)
            ctx.restore()
        elif t < b["e"]:
            pk = clamp((t - b["m"]) / 0.35)
            ctx.save()
            camera(ctx, 2.0, 340, 600, 540, 700)
            bedroom_top(ctx, t, lid=1.0, ring=1.0 - pk, peacock=pk)
            ctx.restore()
            shade(ctx, "#05060E", 0.55)
            big_phone(ctx, 540, 760, 1.15, t, 1 - pk, pk)
            press = ease_in_out(clamp((t - b["a"]) / max(0.3, b["m"] - b["a"])))
            back = ease_in_out(clamp((t - b["m"]) / 0.4))
            ty = lerp(1500, 960, press) + 260 * back                          # his thumb comes for SNOOZE, then jerks back
            tube(ctx, [(820, 2100), (720, 1500 + 0.3 * (ty - 960)), (600, ty)], [120, 96, 44], p.ANKIT_SKIN, 22, 2)
            soft(ctx, 596, ty - 30, 30, 22, hexc("#FFE0D0"), 0.6)
            if pk > 0:
                sparkle_burst(ctx, 540, 800, clamp((t - b["m"]) / 0.6), n=16, r=320)
            flash(ctx, t, b["m"], "#FFF4C0", 0.7, 0.3)
        else:
            u = ease_in_out(clamp((t - b["e"]) / (d - b["e"])))
            ctx.save()
            camera(ctx, lerp(2.4, 2.6, u), 170, 900, 540, 760)
            bedroom_top(ctx, t, lid=0.0, mood="shock", ring=0.0, peacock=1.0, dark=0.2)
            ctx.restore()
            glow(ctx, 540, 500, 600, hexc("#FFD27A"), 0.35)
            flash(ctx, t, b["e"], "#FFFFFF", 0.4, 0.2)
        _film_grain(ctx, t)


class Bhaga(Cued):
    HARD_CUT = True

    def beats(self, d):
        return {"g": max(1.2, self.cue("GATE", d * 0.4) - 0.05), "p": max(1.8, self.cue("PEHLE", d * 0.7))}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["g"], "tick"), (b["p"] + 0.4, "thud"), (b["p"] + 0.5, "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["g"]:
            u = clamp(t / b["g"])
            ctx.save()
            camera(ctx, lerp(1.05, 1.15, u), 540, 1200)
            street(ctx, t, shift=t * 420)
            g = cairo.LinearGradient(0, 1500, 0, 2300)
            g.add_color_stop_rgb(0, *hexc("#7A7A82")[:3])
            g.add_color_stop_rgb(1, *hexc("#3A3A44")[:3])
            ctx.rectangle(-400, 1500, W + 800, 900)
            ctx.set_source(g)
            ctx.fill()
            for k in range(6):                                                # road dashes rushing past
                x = 1300 - ((t * 900 + 300 * k) % 1800)
                ctx.rectangle(x, 1660, 160, 18)
                rgba(ctx, hexc("#F4F4F4"), 0.85)
                ctx.fill()
            ctx.restore()
            m.krishna(ctx, 540, 1180, 0.95, t, pose="bless", a=0.38, look=0.0)  # golden form above the road
            glow(ctx, 540, 520, 380, hexc("#FFD27A"), 0.4)
            runner(ctx, 520, 1780, 1.12, t, mood="firm", lean=0.10)
            for k in range(8):
                y = 1000 + 100 * k
                line(ctx, [(40 + 60 * rnd(k, 2), y), (240 + 60 * rnd(k, 2), y)], (1, 1, 1), 3, 0.4)
        else:
            u = clamp((t - b["g"]) / (d - b["g"]))
            close = lerp(0.55, 1.0, ease_in_out(clamp((t - b["g"]) / max(0.6, b["p"] - b["g"] + 0.4))))
            through = ease_in_out(clamp((t - b["g"]) / max(0.5, b["p"] - b["g"] + 0.2)))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 1200)
            gate_world(ctx, t, close=close, mins=59 if t < b["p"] + 0.3 else 60, late=clamp((t - b["p"]) / 0.6), aura=0.5)
            baba(ctx, 900, 1640, 0.92, t, mood="calm", push=1.0, shadow=0.6, look=(-0.5, 0))
            runner(ctx, 520, lerp(1560, 1800, through), lerp(0.72, 1.15, through), t, mood="shock" if through < 1 else "joy", lean=0.05 * (1 - through))
            ctx.restore()
            flash(ctx, t, b["p"] + 0.4, "#FFF6D0", 0.45, 0.3)
        _film_grain(ctx, t)


class Baba(Cued):
    def beats(self, d):
        return {"a": max(1.2, self.cue("AALAS", d * 0.4) - 0.05), "s": max(1.6, self.cue("POORA", d * 0.7))}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "soft_thud"), (b["a"], "tick"), (b["s"], "tock")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["a"]:
            u = ease_in_out(clamp(t / b["a"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 560, 1200)
            gate_world(ctx, t, close=1.0, mins=60, late=1.0, aura=0.4)
            p.ankit(ctx, 300, 1800, 1.08, t, pose="namaste" if t > 0.5 else "carry", mood="hope", look=(0.7, -0.3))
            baba(ctx, 790, 1790, 1.08, t, mood="calm", talk=True, hand=ease_in_out(clamp(t / 0.8)), shadow=0.3, look=(-0.6, 0.1))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["a"]) / (d - b["a"])))
            ctx.save()
            camera(ctx, lerp(2.0, 2.2, u), 760, 960, 600, 760)
            gate_world(ctx, t, close=1.0, mins=60, late=1.0, aura=0.5)
            baba(ctx, 790, 1790, 1.08, t, mood="calm", talk=True, hand=1.0, shadow=0.2, look=(-0.4, 0.1))
            ctx.restore()
            if t > b["s"]:                                                    # "poora saal": the late ones hang their heads
                shade(ctx, "#0A0A20", 0.15 * clamp((t - b["s"]) / 0.4))
        _film_grain(ctx, t)


class Mudkar(Cued):
    HARD_CUT = True

    def beats(self, d):
        bj = max(1.2, self.cue("TO BABA", d * 0.4) - 0.05)
        return {"b": bj, "k": max(bj + 0.4, self.cue("KRISHNA", d * 0.7) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["b"], "shimmer"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["b"]:
            u = ease_in_out(clamp(t / b["b"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, u), 540, 1100)
            gate_world(ctx, t, close=1.0, mins=60, late=0.0, aura=0.8 + 0.4 * u)
            baba(ctx, 880, 1560, 0.72, t, mood="smile", shadow=0.6, a=1 - 0.3 * u)
            ctx.restore()
            p.ankit(ctx, 600, 2380, 2.1, t, mood="shock", look=(lerp(-0.2, 0.9, u), -0.1))
        else:
            k = b["k"]
            rev = ease_in_out(clamp((t - b["b"]) / max(0.4, k - b["b"])))
            u = ease_in_out(clamp((t - k) / max(0.3, d - k)))
            ctx.save()
            camera(ctx, lerp(1.05, 1.2, u), 720, 1150)
            gate_world(ctx, t, close=1.0, mins=60, late=0.0, aura=1.0)
            rays(ctx, 760, 900, t, 0.7 * rev)
            if t < k:
                baba(ctx, 780, 1700, 1.0, t, mood="smile", shadow=0.4, a=1 - 0.5 * rev)
                m.silhouette(ctx, lambda: baba(ctx, 780, 1700, 1.0, t), hexc("#FFE08A"), None)
                glow(ctx, 780, 1100, 500, hexc("#FFF0B0"), 0.8 * rev)
            else:
                fallen_shawl(ctx, 780, 1720, 0.9)
                chakra(ctx, 920, 760, 46, t)
                m.krishna(ctx, 780, 1700, 1.05, t, pose="flute", a=clamp((t - k) / 0.3 + 0.3))
            ctx.restore()
            p.ankit(ctx, 230, 1900, 1.1, t, pose="namaste", mood="bhav" if t > k else "shock", look=(0.8, -0.4), tear=clamp((t - k) / 1.2))
            if t > k:
                petals_gold(ctx, t)
            flash(ctx, t, k, "#FFF6D0", 0.7, 0.35)
        sparks(ctx, t, 20, GOLD_L, a=0.8)
        _film_grain(ctx, t)


class Kal(Cued):
    def events(self, d):
        return [(0.1, "ghanti"), (0.7, "shimmer")]

    def draw(self, ctx, t, d):
        u = clamp(t / d)
        ctx.save()
        camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 560, 1100)
        p.room(ctx, t, 0.2, 0.0, altar=1.0)
        rays(ctx, 800, 560, t, 0.4)
        m.krishna(ctx, 800, 1500, 0.95, t, pose="bless", a=0.3, look=-0.3)
        soft(ctx, 640, 1700, 220, 30, (0, 0, 0), 0.5)
        p.maa(ctx, 660, 1700, 1.05, t, pose="stand", mood="smile", joints=((-150, -640), (-235, -585), (118, -566), (40, -530)))
        p.ankit(ctx, 360, 1720, 1.0, t, pose="namaste", mood="smile", down=1.0, look=(0.6, -0.4))
        ctx.restore()
        sparks(ctx, t, 22, GOLD_L)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0)
            hook_text(ctx, 0.0, "KRISHNA NE ANKIT KO", "SONE KYUN NAHI DIYA?", y=196)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Neend, Alarm, Bhaga, Baba, Mudkar, Kal]
SCENE_CLASSES = {"neend": Neend, "alarm": Alarm, "bhaga": Bhaga, "baba": Baba, "mudkar": Mudkar, "kal": Kal}

UPLOAD = {
    "titles": [
        "Krishna Ne Ankit Ko Sone Kyun Nahi Diya? | Geeta Niyam 18 #shorts",
        "Exam Ki Subah Alarm Band Kiya... Phir Krishna Ne | Geeta Niyam 18 #shorts",
        "Gate Wale Baba Asal Mein Kaun The? Krishna | Geeta Niyam 18 #shorts",
    ],
    "title": "Krishna Ne Ankit Ko Sone Kyun Nahi Diya? | Geeta Niyam 18 #shorts",
    "thumb_text": "SONE KYUN NAHI DIYA",
    "queries": ["krishna geeta niyam", "samay ki keemat", "aalas kaise chhode geeta"],
    "description": (
        "Krishna Geeta Niyam 18: Krishna ne Ankit ko sone kyun nahi diya? Pareeksha ki subah Ankit alarm band karne laga, "
        "tabhi phone par mor pankh chamak utha. Wo uthkar bhaga aur gate band hone se ek minut pehle andar pahunch gaya. "
        "Gate wale baba bole: aalas ka ek minut poora saal chheen leta hai. Ankit ne mudkar dekha... to baba ki jagah Krishna muskura rahe the.\n\n"
        "Bhagavad Gita (6.16-6.17) kehti hai: na bahut sona, na bahut jaagna, sahi samay par sona aur uthna hi yog hai.\n\n"
        "Aaj ka niyam: alarm bajte hi pehli baar mein utho. Snooze ka ek minut bhi samay ki asli keemat hai.\n\n"
        "28 Din, 28 Geeta Niyam - Day 18. Kalpanik prerak katha: Ankit aur gate wale baba kalpanik kirdaar hain."
    ),
    "tags": ["geeta niyam", "krishna", "28 din 28 geeta niyam", "samay ki keemat", "aalas", "snooze habit", "exam motivation",
             "bhagavad gita 6.16", "geeta gyan", "divya rahasya"],
    "hashtags": ["#Shorts", "#GeetaGyan", "#Krishna"],
    "pinned_comment": (
        "Subah alarm bajne par aap kya karte ho: TURANT uth jaate ho, ya 5 MINUT aur? 🙏 Sach likho, "
        "kal subah hum sab milke Krishna ka naam lekar pehli baar mein uthenge!"
    ),
}


def thumbnail(ctx):
    hook_wide(ctx, 0.4)
    hook_text(ctx, 0.0, "KRISHNA NE ANKIT KO", "SONE KYUN NAHI DIYA?", y=196)
    text(ctx, "GEETA NIYAM - DAY 18", 540, 1690, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
