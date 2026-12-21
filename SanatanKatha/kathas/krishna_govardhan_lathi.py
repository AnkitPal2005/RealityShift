"""Krishna Ne Govardhan Par Sabki Lathi Kyun Lagwayi (~55 s, 11 scenes, loop). User's own script (21 Dec 2026), new shaded art.

  1. kyun    - payoff: Govardhan on Krishna's little finger, a forest of lathis under it -> cosmos on his palm -> the lathi tips
  2. toofan  - Indra on a storm cloud hurls lightning -> Braj huts and cows going under the flood
  3. sharan  - villagers run through the rain -> they reach calm Krishna and fold their hands
  4. uthaya  - the mountain tears from the ground and rises -> close-up: it rests on his little finger
  5. kaha    - everyone falls silent under the rock -> close-up of Krishna about to speak
  6. bole    - Krishna's open palm towards the gwalas -> the gwalas look at their own lathis
  7. thaama  - one by one the lathis go up -> the whole crowd holds the mountain
  8. saat    - days and nights of rain outside, dry and warm inside, children and calves at play
  9. sikh    - Krishna's finger alone could do it -> he smiles at the crowd
 10. saath   - lightning strikes the mountain and breaks on it -> all together, arms linked
 11. cta     - Krishna blesses, the storm clears, Indra bows in the sky -> loop to the payoff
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
from core.devta import gem, group, smooth  # noqa: F401
from core.hastinapur import NAMASTE, purush
from core.kurukshetra import cached, cloud, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke, tube

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_15_sapna import rays
from kathas.krishna_dwarka_doobi import _stri_head, flood

TOPIC = "KRISHNA GOVARDHAN PARVAT GWALON KI LATHI KYUN LAGWAYI EKTA INDRA KA TOOFAN"
OUTPUTS = {"edge": "krishna_govardhan_lathi_short.mp4", "files": "krishna_govardhan_lathi_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 90
MUSIC_SEED = 2131
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0
# The user wrote this script and chose a full-length version (21 Dec 2026: "chahe 60 second ki banao ... length ki tension mat lo").
LENGTH_TEST_SECONDS = 75.0
LENGTH_TEST_WORDS = 190

SOURCES = [
    "Shrimad Bhagavata Purana 10.24-10.25: Krishna turns the people of Vraja from the Indra-yajna to worship of Govardhan; angry Indra "
    "sends the Samvartaka clouds; Krishna lifts Govardhan with one hand and holds it for seven days while all of Vraja and the cows "
    "shelter under it; Indra's pride breaks.",
    "Braj lok parampara and bhakti poetry (e.g. Surdas): the gwal-baal prop the mountain with their lathis beside Krishna's finger.",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("kyun", "Payoff: Govardhan on Krishna's little finger with a forest of lathis under it; the cosmos on his palm; the lathi tips",
       [("क्या आपने कभी सोचा है,", "KYA AAPNE KABHI SOCHA HAI,"), ("जो भगवान श्रीकृष्ण", "JO BHAGWAN SHRI KRISHNA"), ("पूरी सृष्टि का भार", "POORI SRISHTI KA BHAAR"),
        ("उठा सकते हैं,", "UTHA SAKTE HAIN,"), ("उन्होंने गोवर्धन पर्वत", "UNHONE GOVARDHAN PARVAT"), ("उठाते वक्त", "UTHAATE VAKT"),
        ("ग्वालों की छोटी छोटी", "GWAALON KI CHHOTI CHHOTI"), ("लाठियां क्यों लगवाईं।", "LAATHIYAAN KYON LAGWAAIN.")], "build"),
    _s("toofan", "Indra on a storm cloud hurls lightning; Braj huts and cows going under the flood",
       [("बात तब की है", "BAAT TAB KI HAI"), ("जब इंद्र देव के", "JAB INDRA DEV KE"), ("घमंड और गुस्से से", "GHAMAND AUR GUSSE SE"),
        ("ऐसा भयानक तूफान आया,", "AISA BHAYAANAK TOOFAAN AAYA,"), ("कि पूरा ब्रज", "KI POORA BRAJ"), ("डूबने की कगार पर", "DOOBNE KI KAGAAR PAR"),
        ("आ गया।", "AA GAYA.")], "low"),
    _s("sharan", "Villagers run through the rain with children and calves; they reach calm Krishna and fold their hands",
       [("हर तरफ हाहाकार मच गया,", "HAR TARAF HAAHAAKAAR MACH GAYA,"), ("तो डरे सहमे सब लोग", "TO DARE SAHME SAB LOG"),
        ("भागकर श्रीकृष्ण की", "BHAAGKAR SHRI KRISHNA KI"), ("शरण में पहुंचे।", "SHARAN MEIN PAHUNCHE.")], "build"),
    _s("uthaya", "The mountain tears from the ground and rises; close-up: it rests on his little finger",
       [("तब श्रीकृष्ण ने", "TAB SHRI KRISHNA NE"), ("बिना किसी प्रयास के,", "BINA KISI PRAYAAS KE,"), ("अपनी छोटी उंगली पर", "APNI CHHOTI UNGLI PAR"),
        ("पूरा गोवर्धन पर्वत", "POORA GOVARDHAN PARVAT"), ("उठा लिया।", "UTHA LIYA.")], "awe"),
    _s("kaha", "Everyone falls silent under the rock; close-up of Krishna about to speak",
       [("लेकिन फिर उन्होंने जो कहा,", "LEKIN PHIR UNHONE JO KAHA,"), ("उसने इतिहास बदल दिया।", "USNE ITIHAAS BADAL DIYA.")], "low"),
    _s("bole", "Krishna's open palm towards the gwalas; the gwalas look at their own lathis",
       [("वो बोले कि", "VO BOLE KI"), ("हे ब्रजवासियों,", "HE BRAJVAASIYON,"), ("अब तुम सब भी", "AB TUM SAB BHI"), ("अपनी अपनी लाठी लगाओ।", "APNI APNI LAATHI LAGAAO.")],
       "tell"),
    _s("thaama", "One by one the lathis go up; the whole crowd holds the mountain",
       [("और हर ग्वाले ने", "AUR HAR GWAALE NE"), ("आगे बढ़कर", "AAGE BADHKAR"), ("पर्वत थाम लिया।", "PARVAT THAAM LIYA.")], "build"),
    _s("saat", "Days and nights of rain outside, dry and warm inside; children and calves at play",
       [("सात दिन तक", "SAAT DIN TAK"), ("प्रलय जैसा तूफान", "PRALAY JAISA TOOFAAN"), ("चलता रहा,", "CHALTA RAHA,"), ("पर ब्रज में पानी की", "PAR BRAJ MEIN PAANI KI"),
        ("एक बूंद भी नहीं गिरी।", "EK BOOND BHI NAHIN GIRI.")], "tell"),
    _s("sikh", "Krishna's finger alone holds it all; he smiles at the crowd",
       [("कृष्ण अकेले भी", "KRISHNA AKELE BHI"), ("पर्वत उठा सकते थे,", "PARVAT UTHA SAKTE THE,"), ("पर वो दुनिया को", "PAR VO DUNIYA KO"),
        ("ये सिखाना चाहते थे।", "YE SIKHAANA CHAAHTE THE.")], "low"),
    _s("saath", "Lightning strikes the mountain and breaks on it; all together, arms linked",
       [("कि जब हम", "KI JAB HUM"), ("साथ खड़े होते हैं,", "SAATH KHADE HOTE HAIN,"), ("तो बड़े से बड़ा", "TO BADE SE BADA"), ("तूफान भी", "TOOFAAN BHI"),
        ("हमें गिरा नहीं सकता।", "HAMEIN GIRA NAHIN SAKTA.")], "awe"),
    _s("cta", "Krishna blesses, the storm clears, Indra bows in the sky; loop to the payoff",
       [("अगर आपको भी लगता है", "AGAR AAPKO BHI LAGTA HAI"), ("कि एकता में ही", "KI EKTA MEIN HI"), ("असली शक्ति है,", "ASLI SHAKTI HAI,"),
        ("तो कमेंट में", "TO COMMENT MEIN"), ("जय श्री कृष्ण", "JAI SHRI KRISHNA"), ("जरूर लिखें।", "ZAROOR LIKHEIN.")], "tell"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "GOVARDHAN": GOLD_A, "PARVAT": GOLD_A, "LAATHIYAAN": SAFF, "LAATHI": SAFF, "KYON": SAFF, "SRISHTI": GOLD_A,
    "INDRA": hexc("#B8D0FF"), "GHAMAND": hexc("#FF8A80"), "TOOFAAN": hexc("#9AD0FF"), "BRAJ": hexc("#8CE08A"), "HAAHAAKAAR": hexc("#FF8A80"),
    "SHARAN": GOLD_A, "UNGLI": GOLD_A, "ITIHAAS": SAFF, "GWAALE": SAFF, "THAAM": GOLD_A, "SAAT": GOLD_A, "BOOND": hexc("#9AD0FF"),
    "SAATH": GOLD_A, "EKTA": GOLD_A, "SHAKTI": SAFF,
})

FY = FEET + 10
UNDER = 470            # underside of the lifted mountain (world y) in the wide shots


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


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
    c.rectangle(-200, -200, W + 400, H + 400)
    c.fill()


def flash(ctx, t, at, c, a, dur):
    if at <= t < at + dur:
        ctx.rectangle(0, 0, W, H)
        rgba(ctx, c, a * (1 - (t - at) / dur))
        ctx.fill()


def sparks(ctx, t, n, c, y0=1300, y1=200, seed=0, a=1.0):
    for i in range(n):
        q = (t * (0.22 + 0.2 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        circle(ctx, rnd(i, seed + 2) * W + 24 * math.sin(t * 2 + i), lerp(y0, y1, q), 2.5 + 4 * rnd(i, seed + 3), c, a * math.sin(math.pi * q))


def rain(ctx, t, a=0.5, n=90, slant=16, y0=-100, y1=H + 100):
    for k in range(n):
        rx = (k * 97 + t * 220) % (W + 300) - 150
        ry = y0 + (k * 211 + t * 1700) % (y1 - y0)
        line(ctx, [(rx, ry), (rx - slant, ry + 56)], hexc("#C8D8EC"), 2.6, a)


def bolt(ctx, x0, y0, x1, y1, seed, a=1.0):
    if a <= 0.01:
        return
    pts = [(x0, y0)]
    for k in range(1, 7):
        q = k / 7
        pts.append((lerp(x0, x1, q) + 60 * (rnd(k, seed) - 0.5), lerp(y0, y1, q)))
    pts.append((x1, y1))
    line(ctx, pts, hexc("#9AC8FF"), 22, 0.35 * a)
    line(ctx, pts, (1, 1, 1), 7, a)


# =============================================================================
# Cast: gwalas, gopis and Indra (own faces, hair and clothes; no clones)
# =============================================================================
GW1_SKIN = (hexc("#E8B08A"), hexc("#B87650"), hexc("#603820"))
GW2_SKIN = (hexc("#D8A07A"), hexc("#A86C46"), hexc("#54321A"))
GW3_SKIN = (hexc("#F0C29C"), hexc("#C88A60"), hexc("#704426"))
INDRA_SKIN = (hexc("#FFE0B8"), hexc("#E0A878"), hexc("#8A5A34"))
GW1_ROBE = (hexc("#FFF0D0"), hexc("#E0C48A"), hexc("#7A6030"))
GW2_ROBE = (hexc("#FFFFFF"), hexc("#D8D4CC"), hexc("#7A766C"))
GW3_ROBE = (hexc("#FFD9A0"), hexc("#E8A050"), hexc("#7A4410"))
GW4_ROBE = (hexc("#D0E8FF"), hexc("#7AA8D8"), hexc("#2A4A7A"))
INDRA_ROBE = (hexc("#FFFFFF"), hexc("#E8E0F0"), hexc("#8A80A8"))
GOPI1_SARI = (hexc("#FF8AB0"), hexc("#D8306A"), hexc("#640A2A"))
GOPI1_BLOUSE = (hexc("#FFE07A"), hexc("#D8A02A"), hexc("#6A4806"))
GOPI2_SARI = (hexc("#8AD8C8"), hexc("#209A84"), hexc("#06443A"))
GOPI2_BLOUSE = (hexc("#FF9A6A"), hexc("#D8502A"), hexc("#64200A"))
GOPI_SKIN = (hexc("#F2C49C"), hexc("#CA8A5E"), hexc("#744428"))
GOPI2_SKIN = (hexc("#E2AC82"), hexc("#B47248"), hexc("#5E3618"))


def _moustache(ctx, col):
    for d in (-1, 1):
        ctx.move_to(d * 1, 29)
        ctx.curve_to(d * 9, 25, d * 17, 28, d * 23, 33)
        ctx.curve_to(d * 15, 33, d * 7, 32, d * 1, 32)
        ctx.close_path()
        rgba(ctx, col, 0.95)
        ctx.fill()


def head_gw1(ctx, t):
    """Grown gwala: a red cotton pagdi with a loose end, thick moustache."""
    hi, lo = hexc("#2E2420"), hexc("#0A0806")
    for d in (-1, 1):
        form(ctx, [(d * 42, -40), (d * 50, -8), (d * 48, 20), (d * 40, 30), (d * 40, 0)], hi, lo, (-50, -40), (50, 30), w=0.8)
    tur = [(-56, -28), (-60, -60), (-42, -92), (0, -104), (42, -92), (60, -60), (56, -28), (0, -42)]
    form(ctx, tur, hexc("#FF6A50"), hexc("#7A1410"), (-50, -100), (54, -28), k=0.16, w=1.4,
         inside=lambda: [(ctx.move_to(-58, -38 - 14 * k), ctx.curve_to(-20, -60 - 14 * k, 20, -46 - 12 * k, 58, -66 - 10 * k),
                          stroke(ctx, hexc("#8A1A14"), 3, 0.5)) for k in range(4)])
    form(ctx, [(-54, -40), (-82, -20), (-90, 30), (-74, 28), (-56, -20)], hexc("#FF6A50"), hexc("#7A1410"), (-90, -40), (-54, 30), k=0.2, w=1)
    _moustache(ctx, lo)
    line(ctx, [(0, -40), (0, -24)], hexc("#E8501E"), 3.6)


def head_gw2(ctx, t):
    """Old gwala baba: bald crown with a white fringe, a white shikha, long grey beard, a sandal tilak."""
    hi, lo = mix(GW2_SKIN[0], (1, 1, 1), 0.15), GW2_SKIN[2]
    form(ctx, [(-47, -6), (-52, -40), (-40, -70), (0, -86), (40, -70), (52, -40), (47, -6), (40, -36), (0, -54), (-40, -36)], hi, lo, (-40, -86), (40, -20), k=0.16, w=1.2,
         blobs=[(-16, -70, 22, 10, (1, 1, 1), 0.35)])
    w1, w2 = hexc("#FFFFFF"), hexc("#A8A8B4")
    for d in (-1, 1):
        form(ctx, [(d * 44, -36), (d * 54, -10), (d * 50, 20), (d * 40, 26), (d * 42, -6)], w1, w2, (-54, -36), (54, 26), w=0.8)
    tube(ctx, [(0, -84), (8, -104), (22, -112)], [5, 4.4, 3.4], (w1, w2, hexc("#5A5A66")), 10, 1)
    form(ctx, [(-44, 26), (-34, 70), (-16, 104), (0, 114), (16, 104), (34, 70), (44, 26), (24, 46), (0, 50), (-24, 46)], w1, w2, (-40, 26), (40, 110), k=0.16, w=1.0)
    _moustache(ctx, w1)
    for d in (-1, 1):
        line(ctx, [(d * 6, -52), (d * 4, -24)], hexc("#F4E8D0"), 3.4)
    line(ctx, [(0, -48), (0, -28)], hexc("#D8401E"), 3)


def head_gw3(ctx, t):
    """A gwal-baal boy: thick curls, a small yellow band with a red bead, no moustache."""
    hi, lo = hexc("#3A2A26"), hexc("#0C0806")
    for k in range(9):
        an = math.pi * (1.05 + 0.1 * k)
        circle(ctx, 50 * math.cos(an), -24 + 56 * math.sin(an), 15, lo)
        circle(ctx, 49 * math.cos(an), -26 + 54 * math.sin(an), 12, hi)
    form(ctx, [(-50, -44), (-46, -60), (0, -66), (46, -60), (50, -44), (0, -52)], hexc("#FFE07A"), hexc("#A8740A"), (0, -66), (0, -44), k=0.12, w=1.1)
    circle(ctx, 0, -56, 6, hexc("#D8281E"))
    line(ctx, [(0, -40), (0, -26)], hexc("#E8501E"), 3.4)


def head_indra(ctx, t):
    """Devraj Indra: black hair to the shoulders, a tall jewelled mukut, a fine moustache, earrings."""
    hi, lo = hexc("#2A2230"), hexc("#08060A")
    for d in (-1, 1):
        form(ctx, [(d * 34, -44), (d * 56, -24), (d * 62, 20), (d * 64, 60), (d * 52, 72), (d * 44, 40), (d * 44, 4), (d * 38, -18)], hi, lo, (-62, -44), (62, 70), w=1.0)
    form(ctx, [(-47, -6), (-53, -34), (-46, -60), (0, -66), (46, -60), (53, -34), (47, -6), (30, -40), (0, -46), (-30, -40)], hi, lo, (-40, -66), (40, -20), k=0.15, w=1)
    m.mukut(ctx, h=130, stone="#2E7EDC")
    for d in (-1, 1):
        form(ctx, [(d * 47, 16), (d * 56, 26), (d * 48, 44), (d * 40, 26)], GOLD_L, GOLD_D, (40, 14), (56, 44), k=0.2, w=1)
    _moustache(ctx, lo)
    line(ctx, [(0, -40), (0, -24)], hexc("#D8401E"), 3.6)


p.CAST.update({"gw1": (GW1_SKIN, p.SARI, p.BLOUSE), "gw2": (GW2_SKIN, p.SARI, p.BLOUSE), "gw3": (GW3_SKIN, p.SARI, p.BLOUSE),
               "indra": (INDRA_SKIN, p.SARI, p.BLOUSE), "gopi1": (GOPI_SKIN, GOPI1_SARI, GOPI1_BLOUSE), "gopi2": (GOPI2_SKIN, GOPI2_SARI, GOPI2_BLOUSE)})
p.WOMEN.update({"gopi1", "gopi2"})
p.HEADS.update({"gw1": head_gw1, "gw2": head_gw2, "gw3": head_gw3, "indra": head_indra,
                "gopi1": _stri_head(GOPI1_SARI, GOLD, True), "gopi2": _stri_head(GOPI2_SARI, hexc("#C8281E"), False)})

ROBES = {"gw1": GW1_ROBE, "gw2": GW2_ROBE, "gw3": GW3_ROBE, "gw4": GW4_ROBE}
A_DOWN = ((-124, -570), (-108, -464), (124, -570), (108, -464))
A_UP = ((-124, -570), (-108, -464), (132, -800), (124, -930))          # right arm raised, holding a lathi overhead
A_BOTH = ((-130, -800), (-120, -930), (132, -800), (124, -930))
A_FEAR = ((-118, -580), (-40, -640), (118, -580), (40, -640))


def gwala(ctx, x, y, s, t, who, mood="calm", joints=A_DOWN, kinds=("relaxed", "relaxed"), flip=False, a=1.0, look=(0, 0), robe=None, front=None, shiver=0.0):
    head = "gw3" if who == "gw4" else who
    purush(ctx, x, y, s, t, head, mood=mood, robe=robe or ROBES[who], border=hexc("#C8281E") if who != "gw2" else hexc("#E0762A"), joints=joints,
           kinds=kinds, flip=flip, a=a, look=look, front=front, shiver=shiver)


def gopi(ctx, x, y, s, t, who="gopi1", mood="sad", joints=None, kinds=("relaxed", "relaxed"), flip=False, a=1.0, front=None, shiver=0.0):
    p.maa(ctx, x, y, s, t, pose="stand", who=who, mood=mood, joints=joints, kinds=kinds, flip=flip, a=a, front=front, shiver=shiver)


def hand_pos(x, y, s, j, flip=False):
    """World position of a local joint point of a purush/maa figure."""
    return (x + (-j[0] if flip else j[0]) * s, y + j[1] * s)


def lathi(ctx, x0, y0, x1, y1, w=9):
    """A bamboo lathi with node rings, from the hand (x0, y0) to its top (x1, y1)."""
    tube(ctx, [(x0 + (x0 - x1) * 0.12, y0 + (y0 - y1) * 0.12), (x1, y1)], [w, w * 0.9], (hexc("#E8C890"), hexc("#A87A3A"), hexc("#4A3010")), 8, 1)
    for k in range(1, 5):
        q = k / 5
        cx, cy = lerp(x0, x1, q), lerp(y0, y1, q)
        circle(ctx, cx, cy, w * 0.8, hexc("#6A4A1A"), 0.8)


def gwala_with_lathi(ctx, x, y, s, t, who, up=1.0, top=UNDER, flip=False, mood="firm", lean=0.0):
    """A gwala lifting his lathi to the rock: up 0 = lathi at his side, 1 = pressed against the mountain."""
    el = (lerp(124, 132, up), lerp(-570, -800, up))
    wr = (lerp(130, 124, up), lerp(-470, -930, up))
    gwala(ctx, x, y, s, t, who, mood=mood, joints=((-124, -570), (-108, -464), el, wr), kinds=("relaxed", "fist"), flip=flip)
    hx, hy = hand_pos(x, y, s, (wr[0], wr[1] - 16), flip)
    tx = hx + lean
    ty = lerp(hy - 240 * s, top, ease_in_out(up))
    if up < 0.05:
        lathi(ctx, hx, hy + 420 * s, hx + 6, hy - 260 * s)
    else:
        lathi(ctx, hx, hy + 60 * s, tx, ty)


# =============================================================================
# Props: Krishna's lifting arm, cows, the mountain, Indra on his cloud
# =============================================================================
LIFT = ((-120, -800), (-110, -935), (124, -570), (110, -470))
FINGER_TIP = (-104, -1005)


def krishna_lift(ctx, x, y, s, t, right=None, kinds=("fist", "relaxed"), mouth=None, look=0.0, a=1.0, halo=1.0):
    """Krishna with his left arm straight up and the little finger raised (the mountain rests on it)."""
    J = (LIFT[0], LIFT[1]) + (right or (LIFT[2], LIFT[3]))

    def finger(c):
        tube(c, [(-112, -958), (-108, -982), (-104, -1005)], [6.5, 6, 5], m.BLUE, 10, 1)
        soft(c, -104, -1010, 26, 26, GOLD_L, 0.55 + 0.2 * math.sin(t * 4))
    m.krishna(ctx, x, y, s, t, joints=J, kinds=kinds, front=finger, mouth=mouth, look=look, a=a, halo=halo)


def tip(x, y, s):
    return (x + FINGER_TIP[0] * s, y + FINGER_TIP[1] * s)


def gaay(ctx, x, y, s, t, col="#FBF6EE", flip=False, graze=0.0):
    """An Indian cow (side view) with a hump, curved horns, a bell; graze lowers the head."""
    c0 = hexc(col)
    c1 = mix(c0, hexc("#8A7A6A"), 0.45)
    c2 = mix(c0, hexc("#2A2018"), 0.7)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    for lx, ph in ((-120, 0), (-90, 1.4), (90, 0.7), (120, 2.1)):            # legs
        sw = 6 * math.sin(t * 2 + ph) * graze
        tube(ctx, [(lx, -170), (lx + 4 + sw, -90), (lx + 2 + sw, -14)], [17, 13, 10], (c0, c1, c2), 10, 1)
        form(ctx, [(lx - 12 + sw, -16), (lx + 14 + sw, -16), (lx + 14 + sw, 0), (lx - 12 + sw, 0)], hexc("#3A3028"), hexc("#0A0806"), (lx, -16), (lx, 0), w=0.8)
    form(ctx, [(-170, -200), (-150, -262), (-60, -286), (40, -280), (130, -270), (170, -230), (160, -160), (110, -140), (0, -134), (-110, -140), (-166, -160)],
         c0, c1, (-150, -280), (150, -140), k=0.18, w=1.6, blobs=[(-40, -250, 70, 24, (1, 1, 1), 0.5), (60, -160, 90, 20, c2, 0.25)])
    form(ctx, [(70, -276), (96, -318), (130, -312), (140, -270)], c0, c1, (80, -318), (140, -270), k=0.2, w=1.2)     # hump
    tube(ctx, [(-166, -220), (-200, -180), (-206, -110)], [7, 5, 4], (c0, c1, c2), 8, 1)                          # tail
    soft(ctx, -206, -100, 10, 16, c2, 0.9)
    hy = lerp(-290, -170, graze)
    ctx.save()
    ctx.translate(170, hy)
    ctx.rotate(lerp(0.1, 0.7, graze) + 0.04 * math.sin(t * 1.6))
    form(ctx, [(-30, -10), (10, -34), (64, -24), (96, 10), (90, 40), (50, 48), (0, 34), (-24, 20)], c0, c1, (-20, -34), (96, 48), k=0.18, w=1.4)
    soft(ctx, 86, 30, 16, 12, hexc("#E8A898"), 0.9)
    circle(ctx, 30, -6, 5, hexc("#1A1210"))
    circle(ctx, 28, -8, 1.6, (1, 1, 1))
    for d in (-1, 1):
        tube(ctx, [(4, -30), (-4 + 6 * d, -64), (14 + 10 * d, -84)], [7, 5, 3], (hexc("#E8D0A8"), hexc("#A88A5A"), hexc("#4A3A20")), 8, 1)
    form(ctx, [(-10, -24), (-44, -36), (-48, -16), (-16, -8)], c0, c1, (-48, -36), (-10, -8), k=0.2, w=1)
    ctx.restore()
    line(ctx, [(150, -170), (176, -120)], hexc("#C8281E"), 4)                                                     # bell
    form(ctx, [(166, -124), (186, -124), (190, -96), (162, -96)], GOLD_L, GOLD_D, (166, -124), (190, -96), k=0.15, w=1)
    ctx.restore()


def parvat(ctx, cx, under, s, t, wet=1.0, glow_a=0.6):
    """Govardhan from below: a vast rock with a dark underside at y = under, forest and streams on top, water pouring off its edges."""
    ctx.save()
    ctx.translate(cx, under)
    ctx.scale(s, s)
    top = [(-640, 10), (-660, -40), (-600, -120), (-520, -170), (-430, -250), (-320, -300), (-220, -380), (-120, -420), (-20, -470), (80, -440),
           (180, -380), (300, -340), (400, -260), (500, -200), (600, -120), (660, -40), (640, 10)]
    bottom = [(560, 40), (420, 60), (240, 74), (0, 80), (-240, 74), (-420, 60), (-560, 40)]
    form(ctx, top + bottom, hexc("#A8886A"), hexc("#2A1E16"), (0, -470), (0, 80), k=0.14, w=2,
         blobs=[(-200, -260, 160, 60, hexc("#C8A88A"), 0.5), (200, -200, 140, 50, hexc("#C8A88A"), 0.4), (0, 40, 520, 50, hexc("#140C08"), 0.85)])
    for k in range(7):                                                        # rock strata
        y = -60 - 50 * k
        w = 600 - 70 * k
        ctx.move_to(-w, y + 10)
        ctx.curve_to(-w / 3, y - 16, w / 3, y + 12, w, y - 6)
        stroke(ctx, hexc("#4A3426"), 3, 0.45)
    for k in range(26):                                                       # forest on the top
        an = k / 25
        x = lerp(-600, 600, an)
        y = -40 - 430 * math.sin(math.pi * an) ** 0.9 + 20 * rnd(k, 3)
        soft(ctx, x, y, 70 + 30 * rnd(k, 4), 50, hexc("#244A22"), 0.95)
        soft(ctx, x - 14, y - 16, 40, 24, hexc("#5A8A3A"), 0.7)
    if wet > 0:
        for k in range(10):                                                   # water pouring off both edges
            side = -1 if k % 2 else 1
            x0 = side * (560 + 50 * rnd(k, 5))
            q = (t * 1.6 + rnd(k, 6)) % 1
            line(ctx, [(x0, 30), (x0 + side * 30, 220 + 120 * q)], hexc("#C8E0F0"), 6, 0.5 * wet)
    ctx.restore()
    if glow_a > 0:
        soft(ctx, cx, under + 50 * s, 520 * s, 60 * s, hexc("#FFD27A"), 0.25 * glow_a)


def indra_cloud(ctx, x, y, s, t, a=1.0, bow=0.0, vajra=1.0):
    """Indra on a dark cloud with Vajra raised (bow 1 = palms joined, head bowed)."""
    def draw():
        for k in range(9):
            soft(ctx, x + (k - 4) * 70 * s, y + 20 * math.sin(k) * s, 140 * s, 70 * s, hexc("#2A2E44"), 0.95)
            soft(ctx, x + (k - 4) * 70 * s, y - 30 * s, 90 * s, 40 * s, hexc("#5A6280"), 0.6)
        if bow < 0.5:
            el, wr = (150, -760), (170, -900)

            def vj(c):
                if vajra > 0:
                    c.save()
                    c.translate(170, -960)
                    for d in (-1, 1):
                        form(c, [(0, 0), (d * 26, d * 50), (0, d * 110), (-d * 26, d * 50)], GOLD_L, GOLD_D, (0, -110), (0, 110), k=0.2, w=1.2)
                    circle(c, 0, 0, 16, GOLD)
                    glow(c, 0, 0, 120, hexc("#BFE0FF"), 0.6 * vajra)
                    c.restore()
            purush(ctx, x, y + 60 * s, s, t, "indra", mood="anger", robe=INDRA_ROBE, border=GOLD, joints=((-124, -570), (-90, -480), el, wr),
                   kinds=("fist", "fist"), front=vj)
        else:
            purush(ctx, x, y + 60 * s, s, t, "indra", mood="sad", robe=INDRA_ROBE, border=GOLD, joints=NAMASTE, kinds=(None, None), down=False)
        for k in range(6):
            soft(ctx, x + (k - 2.5) * 110 * s, y + 80 * s, 160 * s, 60 * s, hexc("#1E2236"), 0.95)
    group(ctx, a, draw)


# =============================================================================
# Backgrounds (painted down to the bottom edge)
# =============================================================================
def braj(ctx, t, mood="storm"):
    """Braj under the storm: black-blue sky, huts and kadamb trees, the Yamuna, wet earth to the bottom edge."""
    def draw(c):
        if mood == "storm":
            vgrad(c, ((0, "#0A0E1C"), (.30, "#1E2840"), (.50, "#3A4660"), (.58, "#56607A"), (1, "#14120E")))
            for k, (x, y, s) in enumerate(((120, 220, 1.5), (520, 160, 1.7), (900, 240, 1.5), (300, 420, 1.2), (800, 440, 1.3))):
                cloud(c, x, y, s, hexc("#4A5470"), hexc("#141826"), k + 3)
        else:
            vgrad(c, ((0, "#5A9AD8"), (.35, "#A8D4F0"), (.52, "#FFE6B0"), (.60, "#E8C890"), (1, "#4A3418")))
            glow(c, 820, 420, 460, hexc("#FFF2C0"), 0.7)
            circle(c, 820, 420, 70, hexc("#FFFBE6"))
            for k, (x, y, s) in enumerate(((160, 240, 1.2), (900, 200, 1.3))):
                cloud(c, x, y, s, hexc("#FFFFFF"), hexc("#A8C0D8"), k + 2)
        dark = mood == "storm"
        far = hexc("#2A3448") if dark else hexc("#6A8A5A")
        form(c, [(-200, 1000), (-200, 860), (200, 820), (520, 860), (880, 800), (W + 200, 850), (W + 200, 1000)], far, mix(far, (0, 0, 0), 0.4), (0, 800), (0, 1000), k=0.12, w=0)
        g = cairo.LinearGradient(0, 940, 0, 1010)
        g.add_color_stop_rgb(0, *(hexc("#3A5070") if dark else hexc("#7AC0D8")))
        g.add_color_stop_rgb(1, *(hexc("#1A2438") if dark else hexc("#3A80A0")))
        c.rectangle(-200, 940, W + 400, 70)
        c.set_source(g)
        c.fill()
        for k, x in enumerate((90, 330, 700, 960)):                           # huts
            hw = 110 + 20 * (k % 2)
            wall = hexc("#7A5A3A") if dark else hexc("#D8A870")
            form(c, [(x - hw, 1060), (x - hw, 960), (x + hw, 960), (x + hw, 1060)], wall, mix(wall, (0, 0, 0), 0.5), (x, 960), (x, 1060), k=0.05, w=1)
            roof = hexc("#5A4A2A") if dark else hexc("#E0C070")
            form(c, [(x - hw - 40, 970), (x, 880), (x + hw + 40, 970)], roof, mix(roof, (0, 0, 0), 0.5), (x, 880), (x, 970), k=0.08, w=1.2)
            rrect(c, x - 26, 1000, 52, 60, 6)
            rgba(c, hexc("#1A100A"))
            c.fill()
        for x in (210, 560, 850):                                             # kadamb trees
            form(c, [(x - 14, 1060), (x - 10, 900), (x + 10, 900), (x + 14, 1060)], hexc("#4A3424"), hexc("#140C06"), (x, 900), (x, 1060), k=0.1, w=0)
            for j in range(6):
                soft(c, x + 60 * (rnd(j, x) - 0.5), 840 + 40 * rnd(j, x + 1), 70, 50, hexc("#1E3A22") if dark else hexc("#3A7A36"), 0.95)
        g = cairo.LinearGradient(0, 1050, 0, H)
        g.add_color_stop_rgb(0, *(hexc("#4A3A2A") if dark else hexc("#C89A62")))
        g.add_color_stop_rgb(1, *(hexc("#120C08") if dark else hexc("#4A2E16")))
        c.rectangle(-200, 1050, W + 400, H)
        c.set_source(g)
        c.fill()
        for k in range(40):
            x, y = rnd(k, 41) * W, 1080 + 800 * rnd(k, 42) ** 0.8
            if dark:
                soft(c, x, y, 40 + 40 * rnd(k, 43), 8 + 6 * rnd(k, 44), hexc("#6A7A9A"), 0.35)
            else:
                soft(c, x, y, 14 + 16 * rnd(k, 43), 5 + 5 * rnd(k, 44), hexc("#8A5A2E"), 0.45)
    stamp(ctx, cached(("braj", mood), draw))


def shelter_glow(ctx, a=1.0):
    """Warm, dry light under the mountain."""
    glow(ctx, 540, 900, 700, hexc("#FFC870"), 0.45 * a)
    soft(ctx, 540, 1250, 620, 140, hexc("#FFD890"), 0.25 * a)


# =============================================================================
# The crowd under the mountain
# =============================================================================
def crowd_back(ctx, t, n=9, y=1010, s=0.36, seed=3):
    for k in range(n):
        x = 70 + (W - 140) * k / (n - 1) + 20 * rnd(k, seed)
        who = ("gw1", "gw2", "gw3")[k % 3]

        def one(x=x, who=who, k=k):
            gwala(ctx, x, y + 6 * rnd(k, seed + 1), s, t + k, who, joints=A_UP if k % 2 else A_DOWN, kinds=("relaxed", "fist"))
        m.silhouette(ctx, one, hexc("#5A3A22"), hexc("#FFD08A"))
        if k % 2:
            hx, hy = hand_pos(x, y, s, (124, -946))
            lathi(ctx, hx, hy + 40, hx + 4, UNDER + 30, w=5)


def payoff_picture(ctx, t, z=1.0):
    """Frame 0 and the loop: Govardhan on Krishna's little finger, a forest of lathis, all of Braj safe and dry below."""
    ctx.save()
    camera(ctx, z, 540, 900, 540, 900)
    braj(ctx, t, "storm")
    rain(ctx, t, 0.45)
    shelter_glow(ctx)
    tx, ty = tip(540, FY, 0.74)
    crowd_back(ctx, t)
    parvat(ctx, 540, ty, 0.95, t)
    rays(ctx, 540, 700, t, 0.25)
    gaay(ctx, 900, FY + 40, 0.62, t, "#FBF6EE")
    gaay(ctx, 170, FY + 60, 0.55, t + 1, "#E8C8A0", flip=True)
    glow(ctx, 540, 760, 420, GOLD_L, 0.45)
    krishna_lift(ctx, 540, FY, 0.74, t)
    for x, who, fl in ((250, "gw1", False), (360, "gw3", False), (730, "gw2", True), (850, "gw4", True)):
        _contact_shadow(ctx, x, FY + 70, rx=70, a=0.45)
        gwala_with_lathi(ctx, x, FY + 70, 0.58, t, who, up=1.0, top=ty + 60, flip=fl)
    ctx.restore()
    sparks(ctx, t, 18, GOLD_L, y0=1200, y1=500)


