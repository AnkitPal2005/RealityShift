"""Draupadi Ki Pukar Par Kanha Der Se Kyun Aaye? (~24s, 7 scenes, loop).

  1. hook      - Frame 0 = the payoff: Draupadi, hands joined overhead in golden light, an endless saree pouring
                 out of Dushasan's grip; Kanha's golden form above her
  2. kheecha   - Tense sabha: Dushasan yanks the pallu, Draupadi clutches it to her chest with both hands
  3. jhuke     - Yudhishthir and Arjun lower their heads one by one; Draupadi stands alone
  4. ruke      - Split light: Draupadi still clutching (red) | Shri Krishna waiting, chakra idle (indigo-gold)
  5. pukara    - Close on Draupadi: she lets go and joins her hands overhead, a golden beam falls on her
  6. chamatkar - Saree after saree in new colours piles up; Dushasan pulls frantically, tires and sinks down
  7. loop      - Sabha stunned, Shri Krishna's smiling darshan beside Draupadi; cross-fade into Scene 1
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
from core.devta import ell, gem, group, smooth  # noqa: F401

from kathas.arjun_vs_karna_astra import warrior_archer
from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, MAN_Y, SAFF, dawn_wash
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from longform.mahabharat_3_shrap import _adult_head, _anat_arm, _anat_leg, _grad_poly, adult_krishna, warrior_char


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "DRAUPADI KI PUKAR PAR KANHA DER SE KYUN AAYE"
OUTPUTS = {"edge": "draupadi_kanha_der_short.mp4", "files": "draupadi_kanha_der_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 96
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Mahabharata Sabha Parva, Dyuta Parva (Dushasana drags Draupadi into the sabha; the elders stay silent; "
    "Draupadi calls on Govinda; garment after garment appears; Dushasana grows tired and sits down ashamed).",
    "The 'she held her saree with her own hands first, Kanha came when she let go and raised both hands' teaching "
    "is from the kathavachak tradition (popular retellings), not a verse of the epic - said so in the description.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Payoff first: Draupadi hands joined overhead in golden light, endless saree pours from Dushasan's grip",
        "vo": [
            ("build", [("भरी सभा में द्रौपदी ने पुकारा,", "BHARI SABHA MEIN DRAUPADI NE PUKARA,"),
                       ("तो कान्हा देर से क्यों आए।", "TO KANHA DER SE KYUN AAYE.")], 0.04),
        ],
    },
    {
        "key": "kheecha",
        "text": "",
        "visual": "Tense sabha: Dushasan yanks the pallu, Draupadi clutches it to her chest with both hands",
        "vo": [
            ("tell", [("दुशासन ने साड़ी खींची,", "DUSHASAN NE SAADI KHEENCHI,"),
                      ("तो द्रौपदी ने उसे कसकर पकड़ा।", "TO DRAUPADI NE USE KASKAR PAKDA.")], 0.04),
        ],
    },
    {
        "key": "jhuke",
        "text": "",
        "visual": "Yudhishthir and Arjun lower their heads one by one; Draupadi alone in front",
        "vo": [
            ("low", [("पांडवों ने सिर झुका लिया,", "PANDAVON NE SIR JHUKA LIYA,"),
                     ("तो वो अकेली पड़ गई।", "TO WO AKELI PAD GAYI.")], 0.04),
        ],
    },
    {
        "key": "ruke",
        "text": "",
        "visual": "Split light: Draupadi still clutching in red light | Shri Krishna waiting in indigo-gold",
        "vo": [
            ("low", [("जब तक हाथों से साड़ी पकड़ी,", "JAB TAK HAATHON SE SAADI PAKDI,"),
                     ("कान्हा रुके रहे।", "KANHA RUKE RAHE.")], 0.04),
        ],
    },
    {
        "key": "pukara",
        "text": "",
        "visual": "Close on Draupadi: she lets go and joins her hands overhead, a golden beam falls on her",
        "vo": [
            ("awe", [("पर जब उसने हाथ जोड़कर", "PAR JAB USNE HAATH JODKAR"),
                     ("गोविंद को पुकारा,", "GOVIND KO PUKARA,")], 0.04),
        ],
    },
    {
        "key": "chamatkar",
        "text": "",
        "visual": "Saree after saree in new colours piles up; Dushasan pulls frantically, tires and sinks down",
        "vo": [
            ("punch", [("तो साड़ी इतनी बढ़ी", "TO SAADI ITNI BADHI"),
                       ("कि दुशासन थककर बैठ गया।", "KI DUSHASAN THAKKAR BAITH GAYA.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Sabha stunned; Shri Krishna's smiling darshan beside Draupadi; loop into Scene 1",
        "vo": [
            ("awe", [("सभा देखती रह गई,", "SABHA DEKHTI REH GAYI,"),
                     ("और सवाल यही रहा कि", "AUR SAWAAL YAHI RAHA KI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "SABHA": SAFF, "DRAUPADI": hexc("#FF80AB"), "PUKARA": GOLD_A, "KANHA": hexc("#82C4FF"),
    "DER": hexc("#FF8A80"), "KYUN": GOLD_A, "DUSHASAN": hexc("#FF5252"), "SAADI": hexc("#FF80AB"),
    "KASKAR": hexc("#FF8A80"), "PANDAVON": hexc("#69F0AE"), "JHUKA": hexc("#FF8A80"),
    "AKELI": hexc("#FF8A80"), "HAATHON": SAFF, "RUKE": hexc("#82C4FF"), "HAATH": GOLD_A,
    "GOVIND": GOLD_A, "BADHI": GOLD_A, "THAKKAR": hexc("#FF5252"), "SAWAAL": GOLD_A,
})

SAREE = hexc("#B0123A")
SAREE_D = hexc("#5E0A1F")
SAREE_COLS = [hexc(c) for c in ("#B0123A", "#F2A31B", "#1E88E5", "#2E9E5A", "#8E24AA", "#FF7043", "#E91E63",
                                  "#00ACC1", "#FDD835")]
DSKIN = hexc("#D9A07A")
DUSH_SKIN = hexc("#C98A62")


# =============================================================================
# Characters
# =============================================================================
def draupadi(ctx, x, y, s, t, pose="stand", flip=False, aura=0.0, a=1.0):
    """Draupadi: 7-head queen in a red-gold saree, long open hair, sindoor, bindi, nath, bangles.
    Poses: stand, clutch (both hands hold the pallu at the chest), surrender (hands joined overhead), namaste."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        if aura > 0:
            glow(ctx, 0, -520, 460, GOLD_A, 0.55 * aura)
        sway = 6 * math.sin(t * 1.8)
        # Long open hair behind the body
        smooth(ctx, [(-56, -862), (56, -862), (74, -700), (80 + sway, -520), (0, -470), (-80 + sway, -520),
                     (-74, -700)], k=0.18)
        rgba(ctx, hexc("#120C0A"))
        ctx.fill()
        for lx in (-26, 26):
            rgba(ctx, hexc("#3A2418"))
            ctx.rectangle(lx - 14, -14, 32, 14)
            ctx.fill()
        # Saree skirt with pleats and gold border
        _grad_poly(ctx, [(-58, -450), (58, -450), (82, -14), (-82, -14)], SAREE, SAREE_D, 0, -450, 0, -14, k=0.1)
        for px in (-24, 0, 24):
            line(ctx, [(px, -440), (px * 1.3, -24)], GOLD_A, 2.4, 0.5)
        line(ctx, [(-80, -28), (80, -28)], GOLD_A, 9)
        # Blouse torso
        _grad_poly(ctx, [(-66, -692), (-30, -714), (30, -714), (66, -692), (54, -450), (-54, -450)],
                   hexc("#8A0F2A"), hexc("#4A0816"), -40, -710, 50, -450, k=0.1)
        # Pallu across the chest (left shoulder -> right hip), gold edges
        ctx.move_to(-62, -712)
        ctx.line_to(-20, -712)
        ctx.line_to(66, -470)
        ctx.line_to(30, -452)
        ctx.close_path()
        rgba(ctx, SAREE)
        ctx.fill()
        line(ctx, [(-62, -712), (30, -452)], GOLD_A, 5)
        line(ctx, [(-20, -712), (66, -470)], GOLD_A, 5)
        Ls, Rs = (-66, -682), (66, -682)
        if pose == "clutch":
            _anat_arm(ctx, *Ls, -104, -590, -14, -620, DSKIN, w_top=17, w_mid=13, w_wrist=9)
            _anat_arm(ctx, *Rs, 100, -570, 20, -590, DSKIN, w_top=17, w_mid=13, w_wrist=9)
            hands = ((-14, -620), (20, -590))
        elif pose == "surrender":
            _anat_arm(ctx, *Ls, -96, -820, -12, -960, DSKIN, w_top=17, w_mid=13, w_wrist=9)
            _anat_arm(ctx, *Rs, 96, -820, 12, -960, DSKIN, w_top=17, w_mid=13, w_wrist=9)
            hands = ((-12, -960), (12, -960))
        elif pose == "namaste":
            _anat_arm(ctx, *Ls, -92, -575, -12, -630, DSKIN, w_top=17, w_mid=13, w_wrist=9)
            _anat_arm(ctx, *Rs, 92, -575, 12, -630, DSKIN, w_top=17, w_mid=13, w_wrist=9)
            hands = ((-12, -630), (12, -630))
        else:
            _anat_arm(ctx, *Ls, -94, -565, -82, -455, DSKIN, w_top=17, w_mid=13, w_wrist=9)
            _anat_arm(ctx, *Rs, 94, -565, 82, -455, DSKIN, w_top=17, w_mid=13, w_wrist=9)
            hands = ((-82, -455), (82, -455))
        for hx, hy in hands:                                     # red and gold bangles
            circle(ctx, hx, hy + (16 if pose != "surrender" else 22), 9, hexc("#D32F2F"), 0.9)
        _adult_head(ctx, t, DSKIN, hexc("#120C0A"), mood="calm" if pose in ("surrender", "namaste") else "sad")
        for side in (-1, 1):                                     # hair falling past the cheeks
            line(ctx, [(side * 46, -840), (side * 58, -760), (side * 64, -660)], hexc("#120C0A"), 12)
        line(ctx, [(0, -884), (0, -858)], hexc("#D50000"), 4)    # sindoor
        gem(ctx, 0, -856, 6, GOLD_A)                             # maang tikka
        circle(ctx, 0, -830, 4.5, hexc("#D50000"))               # bindi
        ctx.arc(10, -782, 7, 0, math.tau)                        # nath
        rgba(ctx, GOLD_A)
        ctx.set_line_width(2.4)
        ctx.stroke()
        ctx.restore()

    group(ctx, a, draw)


