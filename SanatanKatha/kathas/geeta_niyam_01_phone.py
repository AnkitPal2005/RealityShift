"""28 Din, 28 Geeta Niyam - Day 1: subah ke pehle 5 minute phone nahi (~25s, 6 scenes).

  1. din1   - Dawn: Ankit asleep in bed, sun rising, golden Shri Krishna watching over him
  2. phone  - He sits up, grabs the phone off the bed; window runs morning -> night ('din bhar'), hands on head (tanav)
  3. niyam  - He sits up, clock runs five minutes, hand creeps to the phone; Krishna's sign on 'haath' -> pulls back
  4. naam   - Sitting in bed: eyes closed, namaste, three golden pulses, altar diya blazes on "dhanyavad"
  5. shant  - Terrace sunrise, calm Ankit beside smiling Shri Krishna (payoff)
  6. cta    - Krishna darshan with Ankit in namaste, loops into scene 1
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_out_back, ease_in_out
import core.devta as dv
from core.devta import ell, group  # noqa: F401

from kathas.daadi_morpankh import FEET, GOLDEN, home_altar, room_bg
from kathas.eklavya_krishna import sparkle_burst as _sparkle


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)
from longform.mahabharat_3_shrap import _adult_head, _anat_arm, _anat_leg, _grad_poly, adult_krishna

TOPIC = "28 DIN 28 GEETA NIYAM DAY 1 SUBAH PEHLE 5 MINUTE PHONE NAHI"
OUTPUTS = {"edge": "geeta_niyam_01_phone_short.mp4", "files": "geeta_niyam_01_phone_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 84
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

GOLD_A = hexc("#FFD54F")
SAFF = hexc("#FF9933")
SKIN_M = hexc("#CE966C")
SHIRT_M = hexc("#355C8A")
SHIRT_D = hexc("#233E5E")
PANT_M = hexc("#242B3B")
HAIR_M = hexc("#1B1412")
PHONE_BLUE = hexc("#9AD0FF")
MAN_Y = FEET + 90
MAN_S = 0.86

SOURCES = [
    "Bhagavad Gita 6.16-6.17 (yukta-ahara-viharasya: balance in sleep, waking and daily activity).",
    "Bhagavad Gita 6.26 (bring the wandering mind back again and again) - simple morning practice.",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday hero).",
]

SPEC = [
    {
        "key": "din1",
        "text": "",
        "visual": "Sunrise room: Ankit calm in namaste, golden translucent Shri Krishna beside him, home altar diya",
        "vo": [
            ("build", [("अट्ठाईस दिन अट्ठाईस गीता नियम का", "28 DIN 28 GEETA NIYAM KA"),
                       ("आज पहला दिन है।", "AAJ PEHLA DIN HAI.")], 0.04),
        ],
    },
    {
        "key": "phone",
        "text": "",
        "visual": "Dark dawn: Ankit stares at the glowing phone, notification bubbles swarm, then hands on head",
        "vo": [
            ("tell", [("अंकित उठते ही फोन देखता है", "ANKIT UTHTE HI PHONE DEKHTA HAI"),
                      ("तो दिन भर तनाव में रहता है।", "TO DIN BHAR TANAV MEIN REHTA HAI.")], 0.04),
        ],
    },
    {
        "key": "niyam",
        "text": "",
        "visual": "Krishna points; Ankit puts the phone face-down on the side table; wall clock runs five minutes",
        "vo": [
            ("tell", [("आज का नियम है कि", "AAJ KA NIYAM HAI KI"),
                      ("उठते ही पांच मिनट", "UTHTE HI 5 MINUTE"),
                      ("फोन को हाथ न लगाएं।", "PHONE KO HAATH NA LAGAYEIN.")], 0.04),
        ],
    },
    {
        "key": "naam",
        "text": "",
        "visual": "Close-up at home altar: Ankit eyes closed in namaste, three golden pulses, diya blazes",
        "vo": [
            ("awe", [("आंखें बंद करके", "AANKHEIN BAND KARKE"),
                     ("तीन बार श्री कृष्ण का नाम लें", "3 BAAR SHRI KRISHNA KA NAAM LEIN"),
                     ("और धन्यवाद दें।", "AUR DHANYAVAD DEIN.")], 0.04),
        ],
    },
    {
        "key": "shant",
        "text": "",
        "visual": "Terrace sunrise: calm smiling Ankit beside Shri Krishna, sun bursts up on 'shant'",
        "vo": [
            ("awe", [("अंकित ने आज यही किया", "ANKIT NE AAJ YAHI KIYA"),
                     ("तो उसकी सुबह पहली बार शांत रही।", "TO USKI SUBAH PEHLI BAAR SHANT RAHI.")], 0.04),
        ],
    },
    {
        "key": "cta",
        "text": "",
        "visual": "Shri Krishna smiling Abhaya darshan, Ankit in namaste; seamless loop",
        "vo": [
            ("punch", [("आप भी साथ हैं तो", "AAP BHI SAATH HAIN TO"),
                       ("कमेंट में राधे राधे लिखकर", "COMMENT MEIN RADHE RADHE LIKHKAR"),
                       ("हाजिरी लगाएं।", "HAAJIRI LAGAYEIN.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "28": GOLD_A, "GEETA": GOLD_A, "NIYAM": GOLD_A, "PEHLA": SAFF,
    "PHONE": PHONE_BLUE, "TANAV": hexc("#FF8A80"), "5": GOLD_A, "MINUTE": GOLD_A,
    "KRISHNA": hexc("#82C4FF"), "DHANYAVAD": GOLD_A, "SHANT": hexc("#69F0AE"), "RADHE": GOLD_A,
})


# =============================================================================
# Ankit (7-head realistic rig, same look as the series intro) with new poses
# =============================================================================
def _closed_eyes(ctx):
    for side in (-1, 1):
        ex, ey = side * 18, -808
        ell(ctx, ex, ey, 13, 7)
        rgba(ctx, SKIN_M)
        ctx.fill()
        line(ctx, [(ex - 11, ey - 1), (ex, ey + 3), (ex + 11, ey - 1)], HAIR_M, 2.6)


def _phone_local(ctx, x, y, ang, lit=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    rrect(ctx, -24, -44, 48, 88, 8)
    rgba(ctx, hexc("#1A1A22"))
    ctx.fill()
    rrect(ctx, -19, -37, 38, 72, 4)
    rgba(ctx, PHONE_BLUE, 0.25 + 0.75 * lit)
    ctx.fill()
    ctx.restore()


def ankit(ctx, x, y, s, t, pose="stand", mood="calm", eyes_closed=False, flip=False, a=1.0, legs=True, reach=0.0):
    """Ankit: realistic modern adult man. Poses: stand, namaste, stressed, phone, place, reach (towards the bed)."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        breathe = 3 * math.sin(t * 2.2)
        for sx in ((-32, 32) if legs else ()):
            _anat_leg(ctx, sx, -430, sx + (3 if sx > 0 else -3), -230, sx + (4 if sx > 0 else -4), -14, SKIN_M, PANT_M)
        _grad_poly(ctx, [(-86, -700 + breathe), (-36, -724 + breathe), (36, -724 + breathe), (86, -700 + breathe),
                         (60, -435), (-60, -435)], SHIRT_M, SHIRT_D, -50, -720, 60, -435, k=0.1)
        line(ctx, [(-22, -724), (0, -692), (22, -724)], hexc("#5B88BD"), 4)
        Ls, Rs = (-86, -688), (86, -688)
        if pose == "stressed":
            _anat_arm(ctx, *Ls, -124, -748, -54, -818, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 124, -748, 54, -818, SKIN_M, sleeve_col=SHIRT_M)
        elif pose == "namaste":
            _anat_arm(ctx, *Ls, -108, -580, -14, -645, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 108, -580, 14, -645, SKIN_M, sleeve_col=SHIRT_M)
        elif pose == "phone":
            _anat_arm(ctx, *Ls, -114, -565, -98, -455, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 138, -590, 92, -720, SKIN_M, sleeve_col=SHIRT_M)
        elif pose == "reach":
            k = ease_in_out(clamp(reach))
            _anat_arm(ctx, *Ls, -114, -565, -98, -455, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, lerp(114, 196, k), lerp(-565, -585, k), lerp(98, 236, k), lerp(-455, -480, k),
                      SKIN_M, sleeve_col=SHIRT_M)
        elif pose == "place":
            _anat_arm(ctx, *Ls, -114, -565, -98, -455, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 178, -540, 250, -330, SKIN_M, sleeve_col=SHIRT_M)
        else:
            _anat_arm(ctx, *Ls, -114, -565, -98, -455, SKIN_M, sleeve_col=SHIRT_M)
            _anat_arm(ctx, *Rs, 114, -565, 98, -455, SKIN_M, sleeve_col=SHIRT_M)
        _adult_head(ctx, t, SKIN_M, HAIR_M, mood=mood)
        if eyes_closed:
            _closed_eyes(ctx)
        if pose == "phone":
            glow(ctx, 20, -800, 130, PHONE_BLUE, 0.35)          # blue screen light on the face
            _phone_local(ctx, 92, -770, -0.25)
        ctx.restore()

    group(ctx, a, draw)