# =============================================================================
# Scenes
# =============================================================================
class Kyun(Cued):
    def beats(self, d):
        return {"b": max(1.6, self.cue("JO BHAGWAN", d * 0.18) - 0.05), "c": max(3.6, self.cue("UNHONE", d * 0.55) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "shimmer"), (b["b"], "whoosh"), (b["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["b"]:
            payoff_picture(ctx, t, lerp(1.0, 1.05, ease_in_out(clamp(t / b["b"]))))
            hook_text(ctx, t, "KRISHNA NE LATHIYAN", "KYUN LAGWAYI?", hold=b["b"] - 0.25, fade=0.2, y=250)
        elif t < b["c"]:
            u = ease_in_out(clamp((t - b["b"]) / (b["c"] - b["b"])))
            vgrad(ctx, ((0, "#05040E"), (.5, "#14103A"), (1, "#05040E")))
            for k in range(140):                                              # the whole creation
                circle(ctx, rnd(k, 1) * W, rnd(k, 2) * H, 1 + 2.5 * rnd(k, 3), (1, 1, 1), 0.3 + 0.7 * rnd(k, 4) * (0.6 + 0.4 * math.sin(t * 2 + k)))
            glow(ctx, 540, 760, 640, hexc("#8A7AFF"), 0.35)
            m.krishna(ctx, 540, 1400 + 80 * (1 - u), 1.0, t, joints=((-124, -570), (-106, -466), (150, -640), (200, -780)), kinds=("relaxed", "open"))
            gx, gy = 540 + 200, 1400 + 80 * (1 - u) - 850                     # the earth turning above his palm
            glow(ctx, gx, gy, 200, hexc("#9AD8FF"), 0.6)
            circle(ctx, gx, gy, 80, hexc("#2E6AB0"))
            for k in range(5):
                soft(ctx, gx - 50 + 30 * k + 20 * math.sin(t + k), gy - 30 + 20 * math.cos(k * 2), 22, 14, hexc("#4AA05A"), 0.9)
            circle(ctx, gx - 24, gy - 26, 24, (1, 1, 1), 0.25)
            m.prabha(ctx, gx, gy, 130, t, 0.7)
            sparks(ctx, t, 24, hexc("#C8C0FF"), seed=2)
        else:
            u = ease_in_out(clamp((t - b["c"]) / max(0.5, d - b["c"])))
            ctx.save()
            tx, ty = tip(540, FY, 0.74)
            camera(ctx, lerp(1.7, 1.9, u), 540, ty + 120, 540, 760)
            payoff_picture(ctx, t)
            ctx.restore()
            for k in range(8):                                                # the tips of the lathis touching the rock
                soft(ctx, 120 + 120 * k, 610, 24, 12, GOLD_L, 0.4 + 0.3 * math.sin(t * 3 + k))
        _film_grain(ctx, t)


class Toofan(Cued):
    def beats(self, d):
        return {"c": max(2.2, self.cue("KI POORA", d * 0.65) - 0.05)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(0.3, "boom"), (1.4, "zap"), (c, "whoosh"), (c + 0.6, "thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 700, 540, 700)
            braj(ctx, t, "storm")
            indra_cloud(ctx, 540, 960, 0.72, t)
            ctx.restore()
            for at, x in ((1.0, 300), (1.5, 800), (2.6, 200)):
                fl = clamp(1 - abs(t - at) / 0.18)
                bolt(ctx, 540 + 170 * 0.72, 1020 - 0.72 * 960, x, 1200, int(at * 10), fl)
                flash(ctx, t, at, hexc("#D8E8FF"), 0.35, 0.2)
            rain(ctx, t, 0.6, 110)
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, lerp(1.05, 1.12, u), 540, 1000, 540, 1000)
            braj(ctx, t, "storm")
            flood(ctx, t, lerp(1180, 1020, u), bottom=H + 200, curl=0.0, mood="storm")
            gaay(ctx, 300, lerp(1300, 1240, u), 0.6, t, "#E8C8A0", flip=False)
            gaay(ctx, 760, lerp(1340, 1280, u), 0.55, t + 1, "#FBF6EE", flip=True)
            flood(ctx, t + 0.5, lerp(1260, 1160, u), bottom=H + 200, curl=0.0, mood="storm")
            ctx.restore()
            rain(ctx, t, 0.6, 110)
            bolt(ctx, 700, -50, 520, 900, 9, clamp(1 - abs(t - c - 0.6) / 0.18))
        _film_grain(ctx, t)


class Sharan(Cued):
    def beats(self, d):
        return {"c": max(1.8, self.cue("BHAAGKAR", d * 0.5) - 0.05)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(0.2, "thud"), (c, "shimmer"), (c + 0.5, "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 1000, 540, 1000)
            braj(ctx, t, "storm")
            rain(ctx, t, 0.5, 90)
            run = t * 160
            for k, (x0, who, s) in enumerate(((120, "gopi1", 0.62), (340, "gw1", 0.62), (560, "gw3", 0.46), (760, "gopi2", 0.60), (940, "gw2", 0.60))):
                x = x0 + run * (0.6 + 0.2 * (k % 2)) - 80
                y = FY - 10 * abs(math.sin(t * 9 + k))
                _contact_shadow(ctx, x, FY + 6, rx=70, a=0.4)
                if who.startswith("gopi"):
                    gopi(ctx, x, y, s, t, who, mood="cry", joints=((-118, -566), (-40, -640), (118, -566), (40, -640)), kinds=("fist", "fist"), shiver=0.5)
                else:
                    gwala(ctx, x, y, s, t, who, mood="shock", joints=A_FEAR, kinds=("fist", "fist"), look=(0.5, 0), shiver=0.5)
            gaay(ctx, lerp(-40, 200, u), FY + 40, 0.45, t * 2, "#FBF6EE")
            ctx.restore()
            flash(ctx, t, 0.8, hexc("#D8E8FF"), 0.3, 0.2)
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 1000, 540, 1000)
            braj(ctx, t, "storm")
            rain(ctx, t, 0.5, 90)
            glow(ctx, 700, 760, 520, GOLD_L, 0.55)
            rays(ctx, 700, 700, t, 0.35)
            _contact_shadow(ctx, 720, FY + 8, rx=110, a=0.45)
            m.krishna(ctx, 720, FY, 0.76, t, pose="bless", look=-0.3)
            for x, who, s in ((140, "gopi1", 0.62), (300, "gw2", 0.62), (450, "gw3", 0.46)):
                _contact_shadow(ctx, x, FY + 8, rx=70, a=0.45)
                if who.startswith("gopi"):
                    gopi(ctx, x, FY, s, t, who, mood="hope", joints=NAMASTE, kinds=(None, None))
                else:
                    gwala(ctx, x, FY, s, t, who, mood="hope", joints=NAMASTE, kinds=(None, None), look=(0.6, -0.2))
            ctx.restore()
        _film_grain(ctx, t)


class Uthaya(Cued):
    def beats(self, d):
        return {"l": max(1.2, self.cue("APNI", d * 0.45) - 0.1), "c": max(2.6, self.cue("UTHA LIYA", d * 0.82) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.4, "shimmer"), (b["l"], "boom"), (b["l"] + 0.4, "soft_thud"), (b["c"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        q = ease_out_back(clamp((t - b["l"]) / 1.4))
        tx, ty = tip(540, FY, 0.74)
        if t < b["c"]:
            u = ease_in_out(clamp(t / b["c"]))
            sh = 8 * math.sin(t * 40) * math.exp(-max(0, t - b["l"]) * 3) if t > b["l"] else 0
            ctx.save()
            ctx.translate(sh, 0)
            camera(ctx, lerp(1.08, 1.0, u), 540, 900, 540, 900)
            braj(ctx, t, "storm")
            rain(ctx, t, 0.5, 90)
            shelter_glow(ctx, clamp(q))
            under = lerp(1040, ty, clamp(q))
            parvat(ctx, 540, under, lerp(0.85, 0.95, clamp(q)), t, wet=clamp(q), glow_a=clamp(q))
            if 0 < q < 1:
                for k in range(10):                                           # torn earth and dust under the rising rock
                    soft(ctx, 120 + 90 * k, 1060 + 20 * rnd(k, 3), 80, 30, hexc("#6A5040"), 0.6 * (1 - clamp(q)))
            glow(ctx, 540, 760, 360 + 200 * clamp(q), GOLD_L, 0.5)
            krishna_lift(ctx, 540, FY, 0.74, t) if q > 0.05 else m.krishna(ctx, 540, FY, 0.74, t, pose="bless")
            for x, who, s in ((150, "gopi2", 0.58), (900, "gw1", 0.58)):
                _contact_shadow(ctx, x, FY + 8, rx=70, a=0.45)
                if who.startswith("gopi"):
                    gopi(ctx, x, FY, s, t, who, mood="shock")
                else:
                    gwala(ctx, x, FY, s, t, who, mood="shock", flip=True, look=(-0.4, -0.5))
            ctx.restore()
            sparkle_burst(ctx, tx, ty, clamp((t - b["l"]) / 0.9), n=22, r=320)
        else:
            u = ease_in_out(clamp((t - b["c"]) / max(0.5, d - b["c"])))
            ctx.save()
            camera(ctx, lerp(2.6, 2.9, u), tx, ty + 60, 540, 900)
            braj(ctx, t, "storm")
            parvat(ctx, 540, ty, 0.95, t)
            glow(ctx, tx, ty + 40, 160, GOLD_L, 0.8)
            krishna_lift(ctx, 540, FY, 0.74, t)
            ctx.restore()
            sparkle_burst(ctx, 540, 900, clamp((t - b["c"]) / 0.9), n=16, r=260)
            flash(ctx, t, b["c"], hexc("#FFE6A8"), 0.5, 0.3)
        _film_grain(ctx, t)


class Kaha(Cued):
    def beats(self, d):
        return {"c": max(1.2, self.cue("USNE", d * 0.5) - 0.05)}

    def events(self, d):
        return [(0.2, "soft_thud"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        tx, ty = tip(540, FY, 0.74)
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.05, u), 540, 1000, 540, 1000)
            braj(ctx, t, "storm")
            rain(ctx, t, 0.4, 70)
            shelter_glow(ctx)
            crowd_back(ctx, t)
            parvat(ctx, 540, ty, 0.95, t)
            glow(ctx, 540, 760, 420, GOLD_L, 0.45)
            krishna_lift(ctx, 540, FY, 0.74, t)
            for x, who, s, fl in ((170, "gw2", 0.62, False), (300, "gopi1", 0.60, False), (800, "gw1", 0.62, True), (930, "gw3", 0.46, True)):
                _contact_shadow(ctx, x, FY + 8, rx=70, a=0.45)
                if who.startswith("gopi"):
                    gopi(ctx, x, FY, s, t, who, mood="hope")
                else:
                    gwala(ctx, x, FY, s, t, who, mood="hope", flip=fl, look=(0.5 if not fl else -0.5, -0.3))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            braj(ctx, t, "storm")
            ctx.restore()
            ctx.rectangle(0, 0, W, H)
            rgba(ctx, hexc("#1A1006"), 0.35)
            ctx.fill()
            glow(ctx, 540, 620, 700, GOLD_L, 0.55)
            rays(ctx, 540, 560, t, 0.45)
            s = lerp(2.4, 2.55, u)
            krishna_lift(ctx, 540, 660 + 800 * s, s, t, look=0.2)
            sparks(ctx, t, 22, GOLD_L, seed=5)
        _film_grain(ctx, t)


class Bole(Cued):
    def beats(self, d):
        return {"c": max(2.0, self.cue("AB TUM", d * 0.45) - 0.05)}

    def events(self, d):
        return [(0.3, "ghanti"), (self.beats(d)["c"], "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        tx, ty = tip(620, FY, 0.74)
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 1000, 540, 1000)
            braj(ctx, t, "storm")
            rain(ctx, t, 0.4, 70)
            shelter_glow(ctx)
            parvat(ctx, 620, ty, 0.95, t)
            glow(ctx, 620, 760, 400, GOLD_L, 0.45)
            krishna_lift(ctx, 620, FY, 0.74, t, right=((170, -640), (270, -720)), kinds=("fist", "open"), mouth=0.5 + 0.5 * math.sin(t * 11), look=0.4)
            for x, who, s in ((140, "gw1", 0.62), (290, "gw3", 0.48), (400, "gw2", 0.60)):
                _contact_shadow(ctx, x, FY + 8, rx=70, a=0.45)
                gwala_with_lathi(ctx, x, FY, s, t, who, up=0.0, mood="hope")
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, lerp(1.9, 2.05, u), 300, 760, 540, 900)
            braj(ctx, t, "storm")
            shelter_glow(ctx)
            for x, who, s, lk in ((170, "gw1", 0.62, (0.2, 0.6)), (330, "gw3", 0.50, (0.6, -0.2)), (460, "gw2", 0.60, (-0.2, 0.6))):
                gwala_with_lathi(ctx, x, FY, s, t, who, up=0.0, mood="shock" if who == "gw3" else "hope")
            ctx.restore()
            glow(ctx, 1000, 500, 420, GOLD_L, 0.35)
        _film_grain(ctx, t)


class Thaama(Cued):
    def beats(self, d):
        return {"c": max(1.6, self.cue("PARVAT", d * 0.6) - 0.05)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(0.3, "soft_thud"), (0.8, "soft_thud"), (1.3, "soft_thud"), (c, "boom")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        tx, ty = tip(540, FY, 0.74)
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.4, 1.3, u), 540, 900, 540, 900)
            braj(ctx, t, "storm")
            shelter_glow(ctx)
            parvat(ctx, 540, ty, 0.95, t)
            glow(ctx, 540, 760, 380, GOLD_L, 0.4)
            krishna_lift(ctx, 540, FY, 0.74, t)
            for k, (x, who, s, fl) in enumerate(((200, "gw1", 0.62, False), (330, "gw3", 0.48, False), (760, "gw2", 0.60, True), (890, "gw4", 0.50, True))):
                up = ease_out_back(clamp((t - 0.3 - 0.45 * k) / 0.6))
                _contact_shadow(ctx, x, FY + 8, rx=70, a=0.45)
                gwala_with_lathi(ctx, x, FY, s, t, who, up=clamp(up), top=ty + 50, flip=fl)
                if 0 < up < 1.2:
                    sparkle_burst(ctx, x + (124 * s if not fl else -124 * s), ty + 50, clamp((t - 0.3 - 0.45 * k - 0.5) / 0.6), n=8, r=90)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            payoff_picture(ctx, t, lerp(1.0, 1.05, u))
            flash(ctx, t, c, hexc("#FFE6A8"), 0.4, 0.3)
        _film_grain(ctx, t)


class Saat(Cued):
    def beats(self, d):
        return {"c": max(2.0, self.cue("PAR BRAJ", d * 0.55) - 0.05)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(0.2, "whoosh"), (1.0, "tick"), (1.6, "tock"), (c, "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        tx, ty = tip(540, FY, 0.74)
        if t < c:
            day = 0.5 + 0.5 * math.cos(t * 3.0)                               # days and nights rushing past
            ctx.save()
            camera(ctx, 1.0, 540, 900, 540, 900)
            braj(ctx, t, "storm")
            ctx.restore()
            ctx.rectangle(0, 0, W, H)
            rgba(ctx, hexc("#02040C"), 0.55 * (1 - day))
            ctx.fill()
            rain(ctx, t * 1.6, 0.6, 120)
            for k in range(3):
                bolt(ctx, 200 + 340 * k, -40, 160 + 360 * k, 700, k + int(t * 2), clamp(1 - abs((t * 1.3 + k * 0.4) % 1.5 - 0.2) / 0.12))
            ctx.save()
            camera(ctx, 1.0, 540, 900, 540, 900)
            shelter_glow(ctx)
            parvat(ctx, 540, ty, 0.95, t)
            krishna_lift(ctx, 540, FY, 0.74, t)
            ctx.restore()
            for k in range(7):                                                # day counter: seven suns and moons ticking by
                lit = clamp(t / c * 7 - k)
                x = 300 + 80 * k
                circle(ctx, x, 1560, 22, GOLD_L if k % 2 == 0 else hexc("#DCE6FF"), 0.25 + 0.75 * lit)
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, lerp(1.6, 1.7, u), 540, 1100, 540, 1000)
            braj(ctx, t, "storm")
            shelter_glow(ctx, 1.2)
            parvat(ctx, 540, ty, 0.95, t, wet=1.0)
            g = 0.5 + 0.5 * math.sin(t * 4)
            gaay(ctx, 300, FY + 40, 0.55, t, "#FBF6EE", graze=g)
            gaay(ctx, 820, FY + 60, 0.40, t + 2, "#E8C8A0", flip=True, graze=1 - g)   # a calf
            jump = 30 * abs(math.sin(t * 6))
            _contact_shadow(ctx, 560, FY + 8, rx=60, a=0.45)
            gwala(ctx, 560, FY - jump, 0.46, t, "gw3", mood="joy", joints=((-130, -800), (-120, -930), (130, -800), (120, -930)), kinds=("open", "open"))
            _contact_shadow(ctx, 680, FY + 8, rx=70, a=0.45)
            gopi(ctx, 680, FY, 0.58, t, "gopi2", mood="smile")
            ctx.restore()
            for k in range(12):                                               # the rain stops at the rock's edge
                rx = 40 + 30 * k
                line(ctx, [(rx, 200 + 40 * ((t * 3 + k) % 1)), (rx - 10, 240 + 40 * ((t * 3 + k) % 1))], hexc("#C8D8EC"), 2.6, 0.5)
        _film_grain(ctx, t)


class Sikh(Cued):
    def beats(self, d):
        return {"c": max(1.8, self.cue("PAR VO", d * 0.5) - 0.05)}

    def events(self, d):
        return [(0.3, "shimmer"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        tx, ty = tip(540, FY, 0.74)
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(2.2, 2.0, u), tx, ty + 40, 540, 760)
            braj(ctx, t, "storm")
            parvat(ctx, 540, ty, 0.95, t)
            glow(ctx, tx, ty + 30, 200, GOLD_L, 0.85)
            krishna_lift(ctx, 540, FY, 0.74, t)
            ctx.restore()
            for k in range(6):                                                # light flowing from the finger alone
                q = (t * 0.8 + k / 6) % 1
                soft(ctx, 540 + 160 * math.cos(k + t), 760 - 300 * q, 14, 14, GOLD_L, 0.8 * (1 - q))
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            braj(ctx, t, "storm")
            ctx.restore()
            ctx.rectangle(0, 0, W, H)
            rgba(ctx, hexc("#1A1006"), 0.3)
            ctx.fill()
            glow(ctx, 540, 620, 700, GOLD_L, 0.55)
            s = lerp(2.4, 2.55, u)
            krishna_lift(ctx, 540, 660 + 800 * s, s, t, look=-0.3 + 0.6 * u)
            dv.petals(ctx, t, n=14, seed=4, a=0.7)
        _film_grain(ctx, t)


class Saath(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("TO BADE", d * 0.4) - 0.05), "z": self.cue("TOOFAAN", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.3, "shimmer"), (b["c"], "whoosh"), (b["z"], "zap"), (b["z"] + 0.2, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tx, ty = tip(540, FY, 0.74)
        if t < b["c"]:
            u = ease_in_out(clamp(t / b["c"]))
            ctx.save()
            camera(ctx, lerp(1.3, 1.2, u), 540, 1100, 540, 1000)
            braj(ctx, t, "storm")
            shelter_glow(ctx, 1.2)
            parvat(ctx, 540, ty, 0.95, t)
            for k, (x, who, s) in enumerate(((180, "gw2", 0.62), (330, "gopi1", 0.60), (480, "gw3", 0.48), (620, "gw1", 0.62), (780, "gopi2", 0.60), (920, "gw4", 0.50))):
                _contact_shadow(ctx, x, FY + 8, rx=70, a=0.45)
                arms = ((-150, -600), (-230, -560), (150, -600), (230, -560))     # arms linked with the neighbours
                if who.startswith("gopi"):
                    gopi(ctx, x, FY, s, t, who, mood="smile", joints=arms, kinds=("open", "open"))
                else:
                    gwala(ctx, x, FY, s, t, who, mood="smile", joints=arms, kinds=("open", "open"))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["c"]) / max(0.5, d - b["c"])))
            hit = clamp(1 - abs(t - b["z"]) / 0.25)
            ctx.save()
            ctx.translate(6 * hit * math.sin(t * 50), 0)
            payoff_picture(ctx, t, lerp(1.0, 1.04, u))
            ctx.restore()
            bolt(ctx, 300, -60, 520, 300, 17, hit)                            # the bolt breaks on the rock
            if t > b["z"]:
                sparkle_burst(ctx, 520, 320, clamp((t - b["z"]) / 0.7), n=24, r=300)
            flash(ctx, t, b["z"], hexc("#E0ECFF"), 0.5, 0.25)
        _film_grain(ctx, t)


class Cta(Cued):
    def beats(self, d):
        return {"c": max(2.0, self.cue("TO COMMENT", d * 0.5) - 0.05)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(0.3, "ghanti"), (c, "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.05, u), 540, 900, 540, 900)
            braj(ctx, t, "clear")
            indra_cloud(ctx, 820, 520, 0.36, t, a=0.9, bow=1.0)
            glow(ctx, 540, 760, 560, GOLD_L, 0.55)
            rays(ctx, 540, 700, t, 0.4)
            _contact_shadow(ctx, 540, FY + 8, rx=110, a=0.45)
            m.krishna(ctx, 540, FY, 0.78, t, pose="bless")
            for x, who, s in ((160, "gw1", 0.60), (300, "gopi1", 0.58), (780, "gw2", 0.60), (920, "gw3", 0.46)):
                _contact_shadow(ctx, x, FY + 8, rx=70, a=0.45)
                if who.startswith("gopi"):
                    gopi(ctx, x, FY, s, t, who, mood="joy", joints=NAMASTE, kinds=(None, None))
                else:
                    gwala(ctx, x, FY, s, t, who, mood="joy", joints=NAMASTE, kinds=(None, None))
            gaay(ctx, 680, FY + 70, 0.42, t, "#FBF6EE", flip=True)
            dv.petals(ctx, t, n=18, seed=6, a=0.8)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            braj(ctx, t, "clear")
            ctx.restore()
            glow(ctx, 540, 620, 720, GOLD_L, 0.6)
            rays(ctx, 540, 560, t, 0.5)
            s = lerp(2.45, 2.6, u)
            m.krishna(ctx, 540, 690 + 800 * s, s, t, pose="bless")
            sparkle_burst(ctx, 540, 640, clamp((t - c) / 0.9), n=24, r=420)
            dv.petals(ctx, t, n=22, seed=8, a=0.85)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            payoff_picture(ctx, 0.0)
            hook_text(ctx, 0.0, "KRISHNA NE LATHIYAN", "KYUN LAGWAYI?", y=250)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Kyun, Toofan, Sharan, Uthaya, Kaha, Bole, Thaama, Saat, Sikh, Saath, Cta]
SCENE_CLASSES = {"kyun": Kyun, "toofan": Toofan, "sharan": Sharan, "uthaya": Uthaya, "kaha": Kaha, "bole": Bole, "thaama": Thaama,
                 "saat": Saat, "sikh": Sikh, "saath": Saath, "cta": Cta}

UPLOAD = {
    "titles": [
        "Krishna Ne Govardhan Par Sabki Lathi Kyun Lagwayi? #shorts",
        "Krishna Akele Govardhan Utha Sakte The... Phir Lathiyan Kyun? #shorts",
        "Govardhan Ka Asli Rahasya: Krishna Ne Gwalon Se Kya Kaha? #shorts",
    ],
    "thumb_text": "SABKI LATHI KYUN?",
    "queries": ["krishna govardhan lathi", "govardhan parvat katha", "krishna ne govardhan kyun uthaya", "govardhan leela ekta"],
    "description": (
        "Krishna govardhan lathi ka rahasya: jo Shri Krishna poori srishti ka bhaar utha sakte hain, unhone Govardhan parvat uthaate "
        "waqt gwalon ki chhoti chhoti lathiyan kyun lagwaayi?\n\n"
        "Indra dev ke ghamand aur gusse se Braj mein bhayaanak toofan aaya. Sab log Shri Krishna ki sharan mein pahunche, aur Krishna ne "
        "apni chhoti ungli par poora Govardhan parvat utha liya. Phir unhone har Brajvaasi se apni lathi lagaane ko kaha. Saat din tak "
        "toofan chala, par Braj mein ek boond bhi nahi giri. Krishna sikhana chahte the ki jab hum saath khade hote hain, to bada se "
        "bada toofan bhi humein gira nahi sakta.\n\n"
        "Srot: Shrimad Bhagavat Puran, Dasham Skandh (adhyay 24-25). Gwal-baalon ki lathi ka varnan Braj ki lok parampara aur "
        "bhakti kaviyon ki rachnaon mein milta hai."
    ),
    "tags": [
        "krishna govardhan lathi", "govardhan parvat katha", "govardhan leela", "krishna ne govardhan uthaya", "indra ka ghamand",
        "ekta ki shakti", "shri krishna", "krishna katha", "braj ki katha", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#ShriKrishna", "#Govardhan"],
    "pinned_comment": (
        "Govardhan kisne uthaya: Krishna ki UNGLI ne, ya sabki LATHI ne? 🙏 Apna jawaab aur wajah likho. Jai Shri Krishna!"
    ),
}


def thumbnail(ctx):
    """The payoff picture: Govardhan on Krishna's finger with the lathis of all of Braj under it."""
    payoff_picture(ctx, 0.6, 1.02)
    hook_text(ctx, 0.0, "KRISHNA NE LATHIYAN", "KYUN LAGWAYI?", y=170)
    _film_grain(ctx, 0.6, step=10, alpha=0.03)
