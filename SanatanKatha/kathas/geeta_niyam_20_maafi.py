"""28 Din, 28 Geeta Niyam - Day 20: Maaf Karne Ki Taakat (~24 s, 6 scenes / 12 shots, loop). Slot Mon 21 Dec 5:30 PM.

Day 19 ended with "kal ka geeta niyam, maaf karne ki taakat" - this episode answers it.
Built strictly on the new shaded art standard (AGENTS.md #25 & new_art_standard.md):
  - Figures strictly from core/murti.py + core/parivar.py + core.hastinapur.purush (NO clones).
  - New character: Rohan (Ankit's old friend) with dedicated head_rohan (spiky dark hair, light stubble, casual olive shirt).
  - 3 distinct full-bleed painted worlds (cached + stamp, ground y~1050..H):
      tea_stall_dusk, ankit_room_night, temple_morning.
  - 2 shots per scene (wide s=0.62-0.72 + close-up s=2.1-2.3 at cy + 800*s), slow camera zoom on every shot.
  - Real acting: Ankit turns away -> mor-pankh drops on photo -> REAL embrace in temple_morning -> dark weight lifts.
  - Frame 0 = payoff_picture(), last 0.35 s cross-fades back to payoff_picture() for seamless loop.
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
from core.devta import gem, smooth  # noqa: F401
from core.hastinapur import NAMASTE, purush
from core.kurukshetra import cached, cloud, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_15_sapna import rays
from kathas.geeta_niyam_16_parchi import mor_pankh

TOPIC = "28 DIN 28 GEETA NIYAM DAY 20 MAAF KARNE KI TAAKAT DOST ROOHAN KRISHNA"
OUTPUTS = {"edge": "geeta_niyam_20_maafi_short.mp4", "files": "geeta_niyam_20_maafi_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"
MUSIC_BPM = 70
MUSIC_SEED = 2020
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Bhagavad Gita 16.2-16.3 (akrodha = freedom from anger, kshama = forgiveness are divine qualities that lead to peace).",
    "Bhagavad Gita 12.13 (adveshta sarva-bhutanam maitrah karuna eva cha: free from hatred, friendly and compassionate to all).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit and Rohan are fictional everyday characters).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("gussa", "Payoff glimpse: Ankit & Rohan hugging warmly in sunlit temple courtyard, golden Shri Krishna smiling behind; cut to angry Ankit",
       [("दोस्त के धोखे पर भी,", "DOST KE DHOKE PAR BHI,"), ("कृष्ण ने अंकित से उसे", "KRISHNA NE ANKIT SE USE"), ("माफ क्यों कराया।", "MAAF KYUN KARAAYA.")], "build"),
    _s("dhoka", "Evening tea stall: Rohan extends hand hesitantly, Ankit turns away angrily; close-up of Ankit's hurt angry face",
       [("रोहन ने उसकी गलती", "ROHAN NE USKI GALTI"), ("सबके सामने रखी,", "SABKE SAAMNE RAKHI,"), ("तो अंकित ने", "TO ANKIT NE"), ("रिश्ता तोड़ दिया।", "RISHTA TOD DIYA.")], "low"),
    _s("yaad", "Night room: glowing mor-pankh drifts from home altar onto the old friendship photo; close-up of Ankit's softening eyes",
       [("उस रात मोरपंख गिरा,", "US RAAT MORPANKH GIRA,"), ("तो अंकित को पुरानी", "TO ANKIT KO PURAANI"), ("दोस्ती याद आ गई।", "DOSTI YAAD AA GAYI.")], "awe"),
    _s("maaf", "Morning temple courtyard: Ankit & Rohan step together and hug warmly, golden Krishna behind; close-up of Rohan's grateful smile",
       [("सुबह मंदिर में उसने", "SUBAH MANDIR MEIN USNE"), ("रोहन को गले लगाया,", "ROHAN KO GALE LAGAAYA,"), ("तो दोनों की", "TO DONON KI"), ("आंखें भर आईं।", "AANKHEIN BHAR AAIN.")], "awe"),
    _s("bojh", "Morning temple courtyard: golden rays wash away Ankit's heavy shadow as he exhales with peace; close-up joyful smile",
       [("माफ करते ही अंकित के", "MAAF KARTE HI ANKIT KE"), ("मन का सारा भारी", "MAN KA SAARA BHAARI"), ("बोझ उतर गया।", "BOJH UTAR GAYA.")], "punch"),
    _s("kal", "Golden Shri Krishna blesses with bansuri & soft aura; close-up calm smile; cross-fade loop to Frame 0",
       [("कल का गीता नियम,", "KAL KA GEETA NIYAM,"), ("लालच से कैसे बचें।", "LAALACH SE KAISE BACHEIN.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "ANKIT": hexc("#9AD0FF"), "ROHAN": GOLD_A, "DOST": GOLD_A, "MAAF": hexc("#69F0AE"),
    "KYUN": SAFF, "DHOKE": hexc("#FF8A80"), "RISHTA": hexc("#FF8A80"), "MORPANKH": hexc("#69F0AE"),
    "DOSTI": GOLD_A, "GALE": hexc("#69F0AE"), "AANKHEIN": hexc("#9AD0FF"), "BOJH": hexc("#FF8A80"),
    "LAALACH": GOLD_A, "BACHEIN": hexc("#69F0AE"),
})

FY = FEET + 10


def camera(ctx, z, fx=540, fy=700, sx=540, sy=700):
    """World point (fx, fy) lands on screen point (sx, sy) at zoom z."""
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def vgrad(c, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for at, col in stops:
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    c.set_source(g)
    ry0 = -200 if y0 <= 0 else y0
    ry1 = H + 200 if y1 >= H else y1
    c.rectangle(-200, ry0, W + 400, ry1 - ry0)
    c.fill()


def flash(ctx, t, at, c, a, dur):
    if at <= t < at + dur:
        ctx.rectangle(0, 0, W, H)
        rgba(ctx, c, a * (1 - (t - at) / dur))
        ctx.fill()


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def sparks(ctx, t, n, c, y0=1320, y1=180, seed=0, a=1.0):
    for i in range(n):
        q = (t * (0.22 + 0.18 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        circle(ctx, rnd(i, seed + 2) * W + 24 * math.sin(t * 2 + i), lerp(y0, y1, q),
               2.5 + 4.5 * rnd(i, seed + 3), c, a * math.sin(math.pi * q))


# =============================================================================
# Cast: Ankit (parivar.ankit) + new character Rohan (own face, hair & clothes)
# =============================================================================
ROHAN_SKIN = (hexc("#F0C29A"), hexc("#C68A5E"), hexc("#6E4024"))
ROHAN_ROBE = (hexc("#8EC09E"), hexc("#3E7856"), hexc("#163826"))


def head_rohan(ctx, t):
    """Rohan: modern young man with textured spiky dark hair, slight stubble, warm relatable brows (no crown, no tilak)."""
    hi, lo = hexc("#362A28"), hexc("#120C0C")
    # Side hair behind ears
    for d in (-1, 1):
        form(ctx, [(d * 40, -40), (d * 50, -10), (d * 46, 20), (d * 38, 12), (d * 38, -14)], hi, lo, (-50, -40), (50, 22), w=0.8)
    # Soft light stubble along jaw
    form(ctx, [(-38, 22), (-26, 48), (0, 56), (26, 48), (38, 22), (24, 40), (0, 46), (-24, 40)],
         hexc("#4A3A36"), hexc("#261C1A"), (0, 22), (0, 56), k=0.16, w=0.0)
    # Textured modern spiky top hair
    hair = [(-48, -10), (-52, -38), (-42, -68), (-22, -88), (-4, -76), (8, -94), (24, -78), (42, -72), (52, -40), (48, -10),
            (38, -32), (18, -46), (-4, -40), (-26, -46), (-40, -28)]
    form(ctx, hair, hi, lo, (-42, -92), (46, -12), k=0.14, w=1.0,
         blobs=[(-16, -66, 20, 12, hexc("#685652"), 0.45)])
    # Subtle side part streak
    ctx.move_to(-18, -54)
    ctx.curve_to(-6, -68, 8, -74, 22, -68)
    stroke(ctx, hexc("#74625E"), 1.6, 0.45)


p.CAST.update({"rohan": (ROHAN_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"rohan": head_rohan})


def rohan(ctx, x, y, s, t, mood="sad", joints=None, kinds=("relaxed", "relaxed"), flip=False):
    """Modern Rohan: olive-green crew-neck hoodie/shirt, dark charcoal jeans, white sneakers (matches Ankit's modern world!)."""
    skin = ROHAN_SKIN
    hood_hi, hood_mid, hood_lo = hexc("#6CA87C"), hexc("#3B724C"), hexc("#1B3C26")
    jean_hi, jean_lo = hexc("#4A5262"), hexc("#1E222C")
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    # Dark charcoal jeans + white sneakers
    for sx in (-34, 34):
        form(ctx, [(sx - 24, -448), (sx + 24, -448), (sx + 22, -48), (sx - 22, -48)], jean_hi, jean_lo, (sx - 22, -448), (sx + 22, -48), k=0.06, w=1.4)
        # Clean white sneaker
        form(ctx, [(sx - 24, -52), (sx + 26, -52), (sx + 32, -8), (sx + 28, 4), (sx - 26, 4), (sx - 28, -10)],
             hexc("#FFFFFF"), hexc("#C4CCD8"), (sx - 26, -52), (sx + 30, 4), k=0.14, w=1.4)
        line(ctx, [(sx - 24, -14), (sx + 28, -14)], hexc("#8892A2"), 3.0)
    # Waistband seam
    form(ctx, [(-58, -462), (58, -462), (60, -438), (-60, -438)], jean_hi, jean_lo, (0, -462), (0, -438), k=0.05, w=1.2)
    # Olive-green modern crew-neck hoodie torso
    form(ctx, [(-84, -692), (84, -692), (76, -456), (-76, -456)], hood_hi, hood_lo, (-76, -692), (78, -456), k=0.09, w=1.6,
         blobs=[(-26, -630, 42, 90, mix(hood_hi, (1, 1, 1), 0.18), 0.35)])
    # Hoodie neckline + drawstrings + front kangaroo pocket
    ctx.new_path()
    ctx.move_to(-30, -690)
    ctx.curve_to(-14, -666, 14, -666, 30, -690)
    stroke(ctx, hood_lo, 5.0, 0.85)
    for dx in (-12, 12):
        line(ctx, [(dx, -674), (dx + (2 if dx > 0 else -2), -618)], hexc("#E8ECE6"), 3.0)
    form(ctx, [(-46, -540), (46, -540), (54, -478), (-54, -478)], mix(hood_mid, hood_lo, 0.35), hood_lo, (0, -540), (0, -478), k=0.06, w=1.2)
    # Arms: olive sleeves + shaded forearms & hands
    if joints is not None and len(joints) == 4:
        el_l, wr_l, el_r, wr_r = joints
    else:
        el_l, wr_l = (-108, -552), (-100, -432)
        el_r, wr_r = (108, -552), (100, -432)
    k_l, k_r = kinds[0] if kinds else "relaxed", kinds[1] if kinds else "relaxed"
    for (sh, el, wr, side, kd) in (((-78, -668), el_l, wr_l, -1, k_l), ((78, -668), el_r, wr_r, 1, k_r)):
        m.tube(ctx, [sh, el, wr], [24, 19, 13], (hood_hi, hood_mid, hood_lo), layers=10, edge=1.4)
        ang = math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2
        if kd:
            m.hand(ctx, wr[0], wr[1], ang, skin, kd, 0.96, side)
    # Neck (tucked cleanly under collar) & head
    form(ctx, [(-21, -746), (21, -746), (23, -688), (-23, -688)], skin[0], skin[2], (-18, -740), (20, -692), k=0.08, w=1.0)
    # Soft rounded collar rib overlapping neck seam cleanly
    form(ctx, [(-34, -694), (34, -694), (24, -672), (-24, -672)], hood_hi, hood_lo, (0, -694), (0, -672), k=0.14, w=1.2)
    ctx.save()
    ctx.translate(0, -800)
    p.face(ctx, t, "rohan", mood=mood)
    ctx.restore()
    ctx.restore()


def ankit_hero(ctx, x, y, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, pose="stand"):
    aj = None
    if joints is not None and len(joints) == 4:
        aj = (joints[2], joints[3])
    p.ankit(ctx, x, y, s, t, pose=pose, mood=mood, joints=aj, flip=flip)


# =============================================================================
# Props
# =============================================================================
def old_photo(ctx, x, y, s=1.0, ang=0.0):
    """Framed childhood/college friendship photo of two smiling silhouettes."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-56, -42), (56, -42), (56, 42), (-56, 42)], hexc("#C89A58"), hexc("#6E4820"), (-56, -42), (56, 42), k=0.04, w=2.0)
    form(ctx, [(-46, -32), (46, -32), (46, 32), (-46, 32)], hexc("#FCE8C0"), hexc("#D6B284"), (0, -32), (0, 32), k=0.03, w=0.8)
    # Two small happy friend silhouettes side-by-side
    for dx, c in ((-16, hexc("#3A5880")), (16, hexc("#3E7856"))):
        circle(ctx, dx, -6, 10, c)
        form(ctx, [(dx - 16, 30), (dx - 12, 6), (dx + 12, 6), (dx + 16, 30)], c, mix(c, (0, 0, 0), 0.35), (dx, 6), (dx, 30), k=0.1, w=0)
    ctx.restore()


# =============================================================================
# 3 distinct full-bleed painted worlds (cached + stamp, y=0..H)
# =============================================================================
def tea_stall_dusk(ctx, t):
    """World 1: Evening street chai tapri with 4-stop dusk sky, moon, skyline, warm streetlamp, neem tree & paved ground."""
    def draw(c):
        # 4-stop dusk sky
        vgrad(c, [(0, "#121A3A"), (0.30, "#2E2E5E"), (0.56, "#B45848"), (0.74, "#FFA864"), (1, "#1C1418")], 0, 1080)
        glow(c, 810, 340, 220, hexc("#FFF2CC"), 0.45)
        circle(c, 810, 340, 52, hexc("#FFF8DE"))
        cloud(c, 220, 360, 1.0, hexc("#E89678"), hexc("#322248"), 2)
        # Depth layer 1: distant city skyline
        for bx, bw, bh in ((60, 110, 240), (190, 140, 310), (350, 95, 210), (500, 130, 290), (670, 115, 260), (830, 150, 320), (990, 120, 250)):
            form(c, [(bx, 1080), (bx, 1080 - bh), (bx + bw, 1080 - bh), (bx + bw, 1080)],
                 hexc("#302B48"), hexc("#181528"), (bx, 1080 - bh), (bx, 1080), k=0.02, w=0)
            for wy in range(1080 - bh + 28, 1010, 44):
                for wx in range(bx + 18, bx + bw - 18, 30):
                    if rnd(wx, wy) > 0.45:
                        c.rectangle(wx, wy, 14, 18)
                        rgba(c, hexc("#FFD478"), 0.55)
                        c.fill()
        # Depth layer 2: wooden tea-stall awning on left + neem tree silhouette on right
        form(c, [(900, 1080), (915, 760), (945, 760), (960, 1080)], hexc("#3B2418"), hexc("#160C08"), (900, 760), (960, 1080), k=0.05, w=0)
        for k in range(8):
            an = k * 0.78
            soft(c, 920 + 70 * math.cos(an), 680 + 42 * math.sin(an), 92, 62, hexc("#1F3824"), 0.90)
        form(c, [(-40, 700), (260, 660), (290, 740), (-40, 760)], hexc("#A83A28"), hexc("#4A1410"), (0, 660), (280, 760), k=0.05, w=1.5)
        form(c, [(18, 750), (38, 750), (38, 1120), (18, 1120)], hexc("#5A341C"), hexc("#24120A"), (18, 750), (38, 1120), k=0.02, w=0)
        form(c, [(220, 738), (238, 738), (238, 1120), (220, 1120)], hexc("#5A341C"), hexc("#24120A"), (220, 738), (238, 1120), k=0.02, w=0)
        # Depth layer 3: paved sidewalk ground down to H
        vgrad(c, [(0, "#50444C"), (0.35, "#362C36"), (0.75, "#201820"), (1, "#120D12")], 1050, H)
        for ky in range(1140, H, 130):
            line(c, [(-120, ky), (W + 120, ky)], hexc("#8A7880"), 2.0, 0.14)
        # Warm glowing streetlamp pole
        form(c, [(720, 480), (734, 480), (738, 1100), (716, 1100)], hexc("#3A3844"), hexc("#14121A"), (720, 480), (738, 1100), k=0.02, w=0)
        soft(c, 727, 480, 120, 120, hexc("#FFD278"), 0.42)
        circle(c, 727, 480, 18, hexc("#FFF6D2"))
    stamp(ctx, cached("gn20_tapri", draw))
    # Subtle warm diya glow on the tea counter for Bhagwan's presence (#11)
    p.diya(ctx, 135, 1110, 0.85, t, lit=1.0, halo=0.72, seed=2)
    sparks(ctx, t, 12, hexc("#FFD482"), y0=1180, y1=480, seed=3, a=0.55)


def ankit_room_night(ctx, t):
    """World 2: Quiet night bedroom with starry window, moon, home shrine diya & study desk."""
    def draw(c):
        # Soft dark indigo plaster walls
        vgrad(c, [(0, "#121830"), (0.45, "#1E2646"), (1, "#0C1020")], 0, 1080)
        # Window looking out at night sky with 4-stop gradient & moon
        form(c, [(130, 320), (470, 320), (470, 740), (130, 740)], hexc("#0A1028"), hexc("#1C2854"), (300, 320), (300, 740), k=0.02, w=0)
        circle(c, 350, 450, 42, hexc("#FFF6D6"))
        soft(c, 350, 450, 120, 120, hexc("#BFD8FF"), 0.28)
        for k in range(18):
            circle(c, 150 + rnd(k, 11) * 300, 340 + rnd(k, 12) * 320, 2.2, (1, 1, 1), 0.7)
        # Window frame & mullions
        line(c, [(300, 320), (300, 740)], hexc("#4A3428"), 10.0)
        line(c, [(130, 530), (470, 530)], hexc("#4A3428"), 10.0)
        # Home shrine shelf on right wall
        form(c, [(690, 560), (960, 560), (960, 592), (690, 592)], hexc("#8E5634"), hexc("#3E1E0E"), (690, 560), (960, 592), k=0.04, w=1.5)
        soft(c, 825, 495, 130, 130, hexc("#FFD278"), 0.34)
        # Wooden study table foreground left
        form(c, [(80, 960), (460, 960), (460, 1120), (80, 1120)], hexc("#7A482A"), hexc("#2E180C"), (80, 960), (460, 1120), k=0.04, w=1.6)
        # Floor & woven rug down to H
        vgrad(c, [(0, "#46302A"), (0.35, "#2C1D1A"), (0.75, "#1A1010"), (1, "#0E0808")], 1050, H)
        form(c, [(140, 1120), (940, 1120), (1040, H + 40), (40, H + 40)], hexc("#6E3236"), hexc("#2A0E12"), (540, 1120), (540, H), k=0.05, w=0)
        line(c, [(170, 1120), (75, H + 40)], GOLD_L, 5.0, 0.55)
        line(c, [(910, 1120), (1005, H + 40)], GOLD_L, 5.0, 0.55)
    stamp(ctx, cached("gn20_room", draw))
    p.diya(ctx, 825, 558, 0.95, t, lit=1.0, halo=0.90, seed=5)
    sparks(ctx, t, 14, GOLD_L, y0=1200, y1=320, seed=8, a=0.60)


def temple_morning(ctx, t):
    """World 3: Golden sunrise temple courtyard with 4-stop dawn sky, rising sun, shikhara spire, peepal tree & marble terrace."""
    def draw(c):
        # 4-stop radiant dawn sky
        vgrad(c, [(0, "#1D3B68"), (0.30, "#6E5C8A"), (0.55, "#F29852"), (0.74, "#FFE498"), (1, "#2A1C12")], 0, 1080)
        glow(c, 540, 620, 520, hexc("#FFF2B8"), 0.65)
        circle(c, 540, 650, 92, hexc("#FFFCE2"))
        cloud(c, 190, 320, 1.05, hexc("#FFE6C8"), hexc("#7E5872"), 4)
        cloud(c, 880, 290, 0.95, hexc("#FFE6C8"), hexc("#7E5872"), 7)
        # Depth layer 1: distant misty hills & temple shikhara
        form(c, [(-200, 1060), (160, 860), (420, 930), (680, 850), (960, 920), (1280, 830), (1280, 1080), (-200, 1080)],
             hexc("#78647A"), hexc("#3A2C3C"), (540, 830), (540, 1080), k=0.14, w=0)
        form(c, [(460, 1040), (485, 760), (540, 600), (595, 760), (620, 1040)], hexc("#E09454"), hexc("#6A2E14"), (480, 600), (600, 1040), k=0.06, w=1.5)
        line(c, [(540, 600), (540, 520)], GOLD_L, 5.0)
        # Depth layer 2: lush peepal trees flanking both sides
        for tx, ty, r in ((110, 820, 155), (970, 810, 160)):
            form(c, [(tx - 24, 1080), (tx - 16, ty + 30), (tx + 16, ty + 30), (tx + 26, 1080)], hexc("#623C22"), hexc("#26140A"), (tx - 20, ty), (tx + 20, 1080), k=0.06, w=0)
            for k in range(10):
                an, rr = rnd(k, int(tx)) * math.tau, 25 + r * 0.55 * rnd(k, int(tx) + 1)
                soft(c, tx + rr * math.cos(an), ty + rr * math.sin(an) * 0.65, r * 0.52, r * 0.38, hexc("#245E2A"), 0.88)
                soft(c, tx + rr * math.cos(an) - 16, ty + rr * math.sin(an) * 0.65 - 14, r * 0.28, r * 0.20, hexc("#74BC50"), 0.58)
        # Depth layer 3: sunlit sandstone temple courtyard down to H
        vgrad(c, [(0, "#D8A670"), (0.32, "#A66E44"), (0.72, "#5E321A"), (1, "#2A1208")], 1050, H)
        for kx in range(-120, W + 160, 180):
            line(c, [(540 + (kx - 540) * 0.45, 1050), (kx, H + 40)], GOLD_L, 2.0, 0.16)
        form(c, [(260, 1080), (820, 1080), (960, H + 40), (120, H + 40)], hexc("#D8322C"), hexc("#541010"), (540, 1080), (540, H), k=0.05, w=0)
        line(c, [(290, 1080), (155, H + 40)], GOLD_L, 7.0, 0.78)
        line(c, [(790, 1080), (925, H + 40)], GOLD_L, 7.0, 0.78)
    stamp(ctx, cached("gn20_temple", draw))
    p.diya(ctx, 210, 1180, 1.05, t, lit=1.0, halo=0.80, seed=1)
    p.diya(ctx, 870, 1180, 1.05, t, lit=1.0, halo=0.80, seed=6)
    dv.petals(ctx, t, n=18, seed=15, a=0.78)


# =============================================================================
# Payoff picture (Frame 0 + loop cross-fade)
# =============================================================================
def payoff_picture(ctx, t, z=1.0):
    ctx.save()
    camera(ctx, z, 540, 820, 540, 820)
    temple_morning(ctx, t)
    rays(ctx, 540, 620, t, 0.56)
    glow(ctx, 540, 740, 460, GOLD_L, 0.40)
    # Golden Shri Krishna smiling softly behind them
    m.krishna(ctx, 540, FY - 60, 0.56, t, pose="bless", a=0.78)
    # Ankit & Rohan hugging warmly in the foreground
    _contact_shadow(ctx, 465, FEET + 8, rx=125, a=0.48)
    _contact_shadow(ctx, 615, FEET + 8, rx=125, a=0.48)
    ankit_hero(ctx, 455, FY, 0.68, t, mood="joy", pose="stand")
    rohan(ctx, 600, FY, 0.68, t, mood="joy", joints=((-112, -552), (-96, -456), (112, -552), (102, -448)), kinds=("relaxed", "relaxed"), flip=False)
    ctx.restore()


# =============================================================================
# 6 Scenes / 12 Shots (wide s=0.62-0.72 + close-up s=2.1-2.32 at cy + 800*s)
# =============================================================================
class Gussa(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("KRISHNA", d * 0.52) - 0.1)}

    def events(self, d):
        return [(0.08, "ghanti"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            payoff_picture(ctx, t, lerp(1.0, 1.07, u))
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.45, 540, 740, 540, 740)
            temple_morning(ctx, t)
            ctx.restore()
            rays(ctx, 540, 620, t, 0.52)
            s = lerp(2.12, 2.28, u)
            m.krishna(ctx, 540, 760 + 800 * s, s, t, pose="bless")
            sparks(ctx, t, 18, GOLD_L, seed=2)
        hook_text(ctx, t, "DOST NE DHOKA DIYA", "MAAF KYUN KARAAYA?", y=250)
        _film_grain(ctx, t)


class Dhoka(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("RISHTA", d * 0.52) - 0.1)}

    def events(self, d):
        return [(0.10, "whoosh"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 880, 540, 880)
            tea_stall_dusk(ctx, t)
            # Rohan reaches out hesitantly; Ankit turns away angrily
            _contact_shadow(ctx, 320, FEET + 8, rx=125, a=0.46)
            reach_j = ((-106, -530), (-92, -456), (146, -610), (196, -560))
            rohan(ctx, 320, FY, 0.68, t, mood="sad", joints=reach_j, kinds=("relaxed", "open"))
            _contact_shadow(ctx, 730, FEET + 8, rx=125, a=0.46)
            ankit_hero(ctx, lerp(680, 745, u), FY, 0.68, t, mood="anger", kinds=("fist", "fist"), flip=True)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.45, 540, 760, 540, 760)
            tea_stall_dusk(ctx, t)
            ctx.restore()
            s = lerp(2.15, 2.30, u)
            ankit_hero(ctx, 540, 760 + 800 * s, s, t, mood="anger", kinds=("fist", "fist"))
        _film_grain(ctx, t)


class Yaad(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("YAAD", d * 0.52) - 0.1)}

    def events(self, d):
        return [(0.12, "ghanti"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 860, 540, 860)
            ankit_room_night(ctx, t)
            _contact_shadow(ctx, 640, FEET + 8, rx=130, a=0.48)
            ankit_hero(ctx, 640, FY, 0.70, t, mood="sad", joints=NAMASTE, kinds=(None, None))
            old_photo(ctx, 270, 910, 1.05, ang=-0.06)
            # Glowing mor-pankh drifts down from the home altar onto the old photo
            px = lerp(825, 285, ease_in_out(u))
            py = lerp(520, 880, ease_in_out(u))
            glow(ctx, px, py, 90, hexc("#69F0AE"), 0.45)
            mor_pankh(ctx, px, py, 1.1, ang=-0.4 + 0.3 * math.sin(t * 4))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.48, 540, 740, 540, 740)
            ankit_room_night(ctx, t)
            ctx.restore()
            rays(ctx, 540, 620, t, 0.36)
            s = lerp(2.15, 2.30, u)
            ankit_hero(ctx, 540, 760 + 800 * s, s, t, mood="hope", kinds=("relaxed", "relaxed"))
            glow(ctx, 300, 680, 100, hexc("#69F0AE"), 0.45)
            mor_pankh(ctx, 300, 680, 1.2, ang=-0.3)
        _film_grain(ctx, t)


class Maaf(Cued):
    def beats(self, d):
        return {"b": max(1.0, self.cue("GALE", d * 0.48) - 0.1)}

    def events(self, d):
        return [(0.10, "whoosh"), (self.beats(d)["b"], "shimmer"), (self.beats(d)["b"] + 0.18, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        if t < b:
            u = ease_in_out(clamp(t / b))
            hug = ease_in_out(clamp((t - b * 0.3) / (b * 0.7)))
            ax = lerp(330, 465, hug)
            rx = lerp(730, 605, hug)
            ankit_j = ((-106, -530), (-92, -456), (144, -630), (188, -565)) if hug > 0.25 else None
            rohan_j = ((-144, -630), (-188, -565), (108, -530), (92, -456)) if hug > 0.25 else NAMASTE
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 860, 540, 860)
            temple_morning(ctx, t)
            rays(ctx, 540, 600, t, 0.48 + 0.22 * hug)
            m.krishna(ctx, 540, FY - 60, 0.56, t, pose="bless", a=0.72)
            _contact_shadow(ctx, ax, FEET + 8, rx=125, a=0.48)
            _contact_shadow(ctx, rx, FEET + 8, rx=125, a=0.48)
            ankit_hero(ctx, ax, FY, 0.68, t, mood="joy", joints=ankit_j, kinds=("relaxed", "open"))
            rohan(ctx, rx, FY, 0.68, t, mood="joy", joints=rohan_j,
                  kinds=("open", "relaxed") if hug > 0.25 else (None, None), flip=True)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b) / max(0.5, d - b)))
            ctx.save()
            camera(ctx, 1.48, 540, 740, 540, 740)
            temple_morning(ctx, t)
            ctx.restore()
            rays(ctx, 540, 620, t, 0.56)
            s = lerp(2.15, 2.30, u)
            rohan(ctx, 540, 760 + 800 * s, s, t, mood="joy", kinds=("relaxed", "relaxed"))
            sparkle_burst(ctx, 540, 720, clamp((t - b) / 0.8), n=18, r=360)
            flash(ctx, t, b, GOLD_L, 0.36, 0.28)
        _film_grain(ctx, t)


class Bojh(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("BOJH", d * 0.50) - 0.1)}

    def events(self, d):
        return [(0.10, "shimmer"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 860, 540, 860)
            temple_morning(ctx, t)
            rays(ctx, 540, 580, t, 0.60)
            glow(ctx, 540, 720, 460, GOLD_L, 0.42)
            _contact_shadow(ctx, 540, FEET + 8, rx=135, a=0.46)
            open_j = ((-148, -620), (-188, -720), (148, -620), (188, -720))
            ankit_hero(ctx, 540, FY, 0.72, t, mood="joy", joints=open_j, kinds=("open", "open"))
            ctx.restore()
            sparks(ctx, t, 20, GOLD_L, seed=7)
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.45, 540, 740, 540, 740)
            temple_morning(ctx, t)
            ctx.restore()
            rays(ctx, 540, 620, t, 0.56)
            s = lerp(2.15, 2.30, u)
            ankit_hero(ctx, 540, 760 + 800 * s, s, t, mood="joy", kinds=("relaxed", "relaxed"))
        _film_grain(ctx, t)


class Kal(Cued):
    def beats(self, d):
        return {"c": max(0.8, self.cue("LAALACH", d * 0.48) - 0.1)}

    def events(self, d):
        return [(0.10, "shimmer"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.06, 1.0, u), 540, 820, 540, 820)
            temple_morning(ctx, t)
            rays(ctx, 540, 600, t, 0.58)
            glow(ctx, 540, 720, 480, GOLD_L, 0.45)
            m.krishna(ctx, 540, FY, 0.72, t, pose="flute")
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.45, 540, 740, 540, 740)
            temple_morning(ctx, t)
            ctx.restore()
            rays(ctx, 540, 620, t, 0.58)
            s = lerp(2.12, 2.28, u)
            m.krishna(ctx, 540, 760 + 800 * s, s, t, pose="bless")
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            payoff_picture(ctx, 0.0, 1.0)
            hook_text(ctx, 0.0, "DOST NE DHOKA DIYA", "MAAF KYUN KARAAYA?", y=250)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Gussa, Dhoka, Yaad, Maaf, Bojh, Kal]
SCENE_CLASSES = {"gussa": Gussa, "dhoka": Dhoka, "yaad": Yaad, "maaf": Maaf, "bojh": Bojh, "kal": Kal}

UPLOAD = {
    "titles": [
        "Dost Ne Dhoka Diya... Phir Krishna Ne Maaf Kyun Karaaya? | Geeta Niyam 20 #shorts",
        "Kisi Ko Maaf Karne Ki Asli Taakat | Geeta Niyam 20 #shorts",
        "Ankit Ne Rohan Ko Maaf Kyun Kiya? Shri Krishna Ka Jawab | Geeta Niyam 20 #shorts",
    ],
    "thumb_text": "MAAF KYUN KIYA?",
    "queries": ["geeta niyam maaf karne ki taakat", "krishna kshama geeta", "dost ko maaf kyun karein"],
    "description": (
        "28 Din, 28 Geeta Niyam — Day 20: Maaf karne ki taakat.\n\n"
        "Rohan ne sabke saamne Ankit ki galti bata di, to Ankit ne gusse mein rishta tod diya. Par us raat mor-pankh "
        "girne par Ankit ko purani dosti yaad aayi. Subah mandir mein usne Rohan ko gale lagaya, aur uske man ka saara "
        "bhaari bojh utar gaya. Kal ka Geeta Niyam: Laalach se kaise bachein!\n\n"
        "Aap kya karte: galti karne wale dost ko TURANT maaf kar dete, ya waqt lete? Comment mein likho — Jai Shri Krishna!\n\n"
        "Srot: Shrimad Bhagavad Gita 16.2-16.3 (kshama, akrodha), 12.13 (maitra, karuna). Ankit aur Rohan kalpanik kirdar hain."
    ),
    "tags": [
        "geeta niyam 20", "maaf karne ki taakat", "krishna kshama", "bhagavad gita", "ankit geeta series",
        "shri krishna", "dosti ki seekh", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#JaiShriKrishna"],
    "pinned_comment": "Agar koi apna dost sabke saamne aapki galti bataye, to aap kya karenge: MAAF kar denge ya DOOR ho jayenge? Ek chuno! Jai Shri Krishna",
}


def thumbnail(ctx):
    """Exact series thumbnail style matching Day 18 & Day 19: bright payoff frame + top hook_text + GOLD_A day tag."""
    payoff_picture(ctx, 0.4)
    hook_text(ctx, 0.0, "DOST NE DHOKA DIYA", "MAAF KYUN KIYA?", y=196)
    text(ctx, "GEETA NIYAM - DAY 20", 540, 1690, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)
