"""Ek Raat Ke Liye Laute: Vyas calls the dead of Kurukshetra out of the Ganga (~35 s, 9 scenes). PAPER CUT-OUT.

Slot: Sat 2 Jan 2027. Script given in chat 29 Dec 2026.

  1. hook    - Night river: shapes of light far out on the water; LAUT: they come nearer, a hand reaches for them
  2. barson  - The old battlefield, grass through a broken wheel, flowers in a helmet: 16 saal baad
  3. kinara  - Dhritarashtra, Gandhari, Kunti on the ghat; SABKI: Kunti's face, one tear
  4. vyas    - Vyas waist-deep in the river, arms raised, the water starts to glow
  5. laute   - PAANI: the river boils with light; KARNA, ABHIMANYU, DRAUPADI's five sons rise one after another
  6. shanti  - Duryodhan and Bhima face to face; their maces slip from their hands into the water
  7. gale    - Arjun and Karna embrace in gold light, the others behind them
  8. subah   - Dawn: they walk back into the river and turn into light; the ghat is empty
  9. sawaal  - One lamp on the water: whom would you meet?
"""

import math
from pathlib import Path
import random
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.devta import gem
from core.engine import circle, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_24_himmat import DHRITA_SKIN, gada
from kathas.geeta_niyam_27_man import VY_ROBE
from kathas.krishna_dwarka_doobi import _veil, head_gandhari  # noqa: F401  (registers "gandhari")