def krishna_a(ctx, x, y, s, t, pose="bless", flip=False, a=1.0, clip_y=None):
    """adult_krishna with opacity (golden translucent presence); clip_y hides him below a line (behind the bed)."""
    if a <= 0:
        return
    if clip_y is not None:
        ctx.save()
        ctx.rectangle(-200, -200, W + 400, clip_y + 200)
        ctx.clip()
        krishna_a(ctx, x, y, s, t, pose=pose, flip=flip, a=a)
        ctx.restore()
        return
    if a >= 0.999:
        adult_krishna(ctx, x, y, s, t, pose=pose, flip=flip)
        return
    ctx.push_group()
    adult_krishna(ctx, x, y, s, t, pose=pose, flip=flip)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


# =============================================================================
# Props and backgrounds
# =============================================================================
def notif(ctx, x, y, u):
    """A notification bubble popping in (red dot app badge, no text)."""
    if u <= 0:
        return
    k = ease_out_back(clamp(u))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    rrect(ctx, -58, -30, 116, 60, 16)
    rgba(ctx, hexc("#F2F4F8"), 0.92)
    ctx.fill()
    rrect(ctx, -46, -16, 32, 32, 8)
    rgba(ctx, hexc("#4A7BD0"))
    ctx.fill()
    for k2 in range(2):
        line(ctx, [(-4, -8 + 16 * k2), (40 - 14 * k2, -8 + 16 * k2)], hexc("#9AA3B2"), 6)
    circle(ctx, 54, -26, 13, hexc("#E53935"))
    ctx.restore()