def draupadi_waist(x, y, s, flip=False):
    return (x + (-1 if flip else 1) * 70 * s, y - 470 * s)


def dushasan(ctx, x, y, s, t, pose="stand", flip=False, k=1.0, lean=0.0, a=1.0):
    """Dushasan: Kaurava prince in dark iron armour with bronze trim, beard, low bronze crown.
    Poses: stand, pull (both hands forward, legs braced), tired. k: 1 standing -> 0 sunk down sitting."""
    kk = ease_in_out(clamp(k))
    hip_l = lerp(200, 430, kk)

    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        ctx.rotate(lean)
        for side in (-1, 1):
            if pose == "pull" and kk > 0.99:
                knee, ankle = (side * 34 + side * 50, -230), (side * 34 + side * 92, -14)
            else:
                knee = (lerp(side * 115, side * 40, kk), lerp(-hip_l - 70, -230, kk))
                ankle = (lerp(side * 92, side * 44, kk), -14)
            _anat_leg(ctx, side * 34, -hip_l, knee[0], knee[1], ankle[0], ankle[1], DUSH_SKIN, hexc("#3A0E10"))
        ctx.translate(0, 430 - hip_l)
        _grad_poly(ctx, [(-66, -445), (66, -445), (lerp(96, 72, kk), lerp(-330, -150, kk)),
                         (-lerp(96, 72, kk), lerp(-330, -150, kk))],
                   hexc("#5A1A1A"), hexc("#2A0A0A"), 0, -445, 0, -150, k=0.1)
        _grad_poly(ctx, [(-92, -700), (-40, -728), (40, -728), (92, -700), (64, -445), (-64, -445)],
                   hexc("#3E3E4A"), hexc("#16161E"), -50, -720, 60, -445, k=0.1)
        line(ctx, [(-64, -445), (64, -445)], hexc("#A0662A"), 12)
        line(ctx, [(-62, -716), (58, -455)], hexc("#A0662A"), 8)
        line(ctx, [(62, -716), (-58, -455)], hexc("#A0662A"), 8)
        Ls, Rs = (-92, -688), (92, -688)
        if pose == "pull":
            jerk = 14 * math.sin(t * 9)
            _anat_arm(ctx, *Ls, 30, -620 + jerk, 170, -610 + jerk, DUSH_SKIN)
            _anat_arm(ctx, *Rs, 170, -650 - jerk, 236, -620 - jerk, DUSH_SKIN)
        elif pose == "tired":
            _anat_arm(ctx, *Ls, -100, -560, -lerp(110, 80, kk), lerp(-330, -450, kk), DUSH_SKIN)
            _anat_arm(ctx, *Rs, 100, -560, lerp(110, 80, kk), lerp(-330, -450, kk), DUSH_SKIN)
        else:
            _anat_arm(ctx, *Ls, -118, -565, -102, -455, DUSH_SKIN)
            _anat_arm(ctx, *Rs, 118, -565, 102, -455, DUSH_SKIN)
        _adult_head(ctx, t, DUSH_SKIN, hexc("#0E0A08"), mood="sad" if pose == "tired" else "angry", beard=True)
        _grad_poly(ctx, [(-46, -858), (-40, -900), (-14, -912), (14, -912), (40, -900), (46, -858)],
                   hexc("#C08A3A"), hexc("#6A4418"), 0, -912, 0, -858, k=0.08)
        gem(ctx, 0, -886, 8, hexc("#B71C1C"))
        ctx.restore()

    group(ctx, a, draw)