# ============================================================ settings
TOPIC = "EK RAAT KE LIYE LAUTE KARNA ABHIMANYU VYAS GANGA PUTRADARSHAN PARVA"
OUTPUTS = {"edge": "ek_raat_ganga_short.mp4", "files": "ek_raat_ganga_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 66
MUSIC_SEED = 3005
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
END_HOLD = 0.9             # the closing question stays readable
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42      # ~30-35 s planned; a slow take may run longer
LENGTH_TEST_WORDS = 110


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Mahabharata, Asramavasika Parva, Section 32 (tr. K. M. Ganguli, Project Gutenberg ebook 15477, read 29 Dec 2026): Vyasa, bathing in the "
    "Bhagirathi, summons the slain warriors; Karna, Duryodhana, the son of Subhadra and the sons of Draupadi rise, 'free from all "
    "animosity and pride, and divested of wrath and jealousy'.",
    "Same, Section 33: 'the sons of Pandu approached Karna, O monarch, and became reconciled with him'; they were together 'for one night', "
    "then, 'embracing one another and taking one another's leave', plunged into the river and disappeared.",
    "Same, Section 29: 'sixteen years have passed over the head of this king grieving for his sons' (the label 16 SAAL BAAD).",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Night river: figures of light come nearer over the water, a hand reaches out",
     "vo": [("open", [("सोचिए, जिन्हें आप खो चुके हैं,", "SOCHIYE, JINHEN AAP KHO CHUKE HAIN,"),
                      ("वे एक रात के लिए लौट आएं।", "WE EK RAAT KE LIYE LAUT AAYEN.")], 0.12)]},
    {"key": "barson", "text": "", "visual": "The old battlefield, grass through a broken wheel, flowers in a helmet",
     "vo": [("tell", [("महाभारत के युद्ध के,", "MAHABHARAT KE YUDDH KE,"), ("बरसों बाद, यही हुआ।", "BARSON BAAD, YAHI HUA.")], 0.10)]},
    {"key": "kinara", "text": "", "visual": "Dhritarashtra, Gandhari and Kunti on the ghat; Kunti's tear",
     "vo": [("low", [("गंगा का किनारा।", "GANGA KA KINARA."), ("धृतराष्ट्र, गांधारी, कुंती।", "DHRITARASHTRA, GANDHARI, KUNTI."),
                     ("सबकी आंखों में, एक ही दर्द।", "SABKI AANKHON MEIN, EK HI DARD.")], 0.12)]},
    {"key": "vyas", "text": "", "visual": "Vyas waist-deep in the river with raised arms, the water starts to glow",
     "vo": [("build", [("तब महर्षि व्यास ने,", "TAB MAHARSHI VYAS NE,"), ("युद्ध में खोए वीरों को पुकारा।", "YUDDH MEIN KHOYE VEERON KO PUKAARA.")], 0.12)]},
    {"key": "laute", "text": "", "visual": "The river boils with light; Karna, Abhimanyu and Draupadi's five sons rise",
     "vo": [("awe", [("पानी कांपा।", "PAANI KAANPA."), ("कर्ण आए।", "KARNA AAYE."), ("अभिमन्यु आए।", "ABHIMANYU AAYE."),
                     ("द्रौपदी के पांचों बेटे आए।", "DRAUPADI KE PAANCHON BETE AAYE.")], 0.12)]},
    {"key": "shanti", "text": "", "visual": "Duryodhan and Bhima let their maces fall into the water",
     "vo": [("low", [("अब न कोई शत्रु था,", "AB NA KOI SHATRU THA,"), ("न कोई क्रोध।", "NA KOI KRODH.")], 0.12)]},
    {"key": "gale", "text": "", "visual": "Arjun and Karna embrace in gold light",
     "vo": [("warm", [("जो कभी लड़े थे,", "JO KABHI LADE THE,"), ("वे गले मिल रहे थे।", "WE GALE MIL RAHE THE.")], 0.12)]},
    {"key": "subah", "text": "", "visual": "Dawn: they walk back into the river and turn into light; the ghat is empty",
     "vo": [("low", [("फिर रात बीती।", "PHIR RAAT BEETI."), ("और सब, लौट गए।", "AUR SAB, LAUT GAYE.")], 0.16)]},
    {"key": "sawaal", "text": "", "visual": "One lamp set afloat on the river: whom would you meet",
     "vo": [("ask", [("अगर आपको ऐसी एक रात मिले,", "AGAR AAPKO AISI EK RAAT MILE,"), ("तो आप किससे मिलेंगे?", "TO AAP KISSE MILENGE?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"KARNA": GOLD_A, "ABHIMANYU": GOLD_A, "GANGA": hexc("#82C4FF"), "VYAS": GOLD_A})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast (keys suffixed _rg: CAST/HEADS are global)
KU_SKIN = (hexc("#EFC29A"), hexc("#C48A60"), hexc("#6E442A"))
KU_SARI = (hexc("#FFFDF4"), hexc("#F0E6CC"), hexc("#A8966C"))
KU_BL = (hexc("#FBF2DC"), hexc("#DCCBA2"), hexc("#8A764C"))
AB_SKIN = (hexc("#F6CCA2"), hexc("#D2966A"), hexc("#7A4A2A"))
SONS = ((hexc("#8AD8C0"), hexc("#1E8A74"), hexc("#063A34")), (hexc("#FFB08A"), hexc("#D85A34"), hexc("#5E1A0A")),
        (hexc("#A8C0FF"), hexc("#3E60C8"), hexc("#101E5A")), (hexc("#FFD87A"), hexc("#D8982A"), hexc("#6A4006")),
        (hexc("#E0A0E8"), hexc("#94409E"), hexc("#3A0E44")))
VAN_ROBE = (hexc("#E8C89A"), hexc("#B0824A"), hexc("#4E3214"))         # bark-brown forest cloth
p.MOODS.setdefault("hollow", (0.42, 0.0, 6.0, 0.0, 0.0, 2.4))


def head_dhrita_van(ctx, t):
    """Dhritarashtra the forest hermit: no crown, white hair in a knot, closed lids, long white beard."""
    light, base, dark = DHRITA_SKIN
    for d in (-1, 1):
        form(ctx, [(d * 6, -12), (d * 33, -12), (d * 33, 9), (d * 6, 9)], mix(base, light, 0.6), mix(base, dark, 0.15), (0, -12), (0, 9), k=0.3, w=0)
        ctx.move_to(d * 8, 1)
        ctx.curve_to(d * 14, 6, d * 26, 6, d * 31, 0)
        stroke(ctx, hexc("#2A1410"), 2.6)
    hi, lo = hexc("#FFFFFF"), hexc("#9A98A8")
    m.white_beard(ctx)
    form(ctx, [(-48, -4), (-54, -40), (-38, -74), (0, -88), (38, -74), (54, -40), (48, -4), (40, -30), (20, -46), (0, -50), (-20, -46), (-40, -30)], hi, lo, (-40, -86), (44, -10), k=0.15, w=1.1)
    form(ctx, [(-24, -80), (-28, -106), (0, -122), (28, -106), (24, -80)], hi, lo, (-24, -120), (26, -80), k=0.2, w=1.1)
    line(ctx, [(-22, -84), (22, -84)], hexc("#8A4A1E"), 6)


def head_kunti(ctx, t):
    """Kunti in old age: grey hair under a cream pallu with an ochre edge."""
    _veil(ctx, KU_SARI, hexc("#C8842A"), hexc("#A8A2A4"), hexc("#4E484C"), sindoor=False, bindi=False)
    for d in (-1, 1):
        for y0 in (10, 16):
            ctx.move_to(d * 26, y0)
            ctx.curve_to(d * 32, y0 + 3, d * 36, y0 + 2, d * 40, y0 - 2)
            stroke(ctx, KU_SKIN[2], 1.1, 0.35)


def _raj_baal(ctx, stone, h):
    hi, lo = hexc("#3A2A26"), hexc("#0E0808")
    for d in (-1, 1):
        form(ctx, [(d * 34, -44), (d * 53, -30), (d * 57, 4), (d * 62, 40), (d * 54, 62), (d * 44, 50), (d * 44, 8)], hi, lo, (-60, -40), (60, 60), w=1)
        circle(ctx, d * 49, 22, 5, GOLD_L)
        gem(ctx, d * 49, 33, 4, hexc(stone))
    m.fringe(ctx, hi, lo)
    line(ctx, [(0, -38), (0, -22)], hexc("#D81E2A"), 4)
    m.mukut(ctx, h=h, stone=stone)


p.CAST.update({"dhrita_rg": (DHRITA_SKIN, p.SARI, p.BLOUSE), "kunti_rg": (KU_SKIN, KU_SARI, KU_BL), "abhi_rg": (AB_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"dhrita_rg": head_dhrita_van, "kunti_rg": head_kunti, "abhi_rg": lambda c, t: _raj_baal(c, "#2E7EDC", 120)})
for _i in range(5):
    p.CAST[f"putra{_i}_rg"] = (AB_SKIN, p.SARI, p.BLOUSE)
    p.HEADS[f"putra{_i}_rg"] = lambda c, t, i=_i: _raj_baal(c, ("#2E9E74", "#D8323E", "#2E7EDC", "#E8A020", "#9A3EC8")[i], 92)
p.WOMEN.add("kunti_rg")

REST = ((-126, -570), (-110, -464), (126, -570), (110, -464))
PUKAAR = ((-160, -760), (-150, -930), (160, -760), (150, -930))         # both arms to the sky
KHULE = ((-170, -610), (-240, -540), (170, -610), (240, -540))          # open arms, coming back
GOD = ((-128, -560), (-46, -470), (128, -560), (46, -470))              # hands idle in the lap


def abhimanyu(ctx, x, s, t, mood="smile", joints=REST, feet=FG, flip=False, look=(0, 0)):
    def front(c):
        m.belt(c, half=62)
        m.haar(c, 46, 9, beads=9)
        m.haar(c, 78, 6, beads=13)
    purush(ctx, x, feet, s, t, "abhi_rg", mood=mood, robe=(hexc("#FFE08A"), hexc("#E8A01E"), hexc("#7A4404")), border=hexc("#1E6AB8"), joints=joints, kinds=("open", "open"),
           flip=flip, front=front, look=look)


def putra(ctx, i, x, s, t, mood="smile", joints=REST, feet=FG):
    def front(c):
        m.haar(c, 46, 8, beads=9)
        m.belt(c, half=60)
    purush(ctx, x, feet, s, t, f"putra{i}_rg", mood=mood, robe=SONS[i], border=GOLD_L, joints=joints, front=front)


def veer(ctx, x, s, t, who="arjun", mood="calm", joints=None, kinds=("open", "open"), feet=FG, flip=False, **kw):
    """The murti warrior rig (Arjun, Karna) with free arms: joints = (elbow, wrist, elbow, wrist), screen left arm first; None skips an arm."""
    if joints is None:
        m.arjun(ctx, x, feet, s, t, mood=mood, who=who, flip=flip, pose=kw.pop("pose", "stand"), **kw)
        return
    base, n = m.arm, [0]

    def arm(c, sh, el, wr, skin, **k):
        i = n[0] % 2
        n[0] += 1
        if joints[2 * i] is None:
            return
        k.update(kind=kinds[i], side=-1 if i == 0 else 1)
        base(c, sh, joints[2 * i], joints[2 * i + 1], skin, **k)
    m.arm = arm
    try:
        m.arjun(ctx, x, feet, s, t, mood=mood, who=who, flip=flip, pose="stand", **kw)
    finally:
        m.arm = base


def baanh(ctx, x, feet, s, sh, el, wr, kind="open", side=1):
    """One warrior arm on its own, over another figure (the arm of the embrace)."""
    ctx.save()
    ctx.translate(x, feet)
    ctx.scale(s, s)
    m.arm(ctx, sh, el, wr, m.WARM, kind=kind, side=side)
    ctx.restore()


def jhuk(ctx, x, feet, ang, fn):
    """Draw fn leaning by ang about the feet."""
    ctx.save()
    ctx.translate(x, feet)
    ctx.rotate(ang)
    ctx.translate(-x, -feet)
    fn()
    ctx.restore()


def dhrita(ctx, x, s, t, mood="hollow", feet=FG):
    purush(ctx, x, feet, s, t, "dhrita_rg", mood=mood, robe=VAN_ROBE, border=hexc("#6A3A14"), joints=GOD, down=True)


def nari(ctx, x, s, t, who, mood="hollow", joints=NAMASTE, feet=FG, sit=False, **kw):
    old = p.rrect
    p.rrect = lambda c, *a: c.new_path()                     # widows: the rig's red and gold bangles are left out
    try:
        p.maa(ctx, x, feet + (m.SIT * s if sit else 0), s, t, pose="stand", who=who, mood=mood, joints=joints, sit=sit, **kw)
    finally:
        p.rrect = old


def vyas(ctx, x, s, t, joints=PUKAAR, feet=FG, mood="calm"):
    purush(ctx, x, feet, s, t, "vyas27", mood=mood, robe=VY_ROBE, border=hexc("#C8641E"), joints=joints, kinds=("open", "open"))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 330 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - 1130 * s, 2 * w, 1130 * s + 60))


def jyoti(ctx, fn, a=1.0, col="#FFF0B8", rim="#FFB84A"):
    """Any figure as a shape of light: no face, a soft burning edge."""
    ctx.push_group()
    m.silhouette(ctx, fn, hexc(col), rim=hexc(rim), dx=-6, dy=-5)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def dim(ctx, a, col=(0.01, 0.02, 0.08)):
    ctx.set_source_rgba(*col, a)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


# ============================================================ paper worlds
NIGHT, DAWN = ("#050A24", "#0C1C46", "#1A3C6A", "#2E6A84"), ("#4A5A9A", "#B07AA0", "#F6A880", "#FFE2A8")


SONA = ("#1C0C3C", "#4A1A58", "#A03A54", "#F08A3A")           # the night when the river burns gold


def _garam(lit):
    """0..1: how far the blue night has turned to purple and gold."""
    u = clamp((lit - 0.3) / 0.4)
    return u * u * (3 - 2 * u)


def aakash(ctx, tq, dawn=0.0, seed=501, lit=0.0):
    g = _garam(lit)
    pc.paper_sky(ctx, tuple(mix(mix(hexc(a), hexc(c), g), hexc(b), dawn) for a, b, c in zip(NIGHT, DAWN, SONA)), seed=seed, top=120, span=880)
    r = random.Random(seed)
    if dawn < 0.8:
        for k in range(70):
            circle(ctx, r.uniform(-60, W + 60), r.uniform(40, 880), r.uniform(1.4, 4), (1, 0.98, 0.9), (0.45 + 0.4 * math.sin(tq * 2.2 + k)) * (1 - dawn))
        glow(ctx, 820, 600, 300, hexc("#DCEBFF"), 0.55 * (1 - dawn))
        pc.disc(ctx, 820, 600, 82, mix(hexc("#F6F4E4"), hexc("#FFE6C0"), dawn), a=1 - dawn)
    if dawn > 0:
        glow(ctx, 540, 1000, 560, hexc("#FFD27A"), 0.9 * dawn)
        pc.disc(ctx, 540, lerp(1160, 960, dawn), 110, "#FFE9A8")
    pc.torn_layer(ctx, 1000, mix(mix(hexc("#0E2A4A"), hexc("#5A1E4E"), g), hexc("#8A6A9A"), dawn), seed=seed + 1, amp=44, wave=0.005, jag=4)


def ganga(ctx, tq, y=1080, n=7, lit=0.0, dawn=0.0, seed=510, a=1.0):
    """The river: torn wave layers from y down; lit 0..1 = golden light coming up through it."""
    top, bot = mix(hexc("#1E5A7A"), hexc("#E8A890"), dawn), mix(hexc("#061630"), hexc("#5A5A92"), dawn)
    for k in range(n):
        yy = y + (H - y + 80) * (k / n) ** 1.2
        c = mix(mix(top, bot, k / n), mix(hexc("#FFB848"), hexc("#7A2A4E"), (k / n) ** 0.8), _garam(lit))
        pc.torn_layer(ctx, yy + 6 * math.sin(tq * 1.8 + k * 1.3), c, seed=seed + k, amp=9 + 9 * lit, wave=0.016, jag=2, shadow=0.24)
    r = random.Random(seed + 40)
    for k in range(34):
        x, yy = r.uniform(-60, W + 60), r.uniform(y + 24, H)
        w = (18 + 30 * (0.5 + 0.5 * math.sin(tq * 2.6 + k))) * (0.6 + (yy - y) / 700)
        line(ctx, [(x - w, yy), (x + w, yy)], mix(hexc("#A8E0F0"), hexc("#FFF0B0"), max(lit, dawn)), 4, 0.3 + 0.35 * lit)


def samne_paani(ctx, tq, y, lit=0.0, dawn=0.0, seed=560):
    """The water in front of whoever stands in it."""
    for k in range(4):
        c = mix(mix(hexc("#1A4E70"), hexc("#D08A8A"), dawn), mix(hexc("#081C3A"), hexc("#6A5A8A"), dawn), k / 4)
        pc.torn_layer(ctx, y + 90 * k + 8 * math.sin(tq * 2.2 + k), mix(c, mix(hexc("#D8703A"), hexc("#4A1840"), k / 3), _garam(lit)), seed=seed + k, amp=12 + 14 * lit, wave=0.018, jag=2, shadow=0.28)


def lehren(ctx, x, y, r, tq, a=1.0, col="#FFF0B8"):
    """Rings spreading from where a body breaks the water."""
    for k in range(3):
        q = (tq * 0.8 + k / 3) % 1
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(r * (0.4 + q), r * 0.18 * (0.4 + q))
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        stroke(ctx, hexc(col), 6, a * (1 - q))


def ghat_seedhi(ctx, y=1500, dawn=0.0, seed=570):
    """Stone steps down to the river, in the foreground."""
    for k in range(4):
        pc.torn_layer(ctx, y + 104 * k, mix(mix(hexc("#5A5A8A"), hexc("#D8A890"), dawn), mix(hexc("#1E1C40"), hexc("#7A5A6A"), dawn), k / 3), seed=seed + k, amp=3, jag=2, shadow=0.45)


def purana_ran(ctx, tq):
    """Kurukshetra sixteen years on: a quiet green dusk, grass over broken spears."""
    pc.paper_sky(ctx, ("#2A2E5A", "#5A5A8A", "#C88A8A", "#F6CC9A"), seed=521, top=120, span=880)
    glow(ctx, 260, 940, 380, hexc("#FFE0A8"), 0.6)
    pc.disc(ctx, 260, 940, 74, "#FFEBC0")
    pc.torn_layer(ctx, 1040, "#5A6A7A", seed=522, amp=34, jag=4)
    r = random.Random(523)
    for k in range(9):
        x, an = r.uniform(20, 1060), r.uniform(-0.5, 0.5)
        ln = r.uniform(130, 250)
        line(ctx, [(x, 1180), (x + ln * math.sin(an), 1180 - ln * math.cos(an))], hexc("#3A3040"), 8)
    pc.torn_layer(ctx, 1160, "#5A8A5E", seed=524, amp=18, jag=4)
    pc.torn_layer(ctx, 1380, "#3E6E48", seed=525, amp=14, jag=4)


def ghaas(ctx, tq, y0, y1, n, seed):
    r = random.Random(seed)
    for k in range(n):
        x, y, h = r.uniform(-40, W + 40), r.uniform(y0, y1), r.uniform(60, 130)
        b = 14 * math.sin(tq * 1.8 + x * 0.01)
        ctx.move_to(x, y)
        ctx.curve_to(x, y - h * 0.5, x + b, y - h * 0.8, x + b * 1.6, y - h)
        stroke(ctx, hexc(("#8AC07A", "#2A5434", "#5E9A5A")[k % 3]), 7)
        if k % 6 == 0:
            for j in range(5):
                an = j * math.tau / 5
                circle(ctx, x + b * 1.6 + 11 * math.cos(an), y - h + 11 * math.sin(an), 9, hexc("#FFE6F0") if k % 12 else hexc("#FFD24A"))
            circle(ctx, x + b * 1.6, y - h, 7, hexc("#E8842A"))


def pahiya(ctx, x, y, r):
    """A chariot wheel half sunk in the ground, two spokes gone."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.22)
    for rr, w, c in ((r, 40, "#4A2C18"), (r, 26, "#8A5A30"), (r - 26, 6, "#C89A50")):
        ctx.new_sub_path()
        ctx.arc(0, 0, rr, 0, math.tau)
        stroke(ctx, hexc(c), w)
    for k in range(10):
        if k in (2, 7):
            continue
        an = k * math.tau / 10
        line(ctx, [(0, 0), (r * math.cos(an), r * math.sin(an))], hexc("#6A4022"), 20)
    circle(ctx, 0, 0, 46, hexc("#4A2C18"))
    circle(ctx, 0, 0, 34, hexc("#B8803A"))
    ctx.restore()


def top_kavach(ctx, x, y, s):
    """A warrior's helmet lying tilted in the grass, flowers growing round it and out of the crack."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def phool(fx, fy, r, k):
        for j in range(5):
            aa = j * math.tau / 5 + k
            circle(ctx, fx + r * math.cos(aa), fy + r * math.sin(aa), r * 0.82, hexc("#FFF4F8") if k % 2 else hexc("#FF9AB8"))
        circle(ctx, fx, fy, r * 0.62, hexc("#FFC83A"))
    for k, (fx, fy) in enumerate(((-168, -92), (-128, -150), (150, -120), (186, -50))):
        line(ctx, [(fx * 0.7, 90), (fx, fy)], hexc("#4E8A4A"), 7)
        phool(fx, fy, 19, k)
    ctx.save()
    ctx.rotate(-0.30)
    line(ctx, [(0, -150), (0, -214)], hexc("#8A5A1E"), 15)                      # the plume spike
    form(ctx, [(-13, -196), (0, -250), (13, -196), (0, -184)], GOLD_L, GOLD_D, (-12, -240), (12, -190), k=0.1, w=1.4)
    form(ctx, [(-126, 84), (-112, 10), (112, 10), (126, 84), (60, 104), (-60, 104)], hexc("#8A92A8"), hexc("#2E3448"), (-110, 0), (120, 90), k=0.06, w=2)
    for j in range(4):                                                          # mail over the neck
        for i in range(13):
            ctx.new_sub_path()
            ctx.arc(-108 + 18 * i + 9 * (j % 2), 30 + 18 * j, 8, 0, math.pi)
            stroke(ctx, hexc("#C8D0E0"), 2.4, 0.7)
    form(ctx, [(-118, 10), (-112, -70), (-66, -134), (0, -160), (66, -134), (112, -70), (118, 10)], hexc("#E8C47A"), hexc("#6A4212"), (-100, -130), (110, 10), k=0.14, w=2.2,
         blobs=[(-46, -88, 26, 44, (1, 1, 0.92), 0.6)])
    for d in (-1, 0, 1):
        ctx.move_to(d * 74, 0)
        ctx.curve_to(d * 72, -70, d * 40, -124, 0, -154)
        stroke(ctx, hexc("#7A4E18"), 5, 0.8)
    form(ctx, [(-128, -12), (128, -12), (126, 24), (-126, 24)], hexc("#F6D68A"), hexc("#94601C"), (-120, 0), (120, 0), k=0.04, w=2)
    for k in range(7):
        gem(ctx, -102 + 34 * k, 6, 7, hexc("#C81E3A") if k % 2 else hexc("#2E7EDC"))
    line(ctx, [(52, -128), (38, -98), (58, -76), (44, -44)], hexc("#2A1808"), 7)  # the blow that ended it
    ctx.restore()
    line(ctx, [(16, -84), (40, -160)], hexc("#4E8A4A"), 7)
    phool(42, -168, 20, 1)
    ctx.restore()


def haath_aage(ctx, x, y, s, tq):
    """The viewer's own arm reaching into the picture from below."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    skin = m.WARM
    m.tube(ctx, [(120, 330), (60, 160), (0, 0)], [54, 42, 26], skin, 16, 2)
    m.hand(ctx, 0, 0, -0.32 + 0.05 * math.sin(tq * 3), skin, "open", 2.5, -1)
    form(ctx, [(20, 200), (120, 150), (220, 340), (60, 380)], hexc("#7A8AC8"), hexc("#28305E"), (20, 200), (200, 340), k=0.08, w=2)
    ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: far figures of light on a dark river; LAUT: they are near, and a hand goes out to them."""

    def beats(self, d):
        return {"l": self.cue("LAUT", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "shimmer"), (b["l"], "shankh"), (b["l"] + 0.4, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        near = _ease((tq - b["l"] + 0.2) / 1.3)
        ctx.save()
        pc.cam(ctx, 540, 1080, lerp(1.0, 1.10, clamp(tq / d)), k=0.2)
        aakash(ctx, tq, lit=0.7 * near)
        ganga(ctx, tq, 1060, lit=0.7 * near)
        y, s = lerp(1290, 1600, near), lerp(0.60, 0.94, near) + 0.03 * tq / d
        glow(ctx, 540, y - 480 * s, 620 * s, hexc("#FFD27A"), 0.75)
        jyoti(ctx, lambda: (circle(ctx, 540 + 330 * s, y - 760 * s, 66 * s, (1, 1, 1)), nari(ctx, 540 - 330 * s, s * 0.88, tq, "kunti_rg", feet=y), veer(ctx, 540 + 330 * s, s * 0.98, tq, "karna", feet=y),
                            nari(ctx, 540, s * 0.96, tq, "gandhari", joints=KHULE, feet=y + 14)), a=0.97)
        samne_paani(ctx, tq, y - 60 * s, lit=0.7 * near)
        lehren(ctx, 540, y - 30, 380 * s, tq)
        if near > 0:
            haath_aage(ctx, lerp(860, 700, near), lerp(2100, 1470, near), 1.25, tq)
        ctx.restore()
        pc.bits(ctx, tq, n=22, seed=52, cols=("#FFE9A8", "#FFD27A", "#FFF8E0"), fall=-70, drift=40, size=(4, 11))
        pc.label(ctx, 540, 320, ["JO", "KHO", "GAYE..."], t + 0.3, red=("KHO",), size=128, seed=1)
        pc.label(ctx, 540, 480, ["1", "RAAT", "KE", "LIYE"], t - b["l"], red=("1", "RAAT"), size=112, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Barson(Cued):
    """Grass and flowers over the war; BARSON: the camera finds the helmet."""

    def beats(self, d):
        return {"b": self.cue("BARSON", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        z = _ease((tq - b["b"]) / 0.9)
        ctx.save()
        pc.cam(ctx, lerp(540, 690, z), lerp(1140, 1330, z), lerp(1.02, 1.28, z) + 0.03 * tq / d, k=0.5, ay=1130)
        purana_ran(ctx, tq)
        pc.cutout(ctx, lambda: pahiya(ctx, 280, 1300, 270), edge=6)
        pc.torn_layer(ctx, 1450, "#34603E", seed=526, amp=16, jag=4, shadow=0.35)
        ghaas(ctx, tq, 1440, 1560, 46, 527)
        pc.cutout(ctx, lambda: top_kavach(ctx, 770, 1500, 1.45), edge=6)
        ghaas(ctx, tq, 1640, 1960, 60, 528)
        ctx.restore()
        pc.bits(ctx, tq, n=16, seed=53, cols=("#FFE6F0", "#FFD24A", "#FFF8E0"), fall=60, drift=60, size=(7, 13))
        pc.label(ctx, 540, 320, ["YUDDH", "KE"], t - 0.02, red=("YUDDH",), size=128, seed=3)
        pc.label(ctx, 540, 480, ["16", "SAAL", "BAAD"], t - b["b"], red=("16",), size=128, bg="#FFF2D0", seed=4)
        pc.tear_in(ctx, t, col="#0C1C46")
        pc.grain(ctx)


class Kinara(Cued):
    """The three who lost everything sit by one lamp; SABKI: Kunti's face and a tear."""

    def beats(self, d):
        return {"n": self.cue("DHRITARASHTRA", d * 0.25), "s": self.cue("SABKI", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["n"], "thud"), (b["s"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["s"]:
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.12, clamp(tq / b["s"])), k=0.2)
            aakash(ctx, tq)
            ganga(ctx, tq, 1060)
            ghat_seedhi(ctx, 1450)
            glow(ctx, 540, 1500, 520, hexc("#FFB04A"), 0.5)
            piece(ctx, lambda: dhrita(ctx, 210, 0.98, tq, feet=1610), 210, tq, s=0.98, feet=1610, seed=4)
            piece(ctx, lambda: nari(ctx, 870, 0.98, tq, "kunti_rg", sit=True, joints=GOD, feet=1610), 870, tq, s=0.98, feet=1610, seed=5)
            piece(ctx, lambda: nari(ctx, 540, 1.04, tq, "gandhari", sit=True, joints=GOD, feet=1660), 540, tq, s=1.04, feet=1660, seed=2)
            p.diya(ctx, 540, 1770, 1.3, tq, halo=0.6)
            ctx.restore()
            if tq < b["n"]:
                pc.label(ctx, 540, 320, ["GANGA", "KA", "KINARA"], t - 0.02, red=("GANGA",), size=116, seed=5)
            else:
                pc.label(ctx, 540, 320, ["DHRITARASHTRA"], t - b["n"], size=96, seed=6)
                pc.label(ctx, 540, 465, ["GANDHARI", "+", "KUNTI"], t - b["n"] - 0.4, size=96, bg="#FFF2D0", seed=7)
        else:
            u = tq - b["s"]
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 60, lerp(2.2, 2.5, clamp(u / 2.4)), k=1.0, ay=1090)
            aakash(ctx, tq)
            glow(ctx, 540, head_y(s) + 120, 330, hexc("#FFB04A"), 0.6)
            piece(ctx, lambda: nari(ctx, 540, s, tq, "kunti_rg", mood="cry", joints=NAMASTE, tear=clamp((u - 0.2) / 1.2), lit=0.5), 540, tq, s=s, seed=5)
            ctx.restore()
            pc.label(ctx, 540, 320, ["EK", "HI", "DARD"], u, red=("DARD",), size=140, seed=8)
            pc.tear_in(ctx, u, col="#1E1C40")
        pc.tear_in(ctx, t, col="#5A8A5E")
        pc.grain(ctx)


class Vyas(Cued):
    """He stands in the river under the moon, slowly lifts both arms; YUDDH: the light answers from below."""

    def beats(self, d):
        return {"p": self.cue("YUDDH", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["p"], "shankh"), (b["p"] + 0.7, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        up = _ease((tq - b["p"] + 0.35) / 0.7)
        lit = clamp((tq - b["p"] - 0.2) / 1.2)
        J = tuple((lerp(a[0], c[0], up), lerp(a[1], c[1], up)) for a, c in zip(NAMASTE, PUKAAR))
        s = 1.24
        ctx.save()
        pc.cam(ctx, 540, lerp(1000, 1090, up), lerp(1.16, 1.0, up), k=0.2)
        aakash(ctx, tq, lit=0.8 * lit)
        ganga(ctx, tq, 1060, lit=0.8 * lit)
        pc.rays(ctx, 540, 1420, 20, 2000, "#FFE08A", "#FFF8D8", rot=tq * 0.1, a=0.22 * lit)
        glow(ctx, 540, 900, 520, hexc("#CFE4FF"), 0.35)
        piece(ctx, lambda: vyas(ctx, 540, s, tq, joints=J, feet=1960), 540, tq, s=s, feet=1960, wide=1.1, seed=3)
        samne_paani(ctx, tq, 1480, lit=0.9 * lit)
        lehren(ctx, 540, 1500, 330, tq, a=0.5 + 0.5 * lit)
        ctx.restore()
        pc.bits(ctx, tq, n=int(26 * lit), seed=54, cols=("#FFE9A8", "#FFD27A", "#FFF8E0"), fall=-110, drift=40, size=(5, 12), y0=500)
        pc.label(ctx, 540, 320, ["MAHARSHI", "VYAS"], t - 0.02, red=("VYAS",), size=120, seed=9)
        pc.tear_in(ctx, t, col="#0C1C46")
        pc.grain(ctx)


def ubhar(tq, at, dur=0.55):
    """0 = under the water, 1 = risen."""
    return _ease((tq - at) / dur)


class Laute(Cued):
    """PAANI: light boils up; KARNA, ABHIMANYU, then the five sons, each breaks the surface as his name is said."""

    def beats(self, d):
        return {"k": self.cue("KARNA", d * 0.16), "a": self.cue("ABHIMANYU", d * 0.38), "s": self.cue("DRAUPADI", d * 0.58)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom")] + [(b[k], "whoosh") for k in "kas"] + [(b[k] + 0.3, "ghanti") for k in "kas"]

    def _rise(self, ctx, tq, at, draw, x, s, feet, wat):
        """One figure coming up through the water at `wat`, trailing light."""
        q = ubhar(tq, at)
        if q <= 0:
            return
        f = feet + (1 - q) * 900 * s
        piece(ctx, lambda: draw(f), x, tq, s=s, feet=f, wide=1.1, seed=int(x) % 7)

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["k"]:
            u = tq
            ctx.translate(*pc.shake(tq, 0.0, amp=16, decay=2.0))
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.15, clamp(u / b["k"])), k=0.2)
            aakash(ctx, tq, lit=1.0)
            ganga(ctx, tq, 1060, lit=1.0)
            glow(ctx, 540, 1420, 700, hexc("#FFE08A"), 0.8)
            for k in range(5):
                lehren(ctx, 150 + 195 * k, 1300 + 110 * (k % 2), 190, tq + 0.23 * k)
            ctx.restore()
            pc.label(ctx, 540, 320, ["PAANI", "KAANPA"], t + 0.05, red=("KAANPA",), size=136, seed=11)
        elif tq < b["s"]:
            who = "a" if tq >= b["a"] else "k"
            at = b[who]
            u = tq - at
            s, feet, wat = 1.22, 1960, 1500
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.10, clamp(u / 1.4)), k=0.3)
            aakash(ctx, tq, lit=1.0)
            ganga(ctx, tq, 1060, lit=0.7)
            glow(ctx, 540, 1100, 520, hexc("#FFD27A"), 0.6)
            if who == "k":
                pc.rays(ctx, 540, 980, 22, 2000, "#FFC84A", "#FFF2C0", rot=tq * 0.2, a=0.32)
                self._rise(ctx, tq, at - 0.12, lambda f: veer(ctx, 540, s, tq, "karna", feet=f, joints=KHULE), 540, s, feet, wat)
            else:
                pc.rays(ctx, 540, 980, 22, 2000, "#FFB0C8", "#FFF0E0", rot=-tq * 0.2, a=0.28)
                self._rise(ctx, tq, at - 0.12, lambda f: abhimanyu(ctx, 540, s, tq, feet=f, joints=KHULE), 540, s, feet, wat)
            samne_paani(ctx, tq, wat, lit=0.8)
            lehren(ctx, 540, wat + 16, 340, tq)
            ctx.restore()
            pc.label(ctx, 540, 320, ["KARNA" if who == "k" else "ABHIMANYU"], u, red=("KARNA", "ABHIMANYU"), size=150, seed=12 if who == "k" else 13)
            pc.tear_in(ctx, u, col="#A03A54" if who == "k" else "#F08A3A")
        else:
            u = tq - b["s"]
            pc.cam(ctx, 540, 1120, lerp(1.0, 1.08, clamp(u / 2)), k=0.2)
            aakash(ctx, tq, lit=1.0)
            ganga(ctx, tq, 1060, lit=0.7)
            glow(ctx, 540, 1080, 620, hexc("#FFD27A"), 0.7)
            for i, x in enumerate((330, 750, 130, 950, 540)):
                s = 0.80 if i < 4 else 0.92
                fe = (1560, 1560, 1640, 1640, 1720)[i]
                self._rise(ctx, tq, b["s"] - 0.1 + 0.13 * i, lambda f, i=i, x=x, s=s: putra(ctx, i, x, s, tq, feet=f), x, s, fe, 1420)
            samne_paani(ctx, tq, 1500, lit=0.8)
            for x in (150, 540, 930):
                lehren(ctx, x, 1520, 200, tq + x)
            ctx.restore()
            pc.label(ctx, 540, 320, ["DRAUPADI", "KE", "5", "BETE"], u, red=("5",), size=108, seed=14)
            pc.tear_in(ctx, u, col="#1E8A74")
        pc.bits(ctx, tq, n=26, seed=55, cols=("#FFE9A8", "#FFD27A", "#FFF8E0"), fall=-130, drift=40, size=(5, 13), y0=420)
        pc.tear_in(ctx, t, col="#FFE08A")
        pc.grain(ctx)


GADA_PAKAD = ((-126, -570), (-110, -464), (150, -600), (140, -700))


class Shanti(Cued):
    """Face to face in the water, the two who fought to the last; KRODH: the maces slip away."""

    def beats(self, d):
        return {"k": self.cue("KRODH", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"] + 0.45, "thud"), (b["k"] + 0.6, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["k"]
        rel = _ease(u / 0.3)
        J = tuple((lerp(a[0], c[0], rel), lerp(a[1], c[1], rel)) for a, c in zip(GADA_PAKAD, REST))
        s, feet, wat = 1.10, 1860, 1500
        ctx.save()
        pc.cam(ctx, 540, 1060, lerp(1.0, 1.12, clamp(tq / d)), k=0.3)
        aakash(ctx, tq, lit=0.8 * rel)
        ganga(ctx, tq, 1060, lit=0.8 * rel)
        glow(ctx, 540, 1000, 480, hexc("#FFD27A"), 0.2 + 0.4 * rel)
        md = "firm" if u < 0 else "smile"
        # both rigs face the middle: the figure on the right is flipped
        piece(ctx, lambda: purush(ctx, 280, feet, s, tq, "duryodhan", mood=md, joints=((-126, -570), (-110, -464), J[2], J[3]), kinds=("relaxed", "fist" if u < 0 else "open"),
                                  look=(0.7, 0)), 280, tq, s=s, feet=feet, wide=1.1, seed=1)
        piece(ctx, lambda: purush(ctx, 800, feet, s, tq, "bhima", mood=md, robe=(hexc("#8AD07A"), hexc("#2E8A3E"), hexc("#0C3A18")), border=GOLD,
                                  joints=((-126, -570), (-110, -464), J[2], J[3]), kinds=("relaxed", "fist" if u < 0 else "open"), flip=True, look=(0.7, 0)), 800, tq, s=s, feet=feet,
              wide=1.1, seed=2)
        f = clamp(u / 0.5)
        if f < 1:
            for hx, d_ in ((280 + 140 * s, 1), (800 - 140 * s, -1)):
                gy = feet - 720 * s + 620 * f * f
                gada(ctx, hx, gy, 1.05, d_ * (0.12 + 1.1 * f))
        samne_paani(ctx, tq, wat, lit=0.8 * rel)
        if f >= 1:
            for hx in (280 + 140 * s, 800 - 140 * s):
                lehren(ctx, hx, wat + 20, 150, tq)
        ctx.restore()
        pc.label(ctx, 540, 320, ["NA", "SHATRU"], t - 0.02, red=("SHATRU",), size=128, seed=15)
        pc.label(ctx, 540, 480, ["NA", "KRODH"], u, red=("KRODH",), size=128, bg="#FFF2D0", seed=16)
        pc.tear_in(ctx, t, col="#1A3C6A")
        pc.grain(ctx)


class Gale(Cued):
    """Arjun and Karna walk to each other; GALE: they hold each other, and the river is all gold."""

    def beats(self, d):
        return {"g": self.cue("GALE", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["g"], "shankh"), (b["g"] + 0.2, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        q = _ease((tq - b["g"] + 0.45) / 0.5)
        s, feet = 1.24, 1900
        ax, kx = lerp(230, 424, q), lerp(850, 664, q)
        lean = 0.03 * q
        ctx.save()
        z = _ease((tq - b["g"]) / 1.4)
        pc.cam(ctx, 540, lerp(1080, 960, z), lerp(1.0, 1.34, z), k=0.4, ay=1100)
        aakash(ctx, tq, lit=1.0)
        ganga(ctx, tq, 1060, lit=1.0)
        pc.rays(ctx, 540, 960, 24, 2000, "#FFD86A", "#FFF6D0", rot=tq * 0.15, a=0.18 + 0.2 * q)
        glow(ctx, 540, 940, 560, hexc("#FFD27A"), 0.4 + 0.45 * q)
        for x, fn, sd in ((110, lambda f, x=110: putra(ctx, 0, x, 0.62, tq, feet=f), 1), (960, lambda f, x=960: abhimanyu(ctx, x, 0.68, tq, feet=f), 2)):
            piece(ctx, lambda fn=fn: fn(1420), x, tq, s=0.68, feet=1420, seed=sd)
        opn = ((-150, -600), (-190, -500), (180, -640), (260, -610))
        opn_k = ((-180, -640), (-260, -610), (150, -600), (190, -500))
        held = q > 0.86
        piece(ctx, lambda: jhuk(ctx, kx, feet, -lean, lambda: veer(ctx, kx, s, tq, "karna", mood="bhakti", feet=feet, joints=(None, None, (126, -575), (96, -470)) if held else opn_k, look=(-0.8, 0.1), tear=0.0)),
              kx, tq, s=s, feet=feet, wide=1.1, seed=3)
        piece(ctx, lambda: jhuk(ctx, ax, feet, lean, lambda: veer(ctx, ax, s, tq, "arjun", mood="bhakti", feet=feet, joints=((-126, -575), (-96, -470), None, None) if held else opn, look=(0.8, 0.1), tear=clamp((tq - b["g"]) / 1.2))),
              ax, tq, s=s, feet=feet, wide=1.1, seed=4)
        if held:                                             # his arm over Karna's shoulder, Karna's round his back
            pc.cutout(ctx, lambda: jhuk(ctx, ax, feet, lean, lambda: baanh(ctx, ax, feet, s, (80, -676), (146, -604), (216, -672))), edge=5)
            pc.cutout(ctx, lambda: jhuk(ctx, kx, feet, -lean, lambda: baanh(ctx, kx, feet, s, (-82, -664), (-128, -560), (-206, -600), side=-1)), edge=5)
        samne_paani(ctx, tq, 1560, lit=0.9)
        ctx.restore()
        pc.bits(ctx, tq, n=30, seed=56, cols=("#FFE9A8", "#FF9AB8", "#FFF8E0", "#FFC24A"), fall=70, drift=50, size=(8, 17))
        pc.label(ctx, 540, 320, ["JO", "KABHI", "LADE", "THE"], t - 0.02, red=("LADE",), size=108, seed=17)
        pc.label(ctx, 540, 475, ["GALE", "MILE"], t - b["g"], red=("GALE",), size=124, bg="#FFF2D0", seed=18)
        pc.tear_in(ctx, t, col="#0E2A4A")
        pc.grain(ctx)


class Subah(Cued):
    """The sun edges up while they still stand there; SAB: they turn to light, sink into the river, and only the three remain."""

    def beats(self, d):
        return {"s": self.cue("SAB", d * 0.48)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["s"], "shimmer"), (b["s"] + 0.5, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        dawn = clamp(0.25 + 0.75 * tq / max(0.8, b["s"] + 0.3))
        go = clamp((tq - b["s"]) / max(0.9, d - b["s"] - 0.5))
        ctx.save()
        pc.cam(ctx, 540, 1160, lerp(1.06, 1.0, clamp(tq / d)), k=0.2)
        aakash(ctx, tq, dawn=dawn)
        ganga(ctx, tq, 1060, lit=0.0, dawn=dawn)
        ft = 1370
        figs = ((140, lambda f: putra(ctx, 1, 140, 0.66, tq, feet=f)), (340, lambda f: abhimanyu(ctx, 340, 0.72, tq, feet=f, joints=NAMASTE)),
                (560, lambda f: veer(ctx, 560, 0.78, tq, "karna", pose="namaste", feet=f)),
                (780, lambda f: purush(ctx, 780, f, 0.72, tq, "duryodhan", mood="smile", joints=REST)), (960, lambda f: putra(ctx, 2, 960, 0.66, tq, feet=f)))
        for i, (x, fn) in enumerate(figs):
            q = clamp(go * 1.5 - 0.1 * i)
            f = ft + 460 * q * q
            if q < 0.98:
                if q < 0.02:
                    piece(ctx, lambda fn=fn, f=f: fn(f), x, tq, s=0.78, feet=f, seed=i)
                else:
                    glow(ctx, x, f - 420, 300, hexc("#FFF0B8"), 0.7 * (1 - q))
                    jyoti(ctx, lambda fn=fn, f=f: fn(f), a=1 - 0.7 * q * q, col="#FFFDF0", rim="#FF9A3A")
        samne_paani(ctx, tq, 1330, dawn=dawn)
        r = random.Random(57)
        for k in range(60):                                  # what is left of them rises as sparks
            at = r.uniform(0.15, 0.7)
            q = clamp((go - at) / 0.4)
            if 0 < q < 1:
                circle(ctx, r.uniform(80, 1000) + 30 * math.sin(tq * 3 + k), 1330 - 520 * q, r.uniform(4, 10), hexc("#FFF6D0"), math.sin(math.pi * q))
        ghat_seedhi(ctx, 1600, dawn=dawn)
        for x, fn, sd in ((300, lambda: dhrita(ctx, 300, 0.62, tq, feet=1690, mood="calm"), 4),
                          (540, lambda: nari(ctx, 540, 0.64, tq, "gandhari", sit=True, joints=NAMASTE, feet=1700, mood="calm"), 2),
                          (780, lambda: nari(ctx, 780, 0.62, tq, "kunti_rg", sit=True, joints=NAMASTE, feet=1690, mood="calm"), 5)):
            piece(ctx, fn, x, tq, s=0.64, feet=1700, seed=sd)
        ctx.restore()
        pc.label(ctx, 540, 320, ["RAAT", "BEETI"], t - 0.02, red=("RAAT",), size=136, seed=19)
        pc.label(ctx, 540, 480, ["SAB", "LAUT", "GAYE"], t - b["s"], red=("LAUT",), size=116, bg="#FFF2D0", seed=20)
        pc.tear_in(ctx, t, col="#FFC860")
        pc.grain(ctx)


class Sawaal(Cued):
    """Night again, one lamp drifts out on still water, its light opens a path; KISSE: a single shape waits at the end of it."""

    def beats(self, d):
        return {"k": self.cue("KISSE", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = clamp(tq / d)
        k_ = _ease((tq - b["k"] + 0.1) / 0.7)
        ctx.save()
        pc.cam(ctx, 540, 1160, lerp(1.0, 1.12, u), k=0.2)
        aakash(ctx, tq)
        ganga(ctx, tq, 1060, lit=0.0)
        g = cairo.LinearGradient(0, 1120, 0, 1900)           # the path of light
        g.add_color_stop_rgba(0, 1, 0.86, 0.5, 0.75 * k_)
        g.add_color_stop_rgba(1, 1, 0.75, 0.35, 0.25)
        ctx.move_to(500, 1120)
        ctx.line_to(580, 1120)
        ctx.line_to(760, 1960)
        ctx.line_to(320, 1960)
        ctx.close_path()
        ctx.set_source(g)
        ctx.fill()
        if k_ > 0:
            glow(ctx, 540, 960, 340, hexc("#FFE08A"), 0.8 * k_)
            jyoti(ctx, lambda: nari(ctx, 540, 0.54, tq, "kunti_rg", joints=KHULE, feet=1190), a=k_)
            lehren(ctx, 540, 1180, 170, tq, a=k_)
        y = lerp(1720, 1500, u)
        lehren(ctx, 540, y + 20, 210, tq, a=0.6)
        pc.cutout(ctx, lambda: p.diya(ctx, 540, y + 5 * math.sin(tq * 2), lerp(2.3, 1.9, u), tq, halo=0.0), edge=6)
        glow(ctx, 540, y - 90, 300, hexc("#FFB84A"), 0.6)
        ctx.restore()
        pc.bits(ctx, tq, n=18, seed=58, cols=("#FFE9A8", "#FFD27A", "#FFF8E0"), fall=-60, drift=30, size=(4, 10))
        pc.label(ctx, 540, 320, ["AISI", "1", "RAAT", "MILE"], t - 0.02, red=("1", "RAAT"), size=112, seed=21)
        pc.label(ctx, 540, 480, ["AAP", "KISSE", "MILENGE?"], t - b["k"], red=("KISSE",), size=108, bg="#FFF2D0", seed=22)
        pc.tear_in(ctx, t, col="#F6A880")
        pc.grain(ctx)


SCENES = [Hook, Barson, Kinara, Vyas, Laute, Shanti, Gale, Subah, Sawaal]
SCENE_CLASSES = {"hook": Hook, "barson": Barson, "kinara": Kinara, "vyas": Vyas, "laute": Laute, "shanti": Shanti, "gale": Gale, "subah": Subah, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Jab Karna Aur Abhimanyu 1 Raat Ke Liye Laute | Mahabharat #shorts",
        "Karna Aur Arjun Yuddh Ke 16 Saal Baad Kaise Mile? #shorts",
        "Ved Vyas Ne Ganga Se Kise Bulaya? Mahabharat Ki 1 Raat #shorts",
    ],
    "thumb_text": "1 RAAT KE LIYE",
    "queries": ["karna aur abhimanyu", "mahabharat yuddh ke baad", "ved vyas ganga"],
    "description": (
        "Karna aur Abhimanyu ek raat ke liye laute: Mahabharat yuddh ke baad Ved Vyas ne Ganga se kise bulaya?\n"
        "Mahabharat ki sabse bhaavuk raat, yuddh ke 16 saal baad.\n\n"
        "Ganga ke kinare Dhritarashtra, Gandhari aur Kunti baithe the. Maharshi Vyas ne yuddh mein khoye veeron ko pukaara, aur Karna, "
        "Abhimanyu, Draupadi ke paanchon bete, sab paani se baahar aaye. Na koi shatru tha, na koi krodh. Pandav apne bade bhai Karna se mile. "
        "Phir raat beeti, aur sab laut gaye.\n\n"
        "Srot: Mahabharat, Ashramvasik Parva, adhyay 29 se 33 (K. M. Ganguli ka anuvaad). Chitran kalpanik hai.\n\n"
        "Aisi ek raat mile, to aap kisse milenge? Comment mein likhiye."
    ),
    "tags": ["karna aur abhimanyu", "mahabharat yuddh ke baad", "ved vyas ganga", "karna arjun milan", "ashramvasik parva", "mahabharat ki kahani", "gandhari kunti dhritarashtra",
             "karna", "abhimanyu", "महाभारत", "कर्ण और अर्जुन", "divya rahasya"],
    "hashtags": ["#Shorts", "#Mahabharat", "#Karna"],
    "pinned_comment": "Aisi ek raat mile, to aap kisse milenge? Bas ek naam ya rishta likhiye 🪔",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.5
    ctx.save()
    aakash(ctx, tq, lit=1.0)
    ganga(ctx, tq, 1180, lit=0.8)
    pc.rays(ctx, 540, 1080, 24, 2000, "#FFC84A", "#FFF2C0", a=0.32)
    glow(ctx, 540, 1050, 620, hexc("#FFD27A"), 0.8)
    piece(ctx, lambda: abhimanyu(ctx, 850, 0.98, tq, feet=1880, look=(-0.2, 0)), 850, 0.0, s=0.98, feet=1880, seed=2)
    piece(ctx, lambda: putra(ctx, 0, 190, 0.92, tq, feet=1860), 190, 0.0, s=0.92, feet=1860, seed=1)
    piece(ctx, lambda: veer(ctx, 520, s, tq, "karna", feet=2160, joints=KHULE), 520, 0.0, s=s, feet=2160, wide=1.1, seed=3)
    samne_paani(ctx, tq, 1610, lit=0.9)
    lehren(ctx, 540, 1640, 420, 0.4)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, 0.01, 0.02, 0.10, 0.92)
    g.add_color_stop_rgba(1, 0.01, 0.02, 0.10, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    for txt, y, size, c, sw in (("1 RAAT", 200, 240, GOLD_A, 22), ("KE LIYE", 420, 200, (1, 1, 1), 18)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["KARNA", "LAUTA"], 1.0, red=("KARNA",), size=104, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