def side_table(ctx, x, y):
    rrect(ctx, x - 90, y, 180, 22, 5)
    rgba(ctx, hexc("#6B4428"))
    ctx.fill()
    for lx in (x - 72, x + 66):
        ctx.rectangle(lx, y + 20, 10, 170)
        rgba(ctx, hexc("#4E2F1A"))
        ctx.fill()


def wall_clock(ctx, x, y, t, spin=0.0):
    circle(ctx, x, y, 58, hexc("#5A3A22"))
    circle(ctx, x, y, 48, hexc("#F4F0E6"))
    for i in range(12):
        ang = i * math.tau / 12
        line(ctx, [(x + 40 * math.sin(ang), y - 40 * math.cos(ang)),
                   (x + 45 * math.sin(ang), y - 45 * math.cos(ang))], hexc("#2A1A10"), 3)
    if spin > 0:                                              # five minutes, highlighted
        ctx.move_to(x, y)
        ctx.arc(x, y, 38, -math.pi / 2, -math.pi / 2 + spin * math.tau / 12)
        ctx.close_path()
        rgba(ctx, GOLD_A, 0.55)
        ctx.fill()
    ma = spin * math.tau / 12
    line(ctx, [(x, y), (x + 34 * math.sin(ma), y - 34 * math.cos(ma))], hexc("#2A1A10"), 4)
    line(ctx, [(x, y), (x + 20, y - 8)], hexc("#2A1A10"), 6)
    circle(ctx, x, y, 5, hexc("#2A1A10"))


def dawn_wash(ctx, u, c=hexc("#FFB868"), a=0.35):
    if u <= 0:
        return
    rgba(ctx, c, a * u)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()