def dushasan_hands(x, y, s, flip=False, lean=0.0):
    """World position of Dushasan's front hand in the pull pose (where the saree ends)."""
    lx, ly = 220, -615
    c, sn = math.cos(lean), math.sin(lean)
    sx = -s if flip else s
    return (x + sx * (lx * c - ly * sn), y + s * (lx * sn + ly * c))


def saree_stream(ctx, x0, y0, x1, y1, t, flow=1.0, miracle=0.0, width=58):
    """A long saree band from Draupadi's waist to Dushasan's hands, sagging; folds travel along it.
    With miracle > 0 it becomes saree after saree in new colours, rushing out with a golden edge."""
    n = 30
    pts = []
    for i in range(n + 1):
        u = i / n
        sag = 70 * math.sin(math.pi * u)
        wave = 8 * math.sin(u * 10 - t * 8 * flow)
        pts.append((lerp(x0, x1, u), lerp(y0, y1, u) + sag + wave))
    edges = []
    for i, (px, py) in enumerate(pts):                       # one shared normal per point: no gaps
        qx, qy = pts[min(i + 1, n)]
        rx, ry = pts[max(i - 1, 0)]
        ang = math.atan2(qy - ry, qx - rx) + math.pi / 2
        w = width * (0.85 + 0.15 * math.sin(i * 0.7 + t * 3)) / 2
        edges.append(((px - math.cos(ang) * w, py - math.sin(ang) * w), (px + math.cos(ang) * w, py + math.sin(ang) * w)))
    for i in range(n):
        seg = int((i - t * 6 * miracle) // 5) % len(SAREE_COLS) if miracle > 0 else 0
        (a1, b1), (a2, b2) = edges[i], edges[i + 1]
        ctx.move_to(*a1)
        ctx.line_to(*a2)
        ctx.line_to(*b2)
        ctx.line_to(*b1)
        ctx.close_path()
        rgba(ctx, SAREE_COLS[seg])
        ctx.fill_preserve()
        ctx.set_line_width(1.2)
        ctx.stroke()                                          # same colour hairline hides seams
        line(ctx, [b1, b2], GOLD_A, 3, a=0.75)
        line(ctx, [a1, a2], GOLD_A, 2, a=0.5)
    if miracle > 0:
        for i in range(0, n, 3):
            glow(ctx, pts[i][0], pts[i][1], 50, GOLD_A, 0.25 * miracle)


def saree_heap(ctx, x, y, size, t):
    """Pile of many-coloured saree folds growing beside Dushasan."""
    if size <= 0:
        return
    layers = int(3 + size * 12)
    for i in range(layers):
        col = SAREE_COLS[i % len(SAREE_COLS)]
        w = 260 * size * (1 - i / (layers + 4)) + 40
        yy = y - i * 16 * size
        ell(ctx, x + 10 * math.sin(i * 1.7), yy, w / 2, 22)
        rgba(ctx, col)
        ctx.fill()
        ell(ctx, x + 10 * math.sin(i * 1.7), yy - 6, w / 2 - 6, 5)
        rgba(ctx, GOLD_A, 0.55)
        ctx.fill()


def bowed(ctx, fn, nx, ny, u, s):
    """Draw a front-facing character, then its head again lowered and foreshortened by u (0..1): a bowed head."""
    if u <= 0.01:
        fn()
        return
    ctx.save()
    ctx.rectangle(-400, ny, W + 800, H + 400)
    ctx.clip()
    fn()
    ctx.restore()
    ctx.save()
    ctx.translate(nx, ny + 58 * s * u)
    ctx.scale(1.0, 1.0 - 0.22 * u)
    ctx.translate(-nx, -ny)
    ctx.rectangle(-400, -400, W + 800, ny + 400)
    ctx.clip()
    fn()
    ell(ctx, nx, ny - 70 * s, 60 * s, 52 * s)                    # shadow over the lowered face
    rgba(ctx, hexc("#0A0608"), 0.32 * u)
    ctx.fill()
    ctx.restore()


# =============================================================================
# Backgrounds
# =============================================================================
def _sabha_bg(ctx, t, mood="tense", gold=0.0):
    """Hastinapur sabha, vertical: deep red-black hall, arches, two pillars, hanging lamps, courtier rows."""
    g = cairo.LinearGradient(0, 0, 0, H)
    stops = ((0.0, "#0E0812"), (0.45, "#2C1018"), (0.75, "#4A181C"), (1.0, "#160A0C"))
    warm = ((0.0, "#1D110A"), (0.45, "#5A3418"), (0.75, "#8A5226"), (1.0, "#2A1608"))
    for (at, c1), (_, c2) in zip(stops, warm):
        a1, a2 = hexc(c1), hexc(c2)
        g.add_color_stop_rgb(at, *(lerp(a1[i], a2[i], gold) for i in range(3)))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    for ax in (180, 540, 900):                                  # distant arches
        rgba(ctx, hexc("#6D3B3E") if gold < 0.5 else hexc("#A0703A"), 0.35)
        ctx.arc(ax, 420, 150, math.pi, 0)
        ctx.line_to(ax + 150, 960)
        ctx.line_to(ax - 150, 960)
        ctx.close_path()
        ctx.fill()
    # Throne dais at the back
    rgba(ctx, hexc("#3A1A14"))
    rrect(ctx, 380, 860, 320, 110, 10)
    ctx.fill()
    line(ctx, [(380, 860), (700, 860)], GOLD_A, 5, a=0.6)
    for px in (40, 1040):                                       # pillars
        _grad_poly(ctx, [(px - 50, -40), (px + 50, -40), (px + 56, 1000), (px - 56, 1000)],
                   hexc("#7A4A3E"), hexc("#2A1214"), px, -40, px, 1000, sw=2.0)
        rrect(ctx, px - 70, 960, 140, 40, 6)
        rgba(ctx, GOLD_A, 0.45)
        ctx.fill()
    for bx in (300, 780):                                       # hanging oil lamps
        line(ctx, [(bx, -20), (bx, 230 + 6 * math.sin(t * 1.6 + bx))], GOLD_A, 3, a=0.7)
        glow(ctx, bx, 250, 70, hexc("#FFB74D"), 0.55)
        circle(ctx, bx, 250, 14, hexc("#FFCC80"))
    # Courtier silhouettes along the back wall
    for i in range(9):
        cx = 120 + i * 105
        rgba(ctx, hexc("#12080A"), 0.85)
        ell(ctx, cx, 905, 26, 30)
        ctx.fill()
        ell(ctx, cx, 975, 46, 50)
        ctx.fill()
    fg = cairo.LinearGradient(0, 1000, 0, H)
    fg.add_color_stop_rgb(0, *hexc("#3A1C14"))
    fg.add_color_stop_rgb(1, *hexc("#120806"))
    ctx.set_source(fg)
    ctx.rectangle(-80, 1000, W + 160, H)
    ctx.fill()
    for lx in range(-400, W + 500, 200):                        # floor perspective lines
        line(ctx, [(540 + (lx - 540) * 0.4, 1000), (lx, H)], GOLD_A, 2, a=0.12)


def _divine_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0A0E2E"), (0.5, "#262062"), (1.0, "#3A2A2E")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    for i in range(40):
        sx, sy = (i * 137) % W, (i * 263) % 900
        circle(ctx, sx, sy, 2 + (i % 3), hexc("#FFF4D0"), 0.3 + 0.3 * math.sin(t * 2 + i))
    glow(ctx, 540, 600, 420, GOLD_A, 0.25)


# =============================================================================
# Scenes
# =============================================================================
DX, DY, DS = 380, FEET + 10, 0.80        # Draupadi
UX, US = 820, 0.76                       # Dushasan


def floating_krishna(ctx, x, feet_y, s, t, a=0.6):
    """Shri Krishna's golden translucent form floating in the air beside Draupadi (not stacked behind her)."""
    if a <= 0.02:
        return
    glow(ctx, x, feet_y - 520 * s, 420 * s, GOLD_A, 0.5 * a)
    dv.group(ctx, a, lambda: adult_krishna(ctx, x, feet_y, s, t, pose="bless", face="sundar"))


def _hook_frame(ctx, t, miracle=1.0):
    _sabha_bg(ctx, t, gold=0.35)
    floating_krishna(ctx, 150, 900, 0.62, t, a=0.62)
    _contact_shadow(ctx, DX, FEET, rx=100, a=0.45)
    _contact_shadow(ctx, UX, FEET, rx=110, a=0.45)
    saree_heap(ctx, UX - 70, FEET - 6, 0.55 + 0.05 * math.sin(t * 2), t)
    dushasan(ctx, UX, DY, US, t, pose="pull", flip=True, lean=0.10)
    wx, wy = draupadi_waist(DX, DY, DS)
    hx, hy = dushasan_hands(UX, DY, US, flip=True, lean=0.10)
    saree_stream(ctx, wx, wy, hx, hy, t, flow=1.6, miracle=miracle)
    draupadi(ctx, DX, DY, DS, t, pose="surrender", aura=0.9)
    sparkle_burst(ctx, DX, 380, 0.6 + 0.4 * math.sin(t * 3) ** 2, n=14, r=220)


class Hook(Cued):
    def beats(self, d):
        return {"k": self.cue("KYUN", d * 0.7)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["k"], "shimmer")]

    def draw(self, ctx, t, d):
        _hook_frame(ctx, t)
        _film_grain(ctx, t)


class Kheecha(Cued):
    def beats(self, d):
        return {"k": self.cue("KHEENCHI", d * 0.35), "p": self.cue("KASKAR", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["k"], "whoosh"), (b["p"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _sabha_bg(ctx, t)
        floating_krishna(ctx, 540, 820, 0.42, t, a=0.10)
        yank = ease_out_back(clamp((t - b["k"]) / 0.4))
        dxx = DX - 40 * clamp((t - b["p"]) / 0.4)                 # she steps back
        _contact_shadow(ctx, dxx, FEET, rx=100, a=0.5)
        _contact_shadow(ctx, UX, FEET, rx=110, a=0.5)
        lean = 0.10 * yank
        dushasan(ctx, UX, DY, US, t, pose="pull" if t >= b["k"] - 0.2 else "stand", flip=True, lean=lean)
        if t >= b["k"] - 0.2:
            wx, wy = draupadi_waist(dxx, DY, DS)
            hx, hy = dushasan_hands(UX, DY, US, flip=True, lean=lean)
            saree_stream(ctx, wx, wy, lerp(wx + 40, hx, yank), lerp(wy, hy, yank), t, flow=1.0)
        draupadi(ctx, dxx, DY, DS, t, pose="clutch" if t >= b["p"] - 0.3 else "stand")
        _film_grain(ctx, t)


class Jhuke(Cued):
    def beats(self, d):
        return {"j": self.cue("JHUKA", d * 0.35), "a": self.cue("AKELI", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["j"], "soft_thud"), (b["a"], "tock")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _sabha_bg(ctx, t)
        floating_krishna(ctx, 540, 820, 0.42, t, a=0.10)
        row = ((190, "yud"), (890, "arjun"))
        for i, (x, who) in enumerate(row):
            u = ease_in_out(clamp((t - b["j"] - i * 0.25) / 0.45))
            s, yb = 0.58, 1000
            if who == "yud":
                fn = (lambda x=x: warrior_char(ctx, x, yb, s, t, who="yudhishthir", pose="stand"))
            elif who == "arjun":
                fn = (lambda x=x: warrior_archer(ctx, x, yb + 8, s, t, who="arjun", pose="stand", mood="sad"))
            bowed(ctx, fn, x, yb - 735 * s, u, s)
        # Draupadi alone in the foreground, light narrowing on her
        alone = clamp((t - b["a"]) / 0.6)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        rgba(ctx, hexc("#000000"), 0.35 * alone)
        ctx.fill()
        glow(ctx, 540, 760, 300, hexc("#FFCDD2"), 0.25 + 0.2 * alone)
        _contact_shadow(ctx, 540, FEET + 40, rx=100, a=0.5)
        draupadi(ctx, 540, FEET + 50, 0.84, t, pose="clutch")
        _film_grain(ctx, t)


class Ruke(Cued):
    def beats(self, d):
        return {"r": self.cue("RUKE", d * 0.75)}

    def events(self, d):
        return [(self.beats(d)["r"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        # Left half: Draupadi in the red sabha
        ctx.save()
        ctx.rectangle(-80, -80, 540 + 80, H + 160)
        ctx.clip()
        _sabha_bg(ctx, t)
        _contact_shadow(ctx, 270, FEET, rx=95, a=0.5)
        strain = 4 * math.sin(t * 20)
        draupadi(ctx, 270 + strain, DY, 0.76, t, pose="clutch")
        ctx.restore()
        # Right half: Shri Krishna waiting
        ctx.save()
        ctx.rectangle(540, -80, W, H + 160)
        ctx.clip()
        _divine_bg(ctx, t)
        _rim_edge(ctx, 810, 740, 300, GOLD_A, 0.30)
        _contact_shadow(ctx, 810, FEET, rx=100, a=0.40)
        adult_krishna(ctx, 810, MAN_Y - 80, 0.76, t, pose="flute", flip=True, face="sundar")
        ctx.restore()
        # Golden seam between the two worlds, pulsing on "ruke"
        p = clamp((t - b["r"]) / 0.6)
        line(ctx, [(540, -80), (540, H + 80)], GOLD_A, 6 + 6 * p, a=0.8)
        glow(ctx, 540, 760, 160, GOLD_A, 0.3 + 0.3 * p)
        _film_grain(ctx, t)


class Pukara(Cued):
    def beats(self, d):
        return {"h": self.cue("HAATH", d * 0.25), "g": self.cue("GOVIND", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["h"], "whoosh"), (b["g"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        up = t >= b["h"]
        beam = ease_in_out(clamp((t - b["g"]) / 0.6))
        ctx.save()
        z = 1.18 + 0.04 * clamp(t / max(d, 0.5))
        ctx.translate(420, 900)
        ctx.scale(z, z)
        ctx.translate(-420, -900)
        _sabha_bg(ctx, t, gold=0.3 * beam)
        if beam > 0:                                           # golden beam from above
            ctx.move_to(330, -100)
            ctx.line_to(510, -100)
            ctx.line_to(620, FEET)
            ctx.line_to(220, FEET)
            ctx.close_path()
            rgba(ctx, GOLD_A, 0.22 * beam)
            ctx.fill()
        _contact_shadow(ctx, 420, FEET, rx=100, a=0.45)
        if up:
            # the pallu slips out of her hands towards Dushasan (off-screen right)
            wx, wy = draupadi_waist(420, DY, DS)
            saree_stream(ctx, wx, wy, 1180, wy - 60, t, flow=1.2)
        draupadi(ctx, 420, DY, DS, t, pose="surrender" if up else "clutch", aura=beam)
        sparkle_burst(ctx, 420, 360, beam, n=16, r=260)
        ctx.restore()
        _film_grain(ctx, t)


class Chamatkar(Cued):
    def beats(self, d):
        return {"b": self.cue("BADHI", d * 0.3), "t": self.cue("BAITH", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(b["b"], "shimmer"), (b["t"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        m = clamp((t - b["b"] + 0.3) / 0.5)
        sink = ease_in_out(clamp((t - b["t"] + 0.15) / 0.55))
        _sabha_bg(ctx, t, gold=0.4)
        floating_krishna(ctx, 150, 900, 0.62, t, a=0.4 + 0.3 * m)
        _contact_shadow(ctx, DX, FEET, rx=100, a=0.45)
        _contact_shadow(ctx, UX, FEET, rx=120, a=0.45)
        heap = lerp(0.25, 1.0, clamp((t - b["b"]) / max(b["t"] - b["b"], 0.5)))
        saree_heap(ctx, UX - 60, FEET - 4, heap, t)
        lean = 0.10 * (1 - sink)
        dushasan(ctx, UX, DY, US, t, pose="pull" if sink < 0.2 else "tired", flip=True, k=1.0 - sink, lean=lean)
        wx, wy = draupadi_waist(DX, DY, DS)
        hx, hy = dushasan_hands(UX, DY, US, flip=True, lean=lean)
        if sink > 0.2:                                          # his hands dropped: the saree falls to the heap
            hx, hy = lerp(hx, UX - 60, sink), lerp(hy, FEET - 40, sink)
        saree_stream(ctx, wx, wy, hx, hy, t, flow=2.2 * (1 - 0.6 * sink), miracle=m)
        draupadi(ctx, DX, DY, DS, t, pose="surrender", aura=0.8)
        sparkle_burst(ctx, (wx + hx) / 2, (wy + hy) / 2, m, n=18, r=300)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"s": self.cue("SAWAAL", d * 0.6)}

    def events(self, d):
        return [(0.1, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _sabha_bg(ctx, t, gold=0.6)
        dawn_wash(ctx, 0.6, GOLD_A, 0.12)
        saree_heap(ctx, 930, FEET - 4, 1.0, t)
        _rim_edge(ctx, 620, 740, 330, GOLD_A, 0.42)
        _contact_shadow(ctx, 270, FEET, rx=95, a=0.45)
        _contact_shadow(ctx, 640, FEET, rx=110, a=0.40)
        draupadi(ctx, 270, DY, 0.76, t, pose="namaste", aura=0.5)
        adult_krishna(ctx, 650, MAN_Y - 80, 0.82, t, pose="bless", flip=True, face="sundar")
        sparkle_burst(ctx, 650, 560, clamp((t - b["s"]) / 0.7), n=12, r=240)
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            _hook_frame(ctx, 0.0)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Hook, Kheecha, Jhuke, Ruke, Pukara, Chamatkar, Loop]
SCENE_CLASSES = {"hook": Hook, "kheecha": Kheecha, "jhuke": Jhuke, "ruke": Ruke, "pukara": Pukara,
                 "chamatkar": Chamatkar, "loop": Loop}

UPLOAD = {
    "titles": [
        "Draupadi Ki Pukar Par Kanha Der Se Kyun Aaye? #shorts",
        "Jab Tak Draupadi Ne Saree Pakdi, Kanha Nahi Aaye... Kyun? #shorts",
        "Cheerharan Mein Krishna Ne Itni Der Kyun Ki? | Mahabharat Rahasya #shorts",
    ],
    "thumb_text": "KANHA DER SE KYUN AAYE?",
    "queries": ["draupadi cheerharan krishna der se kyun aaye", "draupadi ki pukar krishna",
                "cheerharan rahasya mahabharat"],
    "description": (
        "Draupadi cheerharan: Draupadi ki pukar par Krishna der se kyun aaye? "
        "Bhari sabha mein Dushasan ne Draupadi ki saree kheenchi aur bade bade yoddha sir jhukaye baithe rahe. "
        "Draupadi ne Kanha ko pukara, phir bhi Kanha turant kyun nahi aaye? Kathavachak parampara kehti hai: jab tak "
        "Draupadi apne haathon se saree pakde rahi, Kanha ruke rahe. Jaise hi usne dono haath jodkar Govind ko "
        "pukara, saree kabhi khatam nahi hui aur Dushasan thakkar baith gaya (Mahabharat, Sabha Parva).\n\n"
        "Note: 'haath chhodne' wali seekh lokpriya katha parampara se hai, Mahabharat ke kisi ek shlok se nahi.\n\n"
        "Comment mein apna jawab aur 'Jai Shri Krishna' zaroor likhein!\n\n"
        "#Shorts #Mahabharat #ShriKrishna #Draupadi #DivyaRahasya #JaiShriKrishna"
    ),
    "tags": [
        "draupadi cheerharan", "krishna draupadi", "kanha der se kyun aaye", "mahabharat rahasya",
        "sabha parva", "govind", "divya rahasya", "jai shri krishna",
    ],
    "hashtags": ["#Shorts", "#Mahabharat", "#DivyaRahasya"],
    "pinned_comment": (
        "Aapki rai kya hai: Kanha ne der ki, ya Draupadi ka poora samarpan abhi baaki tha? 🙏 "
        "Apna jawab likho, saath mein 'Jai Shri Krishna'!"
    ),
}


def thumbnail(ctx):
    _hook_frame(ctx, 0.5)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(0.75, 0, 0, 0, 0.55)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("KANHA DER SE", 205, 124, (1.0, 1.0, 1.0), 15)
    big("KYUN AAYE?", 345, 138, GOLD_A, 20)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