def terrace_bg(ctx, t, sun_u):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for at, c in ((0.0, "#2E4A7A"), (0.35, "#6E86B8"), (0.7, "#F4A76A"), (1.0, "#FFD59A")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, GROUND + 80)
    ctx.fill()
    sy = lerp(980, 760, ease_in_out(sun_u))
    glow(ctx, 540, sy, 420, hexc("#FFE0A0"), 0.55 + 0.25 * sun_u)
    dv.sun_disc(ctx, 540, sy, 70, t, a=0.95, rays=14)
    for layer, (base, col, amp) in enumerate(((880, "#8A6E8E", 40), (930, "#6A5476", 30), (990, "#4A3A58", 22))):
        ctx.move_to(-80, H)
        for k in range(0, 1241, 40):
            xx = k - 80
            ctx.line_to(xx, base - amp * (0.5 + 0.5 * math.sin(xx / (150 + 60 * layer) + layer)))
        ctx.line_to(W + 80, H)
        ctx.close_path()
        rgba(ctx, hexc(col))
        ctx.fill()
    for i in range(9):                                       # city roofs
        bw = 130
        bh = 50 + 80 * rnd(i, 4)
        ctx.rectangle(-80 + i * bw, 1040 - bh, bw - 10, bh + 40)
        rgba(ctx, hexc("#3A2C44"))
        ctx.fill()
    for i in range(5):                                       # birds
        bx = (180 + i * 150 + t * 40) % (W + 100) - 50
        by = 420 + 40 * rnd(i, 2) + 8 * math.sin(t * 3 + i)
        wing = 10 * math.sin(t * 9 + i)
        line(ctx, [(bx - 16, by - wing), (bx, by), (bx + 16, by - wing)], hexc("#3A2C44"), 3)
    ctx.rectangle(-80, GROUND - 40, W + 160, H)              # terrace floor
    rgba(ctx, hexc("#8C6E58"))
    ctx.fill()
    ctx.rectangle(-80, 1060, W + 160, 90)                   # parapet wall
    rgba(ctx, hexc("#B89478"))
    ctx.fill()
    line(ctx, [(-80, 1060), (W + 80, 1060)], hexc("#D8B898"), 8)


def tulsi_pot(ctx, x, y, t):
    rrect(ctx, x - 50, y - 90, 100, 90, 10)
    rgba(ctx, hexc("#B5542E"))
    ctx.fill()
    rrect(ctx, x - 58, y - 100, 116, 18, 6)
    rgba(ctx, hexc("#C8663A"))
    ctx.fill()
    for i in range(9):
        ang = -math.pi / 2 + (i - 4) * 0.22 + 0.04 * math.sin(t * 2 + i)
        ln = 70 + 30 * rnd(i, 3)
        ex, ey = x + ln * math.cos(ang), y - 100 + ln * math.sin(ang)
        line(ctx, [(x, y - 100), (ex, ey)], hexc("#2E7D32"), 4)
        ell(ctx, ex, ey, 9, 6)
        rgba(ctx, hexc("#43A047"))
        ctx.fill()
    dv.diya(ctx, x + 80, y - 6, 0.4, t)


# =============================================================================
# Bedroom: Ankit sleeps, sits up, phone on the blanket (side view bed)
# =============================================================================
BED_X0, BED_X1, MATT_Y = 90, 1010, 1000
PIVOT_X = 600
BED_S = 0.72
PHONE_BED = (775, 966)


def window_sky(ctx, p):
    """Re-tint the room_bg window (150,330,300x340) for time of day p: 0 dawn .. 0.33 noon .. 0.66 evening .. 1 night."""
    stops = [(0.0, "#FFD9A0", "#7FB8E8"), (0.33, "#BFE3FF", "#6FA8E0"), (0.66, "#FF9E5E", "#8A4A7A"),
             (1.0, "#1A1838", "#0E1230")]
    top, bot = hexc("#7FB8E8"), hexc("#FFD9A0")
    for (p0, b0, t0), (p1, b1, t1) in zip(stops, stops[1:]):
        if p0 <= p <= p1:
            u = (p - p0) / (p1 - p0)
            top = tuple(lerp(c0, c1, u) for c0, c1 in zip(hexc(t0), hexc(t1)))
            bot = tuple(lerp(c0, c1, u) for c0, c1 in zip(hexc(b0), hexc(b1)))
            break
    g = cairo.LinearGradient(0, 330, 0, 670)
    g.add_color_stop_rgb(0, *top)
    g.add_color_stop_rgb(1, *bot)
    ctx.set_source(g)
    ctx.rectangle(150, 330, 300, 340)
    ctx.fill()
    if p < 0.72:
        q = clamp(p / 0.7)
        circle(ctx, lerp(200, 420, q), 600 - 220 * math.sin(math.pi * q), 30, hexc("#FFE08A"))
    else:
        circle(ctx, 400, 400, 24, hexc("#F4EFD8"), clamp((p - 0.72) / 0.2))
    for i in range(6):                                       # skyline silhouettes
        bh = 50 + 70 * rnd(i, 7)
        ctx.rectangle(150 + i * 50, 670 - bh, 44, bh)
    rgba(ctx, hexc("#2A2438") if p > 0.6 else hexc("#6A7A8A"))
    ctx.fill()
    line(ctx, [(300, 330), (300, 670)], hexc("#5A3A22"), 10)
    line(ctx, [(150, 500), (450, 500)], hexc("#5A3A22"), 10)


def bed_back(ctx):
    rrect(ctx, BED_X0 - 10, 790, 70, 360, 14)                # headboard
    rgba(ctx, hexc("#6B3E22"))
    ctx.fill()
    rrect(ctx, BED_X0, MATT_Y, BED_X1 - BED_X0, 64, 12)       # mattress
    rgba(ctx, hexc("#E8E2D6"))
    ctx.fill()
    rrect(ctx, BED_X0, MATT_Y + 60, BED_X1 - BED_X0, 34, 6)  # frame
    rgba(ctx, hexc("#7A4A2A"))
    ctx.fill()
    ctx.rectangle(BED_X0, MATT_Y + 90, BED_X1 - BED_X0, GROUND - 28 - MATT_Y - 90)   # solid base (box bed)
    rgba(ctx, hexc("#5A3420"))
    ctx.fill()
    for k in range(1, 4):
        line(ctx, [(BED_X0 + k * (BED_X1 - BED_X0) / 4, MATT_Y + 98), (BED_X0 + k * (BED_X1 - BED_X0) / 4, GROUND - 34)],
             hexc("#43261A"), 3)
    rrect(ctx, 150, 930, 200, 72, 30)                        # pillow
    rgba(ctx, hexc("#C8D4E8"))
    ctx.fill()


def blanket(ctx, wake):
    x0 = lerp(430, 520, wake)
    top = lerp(888, 968, wake)
    ctx.move_to(x0 - 30, MATT_Y + 64)
    ctx.curve_to(x0 - 40, top + 40, x0 - 10, top, x0 + 60, top)
    ctx.curve_to(x0 + 260, top - 10, 900, top + 10, BED_X1 + 6, top + 34)
    ctx.line_to(BED_X1 + 6, MATT_Y + 70)
    ctx.close_path()
    g = cairo.LinearGradient(0, top, 0, MATT_Y + 70)
    g.add_color_stop_rgb(0, *hexc("#C0563A"))
    g.add_color_stop_rgb(1, *hexc("#8A3424"))
    ctx.set_source(g)
    ctx.fill()
    for k in range(4):                                       # quilt lines
        xx = x0 + 90 + 110 * k
        line(ctx, [(xx, top + 6), (xx - 12, MATT_Y + 60)], hexc("#E0805E"), 3, 0.5)


def ankit_bed(ctx, t, wake, pose="stand", eyes_closed=None, mood="calm", reach=0.0, shake=0.0):
    """Ankit in bed. wake 0 = lying asleep (head on the pillow), 1 = sitting up. Blanket drawn on top."""
    w = ease_in_out(clamp(wake))
    rot = lerp(-math.pi / 2, 0.0, w)
    py = lerp(945, MATT_Y, w)
    if eyes_closed is None:
        eyes_closed = w < 0.5
    ctx.save()
    ctx.translate(PIVOT_X + shake, py)
    ctx.rotate(rot)
    ankit(ctx, 0, 430 * BED_S, BED_S, t, pose=pose, mood=mood, eyes_closed=eyes_closed, legs=False, reach=reach)
    ctx.restore()
    blanket(ctx, w)
    if w < 0.3:                                              # sleeping "z" breaths (drawn shapes, not text)
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            zx, zy, zs = 330 + 60 * u, 860 - 120 * u, 10 + 8 * u
            line(ctx, [(zx - zs, zy - zs), (zx + zs, zy - zs), (zx - zs, zy + zs), (zx + zs, zy + zs)],
                 hexc("#FFFFFF"), 3, 0.6 * (1 - u) * (1 - w / 0.3))


def bed_phone(ctx, t, lit=1.0, buzz=0.0):
    jx = 3 * math.sin(t * 60) * buzz
    ctx.save()
    ctx.translate(PHONE_BED[0] + jx, PHONE_BED[1])
    ctx.scale(1.0, 0.55)                                     # lying flat on the blanket
    rrect(ctx, -40, -24, 80, 48, 8)
    rgba(ctx, hexc("#1A1A22"))
    ctx.fill()
    rrect(ctx, -33, -18, 66, 36, 4)
    rgba(ctx, PHONE_BLUE, 0.2 + 0.8 * lit)
    ctx.fill()
    ctx.restore()
    if lit > 0:
        glow(ctx, PHONE_BED[0], PHONE_BED[1], 90, PHONE_BLUE, 0.45 * lit)


def cam(ctx, z=1.2, cx=600, cy=900):
    ctx.translate(cx, cy)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def bedroom(ctx, t, day=0.0, night=False):
    room_bg(ctx, t, night=1.0 if night else 0.0)
    window_sky(ctx, day)


# =============================================================================
# Scenes
# =============================================================================
class Din1(Cued):
    """'Aaj pehla din hai' - Day 1 dawn: Ankit asleep, sun comes up, Krishna watching over him."""
    def beats(self, d):
        return {"pehla": self.cue("PEHLA", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "shimmer", 0.5), (b["pehla"], "ghanti", 0.55)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()
        cam(ctx, 1.2 + 0.03 * clamp(t / max(d, 0.1)))
        bedroom(ctx, t, day=lerp(0.0, 0.12, clamp(t / max(d, 0.1))))
        glow(ctx, 300, 500, 380, hexc("#FFE0A0"), 0.25 + 0.25 * clamp((t - b["pehla"]) / 0.6))
        krishna_a(ctx, 860, MAN_Y, MAN_S, t, pose="bless", flip=True, a=0.55 + 0.35 * clamp(t / 1.2), clip_y=MATT_Y + 40)
        bed_back(ctx)
        bed_phone(ctx, t, lit=0.25)
        ankit_bed(ctx, t, 0.0)
        sparkle_burst(ctx, 600, 760, clamp((t - b["pehla"]) / 0.9), n=12, r=200)
        dv.petals(ctx, t, n=12, seed=3, a=0.5)
        ctx.restore()


class Phone(Cued):
    """'Uthte hi phone dekhta hai to din bhar tanav mein rehta hai'."""
    def beats(self, d):
        return {"din": self.cue("DIN BHAR", d * 0.5), "tanav": self.cue("TANAV", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        ev = [(0.05, "beep", 0.35), (0.9, "pop", 0.35), (1.3, "pop", 0.35), (1.7, "pop", 0.35)]
        return ev + [(b["din"], "whoosh", 0.4), (b["tanav"], "soft_thud", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()
        cam(ctx, 1.2 + 0.03 * clamp(t / max(d, 0.1)))
        day = clamp((t - b["din"]) / max(0.4, d - b["din"] - 0.2))          # morning -> night = 'din bhar'
        bedroom(ctx, t, day=lerp(0.05, 1.0, day))
        dawn_wash(ctx, day, hexc("#1A1838"), 0.45)
        home_altar(ctx, 930, 640, t, lit=0.35)                           # Kanha waits on the wall, unnoticed
        bed_back(ctx)
        wake = clamp((t - 0.1) / 0.45)
        has = t >= 0.7                                                   # picks the phone up
        if not has:
            bed_phone(ctx, t, lit=1.0, buzz=1.0)
        stressed = t >= b["tanav"]
        sh = 4 * math.sin(t * 40) if stressed else 0.0
        if stressed:
            pose, reach = "stressed", 0.0
        elif has:
            pose, reach = "phone", 0.0
        else:
            pose, reach = "reach", clamp((t - 0.35) / 0.35)
        ankit_bed(ctx, t, wake, pose=pose, eyes_closed=wake < 0.4, mood="sad" if t > 1.0 else "calm",
                  reach=reach, shake=sh)
        spots = [(250, 760), (900, 430), (180, 290), (860, 770), (560, 300), (330, 560), (760, 560), (980, 300)]
        for i, (nx, ny) in enumerate(spots):
            born = 0.9 + 0.32 * i
            notif(ctx, nx, ny + 6 * math.sin(t * 3 + i), (t - born) / 0.3)
        if stressed:                                                     # red stress vignette
            u = clamp((t - b["tanav"]) / 0.5)
            g = cairo.RadialGradient(600, 780, 300, 600, 780, 1100)
            g.add_color_stop_rgba(0, 0.8, 0.1, 0.1, 0)
            g.add_color_stop_rgba(1, 0.6, 0.05, 0.05, 0.45 * u)
            ctx.set_source(g)
            ctx.rectangle(-80, -80, W + 160, H + 160)
            ctx.fill()
        ctx.restore()


class Niyam(Cued):
    """'Aaj ka niyam hai ki uthte hi paanch minute phone ko haath na lagayein'."""
    def beats(self, d):
        return {"uthte": self.cue("UTHTE", d * 0.25), "minute": self.cue("MINUTE", d * 0.45),
                "phone": self.cue("PHONE", d * 0.65), "haath": self.cue("HAATH", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.15, "shimmer", 0.5), (b["minute"], "tick", 0.5), (b["minute"] + 0.5, "tock", 0.5),
                (b["haath"], "whoosh", 0.4)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()
        cam(ctx, 1.2 + 0.03 * clamp(t / max(d, 0.1)))
        bedroom(ctx, t, day=0.02)
        dawn_wash(ctx, 1.0, hexc("#FFB868"), 0.10)
        wall_clock(ctx, 640, 300, t, spin=5 * clamp((t - b["minute"]) / 1.2))
        stop = t >= b["haath"]
        krishna_a(ctx, 880, MAN_Y, MAN_S, t, pose="command" if stop else "bless", flip=True,
                  a=0.6 + 0.35 * clamp((t - b["haath"]) / 0.3), clip_y=MATT_Y + 40)
        bed_back(ctx)
        bed_phone(ctx, t, lit=1.0, buzz=0.0 if stop else 0.6)
        wake = clamp((t - b["uthte"]) / 0.5)
        if not stop:                                                     # hand creeps towards the phone ...
            reach = clamp((t - b["phone"] + 0.6) / 0.8) * 0.85
            ankit_bed(ctx, t, wake, pose="reach", reach=reach, mood="calm")
        else:                                                            # ... Krishna's sign: hand pulls back
            back = clamp((t - b["haath"]) / 0.35)
            if back < 1:
                ankit_bed(ctx, t, 1.0, pose="reach", reach=0.85 * (1 - back), mood="calm")
            else:
                ankit_bed(ctx, t, 1.0, pose="namaste", mood="calm")
            sparkle_burst(ctx, 720, 900, clamp((t - b["haath"]) / 0.7), n=10, r=120)
        ctx.restore()


class Naam(Cued):
    """'Aankhein band karke teen baar Shri Krishna ka naam lein aur dhanyavad dein' - sitting up in bed."""
    def beats(self, d):
        teen = self.cue("TEEN", d * 0.3)
        return {"teen": teen, "dhanya": self.cue("DHANYAVAD", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(b["teen"] + 0.45 * i, "shimmer", 0.45) for i in range(3)] + [(b["dhanya"], "ghanti", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()                                                   # close-up camera, slow push-in
        z = 1.15 + 0.05 * clamp(t / max(d, 0.1))
        ctx.translate(600, 860)
        ctx.scale(z, z)
        ctx.translate(-600, -860)
        bedroom(ctx, t, day=0.05)
        dawn_wash(ctx, 1.0, hexc("#FFB868"), 0.16)
        ctx.save()
        ctx.translate(890, 720)
        ctx.scale(1.35, 1.35)
        home_altar(ctx, 0, 0, t, lit=1.0)
        ctx.restore()
        blaze = clamp((t - b["dhanya"]) / 0.5)
        if blaze > 0:
            glow(ctx, 890, 600, 260 + 120 * blaze, GOLDEN, 0.55 * blaze)
        bed_back(ctx)
        bed_phone(ctx, t, lit=0.0)
        for i in range(3):                                           # three golden name pulses
            u = clamp((t - b["teen"] - 0.45 * i) / 0.9)
            if 0 < u < 1:
                ctx.arc(600, 760, 80 + 260 * u, 0, math.tau)
                rgba(ctx, GOLD_A, 0.8 * (1 - u))
                ctx.set_line_width(8)
                ctx.stroke()
        ankit_bed(ctx, t, 1.0, pose="namaste", eyes_closed=True, mood="calm")
        ctx.restore()
        if blaze > 0:
            dv.petals(ctx, t, n=18, seed=7, a=blaze)


class Shant(Cued):
    def beats(self, d):
        return {"shant": self.cue("SHANT", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh", 0.35), (b["shant"], "shimmer", 0.65)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["shant"]) / 0.7)
        terrace_bg(ctx, t, 0.3 + 0.7 * u)
        tulsi_pot(ctx, 120, 1180, t)
        adult_krishna(ctx, 770, MAN_Y, MAN_S, t, pose="flute" if t < b["shant"] else "bless", flip=True)
        ankit(ctx, 330, MAN_Y, MAN_S, t, pose="stand" if t < b["shant"] else "namaste", mood="calm")
        sparkle_burst(ctx, 540, 760, u, n=16, r=220)
        dv.petals(ctx, t, n=16, seed=11, a=0.5 + 0.5 * u)


class Cta(Cued):
    def beats(self, d):
        return {"radhe": self.cue("RADHE", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(b["radhe"], "ghanti", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = cairo.RadialGradient(620, 640, 60, 620, 640, 1300)
        for at, c in ((0.0, "#FFE9B0"), (0.35, "#F2A640"), (0.75, "#7A3A2A"), (1.0, "#2A1420")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        for i in range(12):                                         # rotating light rays
            ang = i * math.tau / 12 + t * 0.15
            ctx.move_to(620, 640)
            ctx.arc(620, 640, 1400, ang, ang + 0.12)
            ctx.close_path()
            rgba(ctx, hexc("#FFF2C8"), 0.10)
            ctx.fill()
        ctx.rectangle(-80, GROUND - 30, W + 160, H)
        rgba(ctx, hexc("#5A2E1E"))
        ctx.fill()
        adult_krishna(ctx, 640, MAN_Y, 0.92, t, pose="bless")
        ankit(ctx, 230, MAN_Y, 0.80, t, pose="namaste", mood="calm")
        sparkle_burst(ctx, 640, 520, clamp((t - b["radhe"]) / 1.0), n=14, r=200)
        if t > d - 0.45 and d > 0.6:
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Din1().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENES = [Din1, Phone, Niyam, Naam, Shant, Cta]
SCENE_CLASSES = {"din1": Din1, "phone": Phone, "niyam": Niyam, "naam": Naam, "shant": Shant, "cta": Cta}

UPLOAD = {
    "titles": [
        "Subah Uthte Hi Phone? Geeta Ka Pehla Niyam | 28 Din 28 Geeta Niyam Day 1 #shorts",
        "Day 1: Subah Ke Pehle 5 Minute Phone Nahi | Shri Krishna Ka Niyam #shorts",
        "Aankh Khulte Hi Phone Dekhte Ho? Ye Geeta Niyam Aazmao #shorts #geetagyan",
    ],
    "thumb_text": "DAY 1: SUBAH PHONE NAHI",
    "queries": [
        "subah uthte hi phone dekhna",
        "geeta gyan shorts hindi",
        "krishna motivation morning routine",
    ],
    "description": (
        "28 Din, 28 Geeta Niyam - Day 1. Ankit ki tarah kya aap bhi aankh khulte hi phone uthate ho? "
        "Aaj ka niyam: subah uthte hi 5 minute phone ko haath na lagayein. Aankhein band karke 3 baar "
        "Shri Krishna ka naam lein aur naye din ke liye dhanyavad dein.\n\n"
        "Geeta (6.17) kehti hai - sone, jaagne aur roz ke kaam mein santulan rakhne wale ka dukh mit jaata hai. "
        "Ankit ek kalpanik kirdaar hai, niyam aap aaj se shuru kar sakte ho.\n\n"
        "Aap bhi saath ho to comment mein 'Radhe Radhe' likhkar haajiri lagayein. Kal milte hain Day 2 ke saath.\n\n"
        "#Shorts #GeetaGyan #KrishnaMotivation #DivyaRahasya #RadheRadhe"
    ),
    "tags": [
        "28 din 28 geeta niyam", "geeta gyan", "subah ki aadat", "phone addiction hindi",
        "krishna motivation", "morning routine hindi", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#DivyaRahasya"],
    "pinned_comment": (
        "Day 1 haajiri: kal subah aankh khulte hi 5 minute phone nahi chhuenge - kaun kaun saath hai? "
        "'Radhe Radhe' likhkar haajiri lagao, aur kal batana kitne minute tak phone se door rahe 🙏"
    ),
}


def thumbnail(ctx):
    room_bg(ctx, 0.5, night=0.0)
    glow(ctx, 300, 500, 380, hexc("#FFE0A0"), 0.4)
    ankit(ctx, 320, MAN_Y, 0.88, 0.5, pose="phone", mood="sad")
    for i, (nx, ny) in enumerate(((150, 520), (500, 470), (120, 760))):
        notif(ctx, nx, ny, 1.0)
    def big(s, y, size, c, sw, max_w=1000):
        """Thumbnail line in Impact, shrunk only if it would run past max_w."""
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)                  # dark band so the top words read on any phone
    g.add_color_stop_rgba(0, 0, 0, 0, 0.78)
    g.add_color_stop_rgba(0.75, 0, 0, 0, 0.55)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("SUBAH UTHTE HI", 220, 96, (1.0, 1.0, 1.0), 15)
    big("PHONE?", 375, 200, GOLD_A, 22)
    adult_krishna(ctx, 760, MAN_Y, 0.88, 0.5, pose="bless", flip=True)   # Bhagwan in front of the text

    rrect(ctx, 90, 1210, 900, 290, 36)                       # series badge above Shorts views overlay
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 1", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
