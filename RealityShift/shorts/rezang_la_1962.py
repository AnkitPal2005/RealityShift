"""Reality Shift Short - "Battle of Rezang La 1962: Major Shaitan Singh Aur 120 Jawan" (~56 s, 9 scenes). PAPER CUT-OUT.

Slot: Fri 25 Dec 2026 #2 (Reality Shift Battles & History). Rebuilt 23 Dec 2026 to the RS paper cut-out standard
(garibpur_1971 pattern); shared paper props (peaks, sangars, enemy silhouettes, LMG, mortar, flares) come from
walong_1962.

  1. hook    - Night, 16,000 ft snow ridge: LMG and rifle behind a stone sangar, enemy waves climbing, flares
  2. chushul - Paper map: CHUSHUL airstrip, the REZANG LA pin; cut: the ridge, Ahir jawans of C Company, the Major
  3. topen   - Cross-section: an Indian gun fires, the shell hits the crest in between; NO ARTILLERY
  4. hamla   - Dawn: shells burst along the sangars; waves climb the nullah
  5. jawab   - The LMG and the 3-inch mortar answer; the waves fall back; 1000 bombs -> 7 left
  6. major   - Major Shaitan Singh runs from post to post under MG fire, and is hit
  7. chhodo  - Two jawans carry him on a blanket stretcher; MG fire; he orders them off; he stays by a boulder
  8. twist   - Later: the search party finds the jawans in their trenches, weapons in hand; 114 of 120; the PVC
  9. end     - Dawn at the Rezang La memorial, tricolour, salute; paper question card

Facts (see SOURCES): 18 Nov 1962, Rezang La, Chushul sector, Ladakh, at about 16,000 ft (PVC citation). C Company,
13 Kumaon (about 120 men, mostly Ahirs of Haryana) under Maj Shaitan Singh. An intervening crest kept Indian
artillery from supporting the position. Chinese artillery and mortar fire at dawn, then repeated attacks up a nullah.
Of about 1,000 mortar bombs, all but seven were fired (IDSA account - said as "बताए जाते हैं"). The Major moved from
post to post and was seriously wounded; two men trying to evacuate him came under MG fire; he ordered them to leave
him; he died behind a boulder. The men were later found dead in their trenches, still holding their weapons; 114 of
the 120 fell (MoD / memorial figure). Param Vir Chakra, posthumous.
"""

import math
import random
import sys

import cairo

from core import airwar as aw
from core import delivery
from core import engine
from core import figures as fg
from core import lego
from core import papercut as pc
from core.engine import *  # noqa: F401,F403
from core.figures import form, mix, person, soft, stroke
from shorts.chabahar import Cued
from shorts.walong_1962 import (aim_arms, bomb_arc, burst, flare, ground, lmg, mortar, muzzle, paper_poly, peaks,
                                piece, sangar, slope_y, wave)

TOPIC = "BATTLE OF REZANG LA 1962 MAJOR SHAITAN SINGH 13 KUMAON"
OUTPUTS = {"edge": "rezang_la_1962_short.mp4", "files": "rezang_la_1962_short.mp4"}
LEGO = {"header": "paper", "caption": "paper_none", "transition": "tear", "palette": "glacier", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 104
MUSIC_STYLE = "march"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 59.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")
WHITE = (1, 1, 1)

SOURCES = [
    "Gazette of India - Param Vir Chakra citation, Major Shaitan Singh, 13 Kumaon (posthumous): company at Rezang La, "
    "Chushul sector, at about 16,000 ft; heavy artillery, mortar and small-arms fire on 18 Nov 1962; moved from post to "
    "post and was seriously wounded.",
    "Ministry of Defence, History Division - History of the Conflict with China, 1962 (Chushul sector): C Company "
    "13 Kumaon, about 120 men, 114 killed; PIB / MoD, 18 Nov 2021 - rededication of the Rezang La War Memorial.",
    "MP-IDSA, 'Lest We Forget: The Battle of Rezang La' - position crested for Indian artillery; attacks up the nullah; "
    "all but seven of about 1,000 mortar bombs fired; two men evacuating the wounded Major came under MG fire and he "
    "ordered them to leave him; the men found in their trenches still holding their weapons.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Night snow ridge: LMG and rifle behind a stone sangar, enemy waves climbing, flares",
       [("सोलह हज़ार फीट पर,", "SOLAH HAZAAR FEET PAR,"),
        ("एक सौ बीस भारतीय जवान,", "EK SAU BEES BHARATIYA JAWAN,"),
        ("सामने कहीं बड़ी चीनी फौज...", "SAAMNE KAHIN BADI CHEENI FAUJ..."),
        ("फिर भी चौकी नहीं छोड़ी।", "PHIR BHI CHAUKI NAHI CHHODI.")], "hook", RED),
    _s("chushul", "Paper map of Chushul and Rezang La; cut to the ridge: C Company jawans, then the Major",
       [("अठारह नवंबर बासठ, लद्दाख का चुशूल।", "ATHAARAH NOVEMBER BAASATH, LADAKH KA CHUSHUL."),
        ("तेरह कुमाऊं की चार्ली कंपनी, ज़्यादातर अहीर जवान,", "TERAH KUMAON KI CHARLIE COMPANY, ZYAADATAR AHIR JAWAN,"),
        ("कमान मेजर शैतान सिंह के हाथ।", "KAMAAN MAJOR SHAITAN SINGH KE HAATH.")], "tell", SKY),
    _s("topen", "Cross-section: an Indian gun fires, the shell hits the crest in between; NO ARTILLERY",
       [("पर बीच की एक पहाड़ी के कारण,", "PAR BEECH KI EK PAHAADI KE KAARAN,"),
        ("भारतीय तोपें यहां तक मार ही नहीं सकती थीं।", "BHARATIYA TOPEN YAHAN TAK MAAR HI NAHI SAKTI THEEN.")], "build", GOLD),
    _s("hamla", "Dawn: shells burst along the sangars; waves climb the nullah",
       [("सुबह चीनी तोपों और मोर्टारों ने गोले बरसाए,", "SUBAH CHEENI TOPON AUR MORTARON NE GOLE BARSAAYE,"),
        ("फिर नाले के रास्ते हमले की लहरें ऊपर चढ़ीं।", "PHIR NAALE KE RAASTE HAMLE KI LEHREIN OOPAR CHADHEEN.")], "build", RED),
    _s("jawab", "LMG and 3-inch mortar answer, the waves fall back; 1000 bombs, 7 left",
       [("जवानों ने उन्हें पास आने दिया,", "JAWANON NE UNHEN PAAS AANE DIYA,"),
        ("फिर मशीनगन और मोर्टार से जवाब।", "PHIR MACHINE GUN AUR MORTAR SE JAWAAB."),
        ("लहरें लौट गईं।", "LEHREIN LAUT GAYEEN."),
        ("हज़ार मोर्टार बमों में, सिर्फ सात बचे बताए जाते हैं।", "HAZAAR MORTAR BAMON MEIN, SIRF SAAT BACHE BATAAYE JAATE HAIN.")],
       "punch", GOLD),
    _s("major", "Major Shaitan Singh runs from post to post under MG fire and is hit",
       [("मेजर शैतान सिंह खुले में चौकी-चौकी हौसला बढ़ाते रहे,", "MAJOR SHAITAN SINGH KHULE MEIN CHAUKI-CHAUKI HAUSLA BADHAATE RAHE,"),
        ("तभी गंभीर रूप से घायल हुए।", "TABHI GAMBHEER ROOP SE GHAAYAL HUE.")], "punch", RED),
    _s("chhodo", "Two jawans carry him; MG fire; he orders them off; he stays by a boulder",
       [("दो जवान उन्हें उठाकर चले, तो मशीनगन बरसी।", "DO JAWAN UNHEN UTHAAKAR CHALE, TO MACHINE GUN BARSI."),
        ("मेजर ने उन्हें जान बचाने का हुक्म दिया,", "MAJOR NE UNHEN JAAN BACHAANE KA HUKM DIYA,"),
        ("और खुद एक चट्टान के पीछे रह गए।", "AUR KHUD EK CHATTAAN KE PEECHHE REH GAYE.")], "low", SKY),
    _s("twist", "Search party finds the jawans in their trenches, weapons in hand; 114 of 120; the PVC",
       [("बाद में खोज दल को जवान अपनी खाइयों में,", "BAAD MEIN KHOJ DAL KO JAWAN APNI KHAAIYON MEIN,"),
        ("हथियार थामे मिले।", "HATHIYAAR THAAME MILE."),
        ("एक सौ बीस में एक सौ चौदह शहीद।", "EK SAU BEES MEIN EK SAU CHAUDAH SHAHEED."),
        ("मेजर को मरणोपरांत परमवीर चक्र।", "MAJOR KO MARANOPARAANT PARAMVEER CHAKRA.")], "punch", SAFFRON),
    _s("end", "Dawn at the Rezang La memorial, tricolour, salute; paper question card",
       [("मोर्चा हथियार से नहीं, हौसले से थमता है।", "MORCHA HATHIYAAR SE NAHI, HAUSLE SE THAMTA HAI."),
        ("रेज़ांग ला की कौन सी बात आपको छू गई?", "REZANG LA KI KAUN SI BAAT AAPKO CHHU GAYI?"),
        ("नीचे लिखिए।", "NEECHE LIKHIYE.")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "REZANG": GOLD, "SHAITAN": GOLD, "KUMAON": SAFFRON, "AHIR": SAFFRON, "CHUSHUL": SKY, "TOPEN": RED,
    "MORTAR": RED, "SAAT": RED, "HUKM": GOLD, "PARAMVEER": GOLD, "HAUSLE": GREEN,
}

# ============================================================ cast (13 Kumaon, winter 1962)
FG = 1660
WOOL = (hexc("#8A8A5E"), hexc("#5E5E3A"), hexc("#2A2A18"))
fg.WHO.setdefault("rz_major", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "beret",
                               "hatc": (hexc("#3A3A3E"), hexc("#18181C"), hexc("#050507")), "tache": "#17131C",
                               "hair": "#17131C", "age": 0.4, "iris": "#3A2414", "medals": 0, "rank": True})   # Maj Shaitan Singh
fg.WHO.setdefault("rz_jawan", {"skin": fg.DEEP, "cloth": WOOL, "hat": "hood", "hatc": WOOL, "tache": "#17131C",
                               "hair": "#17131C", "age": 0.2, "iris": "#3A2414", "medals": 0, "glove": fg.GLOVE})  # Ahir jawan
fg.WHO.setdefault("rz_lmg", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "helmet", "hatc": fg.OLIVE, "tache": "#17131C",
                             "hair": "#17131C", "age": 0.3, "iris": "#3A2414", "medals": 0})                    # LMG gunner
fg.WHO.setdefault("rz_mortar", {"skin": fg.DEEP, "cloth": fg.KHAKI, "hat": "helmet", "hatc": fg.KHAKI, "tache": "#2A2420",
                                "hair": "#2A2420", "age": 0.55, "iris": "#3A2414", "medals": 1})               # mortar havildar
fg.WHO.setdefault("rz_carrier", {"skin": fg.TAN, "cloth": fg.PARKA_K, "hat": "hood", "hatc": fg.PARKA_K,
                                 "tache": "#241E1C", "hair": "#241E1C", "age": 0.25, "iris": "#3A2414", "medals": 0,
                                 "glove": fg.GLOVE})                                                           # carries the Major
fg.WHO.setdefault("rz_search", {"skin": fg.FAIR, "cloth": fg.PARKA, "hat": "hood", "hatc": fg.PARKA, "tache": "#5A5450",
                                "hair": "#5A5450", "age": 0.6, "iris": "#4A3A22", "medals": 0, "rank": True,
                                "glove": fg.GLOVE})                                                            # search party officer


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ props

def boulder(ctx, x, y, s=1.0, seed=0):
    r = random.Random(seed)
    pts = []
    for k in range(14):
        a = math.pi + k * math.pi / 13
        rr = (170 + r.uniform(-25, 25)) * s
        pts.append((x + rr * 1.3 * math.cos(a), y + rr * math.sin(a) * 1.05))
    paper_poly(ctx, pts, "#6A6E76", shadow=0.3, down=False)
    paper_poly(ctx, [(x - 120 * s, y - 150 * s), (x - 20 * s, y - 185 * s), (x + 90 * s, y - 160 * s), (x + 10 * s, y - 140 * s)],
               "#EEF4FA", shadow=0, edge=False, down=False)
    line(ctx, [(x - 60 * s, y - 80 * s), (x - 10 * s, y - 40 * s)], hexc("#4A4E56"), 4 * s)


def field_gun(ctx, x, y, s=1.0, fire=0.0):
    """A field gun from the side, barrel up to the right."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    line(ctx, [(-40, -40), (-200, 0)], hexc("#3E4430"), 16)
    line(ctx, [(0, -60), (230, -170)], hexc("#2A2E22"), 26)
    line(ctx, [(0, -62), (230, -172)], hexc("#6A7450"), 14)
    form(ctx, [(-40, -110), (60, -120), (60, -20), (-40, -20)], hexc("#7A8458"), hexc("#2E3420"), (0, -120), (0, -20), w=1.4)
    circle(ctx, 0, -40, 50, hexc("#1A1A16"))
    circle(ctx, 0, -40, 32, hexc("#5A5E4A"))
    circle(ctx, 0, -40, 10, hexc("#1A1A16"))
    if fire > 0:
        soft(ctx, 260, -190, 110 * fire, 80 * fire, hexc("#FFF0B0"), fire)
        soft(ctx, 300, -220, 200 * fire, 130 * fire, hexc("#B8B0A0"), 0.6 * fire)
    ctx.restore()


def chushul_map(ctx, tq, pin=0.0, arrow=0.0):
    """Torn paper map: Ladakh hills, a lake, CHUSHUL with its airstrip, the REZANG LA pin to the south-east."""
    ctx.set_source_rgb(*hexc("#E6D8B4"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(34):
        line(ctx, [(-100 + 60 * k, -200), (-100 + 60 * k, H + 200)], hexc("#C8B88A"), 1.2, 0.5)
        line(ctx, [(-200, 60 * k), (W + 200, 60 * k)], hexc("#C8B88A"), 1.2, 0.5)
    r = random.Random(5)
    for k in range(40):
        x, y = r.uniform(-60, 1140), r.uniform(560, 1800)
        for j in range(3):
            line(ctx, [(x + j * 14, y), (x + j * 14 + 20, y - 26), (x + j * 14 + 40, y)], hexc("#A8906A"), 3, 0.6)
    ctx.save()
    ctx.translate(560, 720)
    ctx.rotate(-0.25)
    ctx.scale(1, 0.32)
    ctx.arc(0, 0, 300, 0, math.tau)
    ctx.restore()
    rgba(ctx, hexc("#7AA6C8"), 0.9)
    ctx.fill()
    east = [(900, 400), (1400, 400), (1400, 1800), (980, 1800), (900, 1500), (960, 1200), (860, 900)]
    ctx.move_to(*east[0])
    for p in east[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    rgba(ctx, hexc("#C89A6A"), 0.45)
    ctx.fill()
    ctx.move_to(860, 900)
    for p in ((960, 1200), (900, 1500), (980, 1800)):
        ctx.line_to(*p)
    ctx.move_to(860, 900)
    ctx.line_to(900, 400)
    ctx.set_dash([20, 12])
    stroke(ctx, hexc("#8A1A14"), 6)
    ctx.set_dash([])
    ctx.save()                                             # Chushul airstrip
    ctx.translate(330, 1000)
    ctx.rotate(-0.3)
    rrect(ctx, -110, -16, 220, 32, 6)
    rgba(ctx, hexc("#5A5A54"))
    ctx.fill()
    for k in range(5):
        line(ctx, [(-90 + 45 * k, 0), (-70 + 45 * k, 0)], hexc("#F4F0E0"), 4)
    ctx.restore()
    pc.paper_label(ctx, 330, 900, ["CHUSHUL"], size=48, bg=hexc("#FFF2D0"), seed=4)
    k = _ease(pin)
    circle(ctx, 700, 1330, 20 + 40 * (1 - k) * (pin > 0), hexc("#D8281E"), 0.9 if pin > 0 else 0.5)
    pc.paper_label(ctx, 700, 1430, ["REZANG", "LA"], red=("REZANG",) if pin > 0 else (), size=52, bg=hexc("#FFF2D0"), seed=5)
    pc.paper_label(ctx, 200, 640, ["LADAKH"], size=44, bg=hexc("#F2E2BE"), seed=6, rot=0.03)
    if arrow > 0:
        q = _ease(arrow)
        x0, y0, x1, y1 = 1060, 1250, 760, 1320
        xe, ye = lerp(x0, x1, q), lerp(y0, y1, q)
        line(ctx, [(x0, y0), (xe, ye)], hexc("#D8281E"), 22)
        ang = math.atan2(y1 - y0, x1 - x0)
        ctx.move_to(xe + 46 * math.cos(ang), ye + 46 * math.sin(ang))
        for da in (2.4, -2.4):
            ctx.line_to(xe + 46 * math.cos(ang + da), ye + 46 * math.sin(ang + da))
        ctx.close_path()
        rgba(ctx, hexc("#D8281E"))
        ctx.fill()


def pvc_medal(ctx, x, y, s=1.0, shine=0.0):
    """Param Vir Chakra: purple ribbon, round bronze medal, four Vajras around the State Emblem disc."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-70, -330), (70, -330), (70, -170), (0, -140), (-70, -170)], hexc("#8A4AB8"), hexc("#3A1A5A"), (0, -330), (0, -140),
         k=0.02, w=1.6)
    circle(ctx, 0, 0, 160, hexc("#5A3A1A"))
    g = cairo.RadialGradient(-50, -60, 10, 0, 0, 160)
    g.add_color_stop_rgb(0, *hexc("#F2C27A"))
    g.add_color_stop_rgb(1, *hexc("#8A5A26"))
    ctx.set_source(g)
    ctx.arc(0, 0, 150, 0, math.tau)
    ctx.fill()
    ctx.arc(0, 0, 150, 0, math.tau)
    stroke(ctx, hexc("#5A3A1A"), 4)
    for k in range(4):
        ctx.save()
        ctx.rotate(k * math.pi / 2)
        ctx.move_to(0, -40)
        ctx.curve_to(-26, -70, -22, -110, 0, -134)
        ctx.curve_to(22, -110, 26, -70, 0, -40)
        rgba(ctx, hexc("#6A4218"))
        ctx.fill()
        line(ctx, [(0, -50), (0, -126)], hexc("#F6D69A"), 3, 0.8)
        ctx.restore()
    circle(ctx, 0, 0, 36, hexc("#6A4218"))
    circle(ctx, 0, 0, 26, hexc("#E8B86A"))
    if shine > 0:
        glow(ctx, -60, -70, 140, hexc("#FFF6D0"), 0.6 * shine)
    ctx.restore()


def frozen(ctx, fn, a=0.45):
    """Draw fn() and lay a frost of snow-white over it (the men found at their posts)."""
    ctx.push_group()
    fn()
    pat = ctx.pop_group()
    ctx.set_source(pat)
    ctx.paint()
    ctx.set_source_rgba(0.88, 0.94, 1.0, a)
    ctx.mask(pat)


# ============================================================ backdrops

def rezang_ridge(ctx, tq, night=1.0):
    """Rezang La at 16,000 ft: bare snow peaks, the saddle, a long snow slope falling away to the right (the nullah)."""
    day = ("#6E9CCC", "#9CC0E0", "#CCDDEA", "#ECF0F2")
    nite = ("#060A16", "#0E1628", "#1A2440", "#283454")
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), night) for a, b in zip(day, nite)), seed=71, top=120, span=900)
    if night > 0.5:
        r = random.Random(2)
        for _ in range(40):
            circle(ctx, r.uniform(0, W), r.uniform(150, 800), r.uniform(1.5, 3.5), (1, 1, 1), 0.6)
    peaks(ctx, 980, mix(hexc("#B8C8DA"), hexc("#3A4864"), night), seed=72, n=4, h=(320, 560), snow=0.55,
          snowcol=mix(hexc("#FAFCFE"), hexc("#A8B8D0"), night))
    slope = [(-300, 1150), (200, 1120), (520, 1160), (800, 1080), (1000, 1000), (1400, 980)]
    ground(ctx, slope, mix(hexc("#DCE6EE"), hexc("#46546E"), night), seed=73)
    ctx.move_to(600, 1600)                               # the nullah: a dark gully running up the slope
    ctx.curve_to(760, 1400, 820, 1250, 980, 1040)
    ctx.line_to(1040, 1040)
    ctx.curve_to(920, 1260, 900, 1420, 820, 1700)
    ctx.close_path()
    rgba(ctx, mix(hexc("#A8B8C8"), hexc("#1E2638"), night))
    ctx.fill()
    return [(1010, 1050), (930, 1180), (860, 1320), (790, 1460)]


def crest_section(ctx, tq):
    """Side cut through the ground: Chushul plain and a gun on the left, the crest in between, Rezang La on the right."""
    pc.paper_sky(ctx, (hexc("#7AA4CC"), hexc("#A4C4DE"), hexc("#CADCEA"), hexc("#E6EEF2")), seed=81, top=120, span=900)
    peaks(ctx, 1000, "#A8B8CC", seed=82, n=5, h=(200, 360), snow=0.5)
    prof = [(-300, 1420), (300, 1410), (420, 1220), (540, 900), (640, 1120), (760, 1180), (880, 980), (1000, 940), (1400, 960)]
    ground(ctx, prof, "#8A8070", snow="#F2F6FA", seed=83)
    for k in range(3):
        sangar(ctx, 880 + 70 * k, 990 - 20 * k + (30 if k == 0 else 0), 90, 40, seed=84 + k, col="#6E747C")
    return prof


def dawn_ridge(ctx, tq):
    """Rezang La at first light: pale gold sky, the same peaks, the sangar line along the crest."""
    pc.paper_sky(ctx, (hexc("#2A3458"), hexc("#5A6A98"), hexc("#D89A78"), hexc("#F2D2A8")), seed=91, top=120, span=900)
    peaks(ctx, 980, "#8A90AC", seed=72, n=4, h=(320, 560), snow=0.55, snowcol="#F6E6DA")
    slope = [(-300, 1250), (200, 1230), (520, 1260), (800, 1180), (1000, 1100), (1400, 1080)]
    ground(ctx, slope, "#C8CCD6", seed=92)
    return slope


def snowfield(ctx, tq):
    """Bright day after the battle: deep snow, blue shadows, the trench line half buried."""
    pc.paper_sky(ctx, (hexc("#5E92C8"), hexc("#8CB8E0"), hexc("#BCD6EC"), hexc("#E6F0F6")), seed=101, top=120, span=900)
    pc.disc(ctx, 860, 380, 70, "#FFF8E0", a=0.9)
    peaks(ctx, 1000, "#B4C4D8", seed=72, n=4, h=(320, 560), snow=0.6)
    slope = [(-300, 1240), (300, 1220), (700, 1250), (1400, 1210)]
    ground(ctx, slope, "#EEF4FA", seed=102)
    return slope


def memorial_bg(ctx, tq):
    pc.paper_sky(ctx, (hexc("#22305A"), hexc("#4A5E92"), hexc("#E8A060"), hexc("#FCE29A")), seed=111, top=120, span=900)
    pc.rays(ctx, 540, 980, 18, 1400, "#F6C86A", "#FFE0A0", rot=tq * 0.08, a=0.22)
    pc.disc(ctx, 540, 980, 110, "#FFE6A0", a=0.95)
    peaks(ctx, 1150, "#6A5A78", seed=112, n=5, h=(260, 460), snow=0.5, snowcol="#FAE6D6")
    ground(ctx, [(-300, 1480), (300, 1460), (800, 1470), (1400, 1450)], "#D8D4CC", seed=113)


def obelisk(ctx, x, y, s=1.0):
    """The Rezang La memorial: plinth, a tall pointed column, a dark plaque of names."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k, (w, h) in enumerate(((560, 60), (460, 60))):
        paper_poly(ctx, [(-w / 2, -60 * k), (-w / 2, -60 * k - h), (w / 2, -60 * k - h), (w / 2, -60 * k)],
                   mix(hexc("#A89E8E"), hexc("#6E665A"), 0.25 * k), shadow=0.25, down=False)
    paper_poly(ctx, [(-80, -120), (-60, -900), (0, -990), (60, -900), (80, -120)], "#CFC6B6", shadow=0.3, down=False)
    rrect(ctx, -54, -520, 108, 260, 6)
    rgba(ctx, hexc("#2A2A2E"))
    ctx.fill()
    for k in range(10):
        line(ctx, [(-36, -500 + 24 * k), (36, -500 + 24 * k)], hexc("#C8B070"), 3, 0.8)
    circle(ctx, 0, -640, 30, hexc("#8A6A34"))
    ctx.restore()


# ============================================================ helpers for people

def shooter(ctx, who, x, y, s, tq, gun, fire, flip=False, mood="firm", seed=0, frost=0.0):
    """A jawan firing over a sangar (pose none + own arms); the flash is drawn outside the cut-out."""
    fn = lambda: person(ctx, x, y, s, tq, who, pose="none", mood=mood, flip=flip,
                        arms=lambda: aim_arms(ctx, fg.WHO[who], gun, recoil=fire))
    if frost:
        piece(ctx, lambda: frozen(ctx, fn, frost), x, tq, s=s, w=540, feet=y, seed=seed)
    else:
        piece(ctx, fn, x, tq, s=s, w=540, feet=y, seed=seed)
        muzzle(ctx, x, y, s, flip, fire, gun=gun)


# ============================================================ scenes

class Hook(Cued):
    """Frame 0: close on the LMG gunner firing into the night; pull out: the sangar, flares, the enemy waves climbing."""
    accent = RED

    def beats(self, d):
        return {"j": self.cue("JAWAN", d * 0.30), "f": self.cue("FAUJ", d * 0.55), "c": self.cue("CHHODI", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["j"], "tick"), (b["f"], "whoosh"), (b["c"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = _ease(tq / max(b["f"], 0.1))
        fire = 0.6 + 0.4 * math.sin(tq * 40)
        sx, sy = pc.shake(tq, 0.0, amp=16, decay=5)
        ctx.save()
        ctx.translate(sx, sy)
        push = _ease((tq - b["c"] + 0.6) / 1.0)
        pc.cam(ctx, lerp(lerp(470, 540, u), 760, push), lerp(1140, 1240, push), lerp(lerp(1.6, 1.0, u), 1.45, push), k=1.0,
               ay=lerp(lerp(1000, 1100, u), 1000, push))
        path = rezang_ridge(ctx, tq, night=1.0)
        flare(ctx, 760, 300, tq, seed=1)
        flare(ctx, 300, 420, tq, a=0.7, seed=4)
        wave(ctx, tq, path, 12, 1.6 * clamp(tq / max(d, 0.1)) - 0.3, 0.14, 0.34, seed=3)
        aw.tracers(ctx, tq, 560, 1240, 1000, 1260, n=8, spread=90, w=5)
        if tq > 0.5:
            shooter(ctx, "rz_jawan", 170, 1660, 0.56, tq, "rifle", max(0.0, math.sin(tq * 9)), seed=2)
        shooter(ctx, "rz_lmg", 520, 1640, 0.62, tq, "lmg", fire, seed=1)
        sangar(ctx, 420, 1660, 760, 200, seed=5, col="#4A4E58", snow="#8E9CB4")
        ctx.restore()
        pc.bits(ctx, tq, n=28, seed=6, cols=("#FFFFFF", "#DCEAF8"), fall=140, drift=60, size=(4, 9), a=0.85)
        pc.pulse(ctx, (tq - b["c"]) / 0.6, a=0.45)
        pc.label(ctx, 540, 300, ["16,000", "FEET"], t - 0.05, red=("16,000",), size=104, seed=1)
        pc.label(ctx, 540, 440, ["120", "JAWAN"], t - b["j"], red=("120",), size=90, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Chushul(Cued):
    """Map: Chushul's airstrip, the red pin on Rezang La. Cut: on the ridge two Ahir jawans, then the Major points."""
    accent = SKY

    def beats(self, d):
        return {"k": self.cue("KUMAON", d * 0.35), "m": self.cue("SHAITAN", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "tick"), (0.6, "thud"), (b["k"], "whoosh"), (b["m"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["k"]:
            k = _ease(tq / max(b["k"], 0.1))
            ctx.save()
            pc.cam(ctx, lerp(540, 620, k), lerp(1000, 1200, k), lerp(1.0, 1.3, k), k=k)
            chushul_map(ctx, tq, pin=(tq - 0.4) / 0.6, arrow=(tq - 1.0) / 0.8)
            ctx.restore()
            pc.label(ctx, 540, 300, ["18", "NOV", "1962"], t - 0.05, red=("18",), size=96, seed=3)
        else:
            u = tq - b["k"]
            ctx.save()
            pc.cam(ctx, 540, lerp(1200, 1150, _ease(u / 2)), lerp(1.12, 1.0, _ease(u / 2)), k=0.3)
            dawn_ridge(ctx, tq)
            for x, who, sc, seed, pose in ((200, "rz_jawan", 0.7, 3, "guard"), (430, "rz_lmg", 0.66, 4, "attention")):
                piece(ctx, lambda x=x, who=who, sc=sc, pose=pose: person(ctx, x, 1700, sc, tq, who, pose=pose, mood="firm"), x, tq,
                      s=sc, feet=1700, seed=seed, enter=b["k"] + 0.15 * seed - 0.4, side=-1)
            if tq > b["m"] - 0.2:
                piece(ctx, lambda: person(ctx, 800, 1740, 0.9, tq, "rz_major", pose="point" if tq < b["m"] + 1.2 else "salute",
                                          mood="speak", flip=True), 800, tq, s=0.9, feet=1740, seed=5, enter=b["m"] - 0.2, side=1)
            ctx.restore()
            pc.label(ctx, 540, 300, ["13", "KUMAON"], t - b["k"], red=("13",), size=100, seed=4)
            if tq > b["m"]:
                pc.label(ctx, 540, 440, ["MAJOR", "SHAITAN", "SINGH"], t - b["m"], red=("SHAITAN",), size=72, bg="#FFF2D0", seed=5)
            else:
                pc.label(ctx, 540, 440, ["C", "COMPANY"], t - b["k"] - 0.4, red=("C",), size=80, bg="#FFF2D0", seed=6)
            pc.tear_in(ctx, u, col="#0E1628", seed=21)
        pc.grain(ctx)


class Topen(Cued):
    """Cross-section: the gun near Chushul fires; the shell arcs and bursts on the crest in between; the red X."""
    accent = GOLD

    def beats(self, d):
        return {"f": self.cue("TOPEN", d * 0.35), "x": self.cue("NAHI", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["f"], "boom"), (b["f"] + 0.9, "boom"), (b["x"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        fq = tq - b["f"]
        xq = _ease((tq - b["x"]) / 0.4)
        sx, sy = pc.shake(tq, b["f"] + 0.9, amp=14, decay=5)
        ctx.save()
        ctx.translate(sx, sy)
        z = lerp(1.0, 1.25, _ease(tq / max(b["f"], 0.1)))
        pc.cam(ctx, lerp(540, 600, xq), lerp(1150, 1080, xq), z * lerp(1.0, 0.92, xq), k=0.4)
        crest_section(ctx, tq)
        pc.cutout(ctx, lambda: field_gun(ctx, 160, 1420, 0.7), edge=5)
        field_gun(ctx, 160, 1420, 0.7, fire=max(0.0, 1 - fq * 3)) if fq > 0 else None
        bomb_arc(ctx, 330, 1300, 520, 930, fq / 0.9, apex=220, s=0.8)
        burst(ctx, 525, 920, (fq - 0.9) / 1.2, s=0.7)
        piece(ctx, lambda: person(ctx, 940, 985, 0.18, tq, "rz_jawan", pose="guard", mood="firm", flip=True), 940, tq, s=0.18,
              feet=985, seed=7)
        piece(ctx, lambda: person(ctx, 1010, 955, 0.17, tq, "rz_lmg", pose="guard", mood="firm", flip=True), 1010, tq, s=0.17,
              feet=955, seed=8)
        if xq > 0:
            for a0, a1 in (((380, 760), (680, 1060)), ((680, 760), (380, 1060))):
                line(ctx, [a0, (lerp(a0[0], a1[0], xq), lerp(a0[1], a1[1], xq))], (0.98, 0.96, 0.9), 40)
                line(ctx, [a0, (lerp(a0[0], a1[0], xq), lerp(a0[1], a1[1], xq))], hexc("#D8281E"), 26)
        ctx.restore()
        if tq > b["x"]:
            piece(ctx, lambda: person(ctx, 820, 2060, 1.05, tq, "rz_mortar", pose="behind", mood="strain", flip=True), 820, tq, s=1.05,
                  feet=2060, seed=9, enter=b["x"], side=1)
        pc.pulse(ctx, (tq - b["x"]) / 0.6, a=0.4)
        pc.label(ctx, 540, 300, ["BEECH", "MEIN", "PAHAADI"], t - 0.1, red=("PAHAADI",), size=88, seed=7)
        pc.label(ctx, 540, 440, ["NO", "ARTILLERY"], t - b["x"], red=("NO",), size=90, bg="#FFF2D0", seed=8)
        pc.grain(ctx)


class Hamla(Cued):
    """Dawn: shells walk along the sangar line, the jawans duck; then the waves climb the nullah."""
    accent = RED

    def beats(self, d):
        return {"n": self.cue("NAALE", d * 0.50)}

    def events(self, d):
        b = self.beats(d)
        return [(0.2, "boom"), (0.6, "boom"), (1.0, "boom"), (1.4, "boom"), (b["n"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["n"]:
            sx, sy = pc.shake(tq, 0.2 + 0.4 * int(tq / 0.4) * 0.4, amp=20, decay=5)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1300, lerp(1.25, 1.1, _ease(tq / max(b["n"], 0.1))), k=0.5)
            slope = dawn_ridge(ctx, tq)
            for i, (x, who, flip) in enumerate(((220, "rz_jawan", False), (540, "rz_mortar", True), (860, "rz_lmg", True))):
                y = 1560
                duck = 0.5 + 0.5 * math.sin(tq * 6 + i)
                piece(ctx, lambda x=x, who=who, flip=flip, duck=duck: person(ctx, x, y + 90 * duck, 0.56, tq, who,
                                                                             pose="behind" if duck > 0.5 else "guard", mood="fear",
                                                                             flip=flip), x, tq, s=0.56, feet=y + 90 * duck,
                      seed=10 + i)
                sangar(ctx, x, 1720, 300, 270, seed=20 + i, col="#6E747C")
            for k, bx in enumerate((380, 700, 80, 1000, 540)):
                q = (tq - 0.2 - 0.4 * k) / 1.0
                burst(ctx, bx, 1010 - 30 * (k % 2), q, s=0.45)
            ctx.restore()
            pc.label(ctx, 540, 300, ["TOPEN", "AUR", "MORTAR"], t - 0.1, red=("TOPEN",), size=92, seed=9)
        else:
            u = tq - b["n"]
            ctx.save()
            pc.cam(ctx, lerp(900, 860, _ease(u / 2)), lerp(1250, 1300, _ease(u / 2)), lerp(1.1, 1.5, _ease(u / 2.5)), k=0.8)
            path = rezang_ridge(ctx, tq, night=0.35)
            path = list(reversed(path))
            wave(ctx, tq, path, 14, clamp(u / 2.5), 0.32, 0.14, seed=11, flip=False)
            piece(ctx, lambda: person(ctx, 560, 1980, 0.85, tq, "rz_lmg", pose="guard" if u < 1.0 else "point", mood="fear", flip=True),
                  560, tq, s=0.85, feet=1980, seed=12, enter=0.6, side=-1)
            aw.smoke(ctx, tq, 300, 1100, 80, -300, n=8, r=40, col="#3A3A40", a=0.4, fire=False)
            ctx.restore()
            pc.label(ctx, 540, 300, ["NAALE", "SE", "HAMLA"], t - b["n"], red=("HAMLA",), size=92, seed=10)
            pc.tear_in(ctx, u, col="#1A2440", seed=22)
        pc.bits(ctx, tq, n=18, seed=12, cols=("#8A7A6A", "#3A3430", "#FFD27A"), fall=-90, drift=40, size=(5, 12), y0=900, y1=1700)
        pc.grain(ctx)


class Jawab(Cued):
    """Close: the LMG fires and the havildar drops bombs into the 3-inch mortar; bombs burst in the waves; they fall back."""
    accent = GOLD

    def beats(self, d):
        return {"m": self.cue("MACHINE", d * 0.22), "l": self.cue("LAUT", d * 0.50), "h": self.cue("HAZAAR", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "thud"), (b["m"], "boom")] + [(b["m"] + 0.5 * k, "thud") for k in range(1, 5)] + [(b["h"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        go = tq > b["m"]
        fire = (0.6 + 0.4 * math.sin(tq * 40)) if go else 0.0
        back = clamp((tq - b["l"]) / 1.5)
        sx, sy = pc.shake(tq, b["m"], amp=14, decay=4)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(560, 640, _ease(tq / d)), 1250, lerp(1.3, 1.05, _ease(tq / max(b["h"], 0.1))), k=0.6)
        path = rezang_ridge(ctx, tq, night=0.3)
        near = clamp(tq / max(b["m"], 0.1)) * 0.8
        wave(ctx, tq, path, 12, near - 0.9 * back, 0.16, 0.36, seed=13, flip=True)
        for k in range(4):
            q = (tq - b["m"] - 0.5 * k) / 0.9
            bomb_arc(ctx, 280, 1330, 880 - 40 * k, 1250 - 60 * k, q, apex=420, s=0.7)
            burst(ctx, 880 - 40 * k, 1250 - 60 * k, q - 1.0, s=0.55)
        if go:
            aw.tracers(ctx, tq, 760, 1330, 1000, 1200, n=8, spread=80, w=5)
        drop = (tq * 2) % 1 < 0.5 and go
        piece(ctx, lambda: person(ctx, 190, 1700, 0.58, tq, "rz_mortar", pose="point" if drop else "attention", mood="strain"), 190, tq,
              s=0.58, feet=1700, seed=14)
        pc.cutout(ctx, lambda: mortar(ctx, 270, 1580, 0.75), edge=5)
        if go:
            mortar(ctx, 270, 1580, 0.75, fire=max(0.0, 1 - ((tq - b["m"]) % 0.5) * 4))
        shooter(ctx, "rz_lmg", 560, 1690, 0.6, tq, "lmg", fire, seed=15)
        sangar(ctx, 600, 1700, 520, 180, seed=16, col="#6E747C")
        ctx.restore()
        if tq < b["h"]:
            pc.label(ctx, 540, 300, ["LMG", "+", "MORTAR"], t - b["m"], red=("MORTAR",), size=96, seed=11)
            pc.label(ctx, 540, 440, ["LEHREIN", "LAUTIN"], t - b["l"], red=("LAUTIN",), size=80, bg="#FFF2D0", seed=12)
        else:
            n = int(lerp(1000, 7, _ease((tq - b["h"]) / 1.4)))
            words = [str(n), "BAM"] if n > 7 else ["1000", "MEIN", "SE"]
            pc.label(ctx, 540, 300, words, 1.0 if tq - b["h"] > 0.3 else t - b["h"], red=(words[0],), size=100, seed=13)
            if n <= 7:
                pc.label(ctx, 540, 450, ["SIRF", "7", "BACHE"], t - b["h"] - 1.4, red=("7",), size=84, bg="#FFF2D0", seed=14)
        pc.bits(ctx, tq, n=16, seed=14, cols=("#FFD27A", "#FF8A4A", "#FFFFFF"), fall=-90, size=(4, 9), y0=900, y1=1700, a=0.8)
        pc.grain(ctx)


class Major(Cued):
    """The Major runs crouched along the crest from post to post, waving the men on; MG tracers; then he is hit."""
    accent = RED

    def beats(self, d):
        return {"g": self.cue("GHAAYAL", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["g"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        hit = tq - b["g"]
        run = clamp(tq / max(b["g"], 0.1))
        x = lerp(180, 760, run)
        sx, sy = pc.shake(tq, b["g"], amp=26, decay=4)
        ctx.save()
        ctx.translate(sx, sy)
        z = lerp(1.0, 1.5, _ease(hit / 0.6)) if hit > 0 else 1.0
        pc.cam(ctx, x if hit < 0 else 760, 1300 if hit < 0 else 1150, z, k=0.5 if hit < 0 else 0.9)
        dawn_ridge(ctx, tq)
        aw.tracers(ctx, tq, 1300, 1050, 300, 1500, n=10, spread=160, w=5)
        for i, (px, who, flip) in enumerate(((140, "rz_jawan", False), (460, "rz_lmg", True), (900, "rz_carrier", True))):
            near = abs(x - px) < 160 and hit < 0
            piece(ctx, lambda px=px, who=who, flip=flip, near=near: person(ctx, px, 1640, 0.5, tq, who, pose="cheer" if near else "guard",
                                                                           mood="smile" if near else "firm", flip=flip), px, tq,
                  s=0.5, feet=1640, seed=20 + i)
            sangar(ctx, px, 1660, 260, 120, seed=30 + i, col="#6E747C")
        tilt = 0.12 if hit < 0 else 0.12 + 0.22 * _ease(hit / 0.4)
        piece(ctx, lambda: person(ctx, x, 1660, 0.72, tq, "rz_major", pose="point" if hit < 0 else "behind",
                                  mood="speak" if hit < 0 else "strain", walk=hit < 0, flip=False),
              x, tq, s=0.72, feet=1660, seed=24, lean=tilt)
        if 0 < hit < 0.3:
            glow(ctx, x + 40, 1180, 200, hexc("#FFF0B0"), 0.8 * (1 - hit / 0.3))
        ctx.restore()
        pc.pulse(ctx, hit / 0.8, a=0.6)
        if hit > 0:
            pc.tear_in(ctx, hit, col="#5A1418", dur=0.24, seed=26)
        pc.label(ctx, 540, 300, ["CHAUKI", "SE", "CHAUKI"], t - 0.1, red=("CHAUKI",), size=92, seed=15)
        pc.label(ctx, 540, 440, ["GHAAYAL!"], t - b["g"], red=("GHAAYAL!",), size=96, bg="#FFF2D0", seed=16)
        pc.bits(ctx, tq, n=20, seed=15, cols=("#FFFFFF", "#DCEAF8"), fall=120, drift=60, size=(4, 9), a=0.8)
        pc.grain(ctx)


class Chhodo(Cued):
    """Two jawans carry the Major on a blanket; MG bursts kick snow; he waves them off; he stays against a boulder."""
    accent = SKY

    def beats(self, d):
        return {"h": self.cue("HUKM", d * 0.40), "c": self.cue("CHATTAAN", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "thud"), (0.5, "boom"), (b["h"], "tick"), (b["c"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["c"]:
            mv = clamp(tq / max(b["h"], 0.1))
            stop = tq > b["h"]
            cx = lerp(760, 520, mv)
            ctx.save()
            pc.cam(ctx, cx, 1300, lerp(1.15, 1.35, _ease(tq / max(b["c"], 0.1))), k=0.7)
            dawn_ridge(ctx, tq)
            boulder(ctx, 230, 1600, 1.0, seed=3)
            for k in range(4):
                q = ((tq + 0.37 * k) % 1.1) / 0.6
                if q < 1:
                    soft(ctx, cx - 300 + 190 * k, 1640, 60 + 80 * q, 40 + 60 * q, hexc("#F4F8FC"), 0.8 * (1 - q))
            aw.tracers(ctx, tq, 1300, 1150, cx - 200, 1640, n=8, spread=200, w=4)

            def group():
                ctx.save()
                ctx.translate(cx, 1500)
                ctx.rotate(-math.pi / 2 + 0.05 * math.sin(tq * 6))
                person(ctx, 0, 380, 0.5, tq, "rz_major", pose="point" if stop else "stand", mood="strain")
                ctx.restore()
                ctx.move_to(cx - 330, 1520)
                ctx.curve_to(cx - 100, 1590, cx + 100, 1590, cx + 330, 1520)
                stroke(ctx, hexc("#6A5A3A"), 30)
                person(ctx, cx - 300, 1760, 0.6, tq, "rz_carrier", pose="attention" if not stop else "behind",
                       mood="strain", walk=not stop, flip=True)
                person(ctx, cx + 300, 1760, 0.6, tq, "rz_jawan", pose="attention" if not stop else "salute",
                       mood="strain" if not stop else "sad", walk=not stop, flip=True)
            pc.cutout(ctx, group, edge=6)
            ctx.restore()
            pc.label(ctx, 540, 300, ["MG", "FIRE!"], t - 0.3, red=("FIRE!",), size=96, seed=17)
            pc.label(ctx, 540, 440, ["HUKM:", "JAAN", "BACHAO"], t - b["h"], red=("HUKM:",), size=76, bg="#FFF2D0", seed=18)
        else:
            u = tq - b["c"]
            ctx.save()
            pc.cam(ctx, 330, 1420, lerp(1.6, 1.3, _ease(u / 2)), k=1.0, ay=1100)
            dawn_ridge(ctx, tq)
            piece(ctx, lambda: person(ctx, 300, 1640, 0.62, tq, "rz_major", pose="guard", mood="firm"), 300, tq, s=0.62, feet=1640,
                  seed=25, lean=-0.12)
            boulder(ctx, 160, 1660, 0.9, seed=3)
            for k, who in enumerate(("rz_carrier", "rz_jawan")):
                q = clamp(u / 2.0)
                xx = lerp(470 + 110 * k, 560 + 110 * k, q)
                yy = lerp(1580, 1400, q) - 30 * k
                ss = lerp(0.42, 0.26, q)
                piece(ctx, lambda who=who, xx=xx, yy=yy, ss=ss: person(ctx, xx, yy, ss, tq, who, pose="guard", mood="sad", walk=True,
                                                                       flip=False), xx, tq, s=ss, feet=yy, seed=26 + k)
            ctx.restore()
            pc.label(ctx, 540, 300, ["CHATTAAN", "KE", "PEECHHE"], t - b["c"], red=("CHATTAAN",), size=84, seed=19)
            pc.tear_in(ctx, u, col="#2A3458", seed=23)
        pc.bits(ctx, tq, n=22, seed=16, cols=("#FFFFFF", "#DCEAF8"), fall=150, drift=70, size=(4, 9), a=0.85)
        pc.grain(ctx)


class Twist(Cued):
    """Day, deep snow: the search-party officer walks up; the trench, the jawans frosted, still aiming. Then the PVC."""
    accent = SAFFRON

    def beats(self, d):
        return {"s": self.cue("SHAHEED", d * 0.48), "p": self.cue("PARAMVEER", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (1.0, "ghanti"), (b["s"], "thud"), (b["p"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["p"]:
            u = _ease(tq / max(b["s"], 0.1))
            ctx.save()
            pc.cam(ctx, lerp(700, 440, u), lerp(1300, 1250, u), lerp(1.05, 1.35, u), k=0.7)
            snowfield(ctx, tq)
            shooter(ctx, "rz_lmg", 200, 1560, 0.56, tq, "lmg", 0.0, seed=30, frost=0.5)
            shooter(ctx, "rz_jawan", 440, 1570, 0.52, tq, "rifle", 0.0, seed=31, frost=0.5)
            sangar(ctx, 330, 1580, 640, 150, seed=32, col="#8A909A", snow="#F6FAFE")
            sx = lerp(1100, 700, clamp(tq / 2.0))
            piece(ctx, lambda: person(ctx, sx, 1720, 0.82, tq, "rz_search", pose="stand" if tq < 1.6 else "salute",
                                      mood="calm" if tq < 1.0 else "sad", walk=tq < 2.0, flip=True), sx, tq, s=0.82, feet=1720, seed=33)
            ctx.restore()
            pc.label(ctx, 540, 300, ["HATHIYAAR", "THAAME"], t - 0.2, red=("THAAME",), size=92, seed=20)
            if tq > b["s"]:
                pc.label(ctx, 540, 440, ["114", "SHAHEED"], t - b["s"], red=("114",), size=90, bg="#FFF2D0", seed=21)
        else:
            u = tq - b["p"]
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.25, 1.0, _ease(u / 1.2)), k=1.0)
            pc.paper_sky(ctx, (hexc("#2A1A3A"), hexc("#4A2A5A"), hexc("#7A4A7A"), hexc("#3A2A48")), seed=121, top=120, span=900)
            pc.rays(ctx, 540, 1000, 20, 1400, "#6A3A7A", "#5A2E6A", rot=tq * 0.1, a=0.9)
            pc.cutout(ctx, lambda: pvc_medal(ctx, 540, 1060, 1.5), edge=8)
            pvc_medal(ctx, 540, 1060, 1.5, shine=0.5 + 0.5 * math.sin(tq * 3))
            ctx.restore()
            pc.label(ctx, 540, 300, ["PARAM", "VIR", "CHAKRA"], t - b["p"], red=("CHAKRA",), size=96, seed=22)
            pc.label(ctx, 540, 1560, ["MARANOPARAANT"], t - b["p"] - 0.4, red=(), size=76, bg="#FFF2D0", seed=23)
            pc.tear_in(ctx, u, col="#2A1A3A", seed=24)
        pc.pulse(ctx, (tq - b["s"]) / 0.7, col=(1.0, 0.75, 0.2), a=0.4)
        pc.bits(ctx, tq, n=16, seed=17, cols=("#FFFFFF", "#FFE6A0"), fall=60, drift=40, size=(4, 9), a=0.7)
        pc.grain(ctx)


class End(Cued):
    """Dawn at the Rezang La memorial: the tricolour, two jawans salute; paper question card."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("KAUN", d * 0.40), "c": self.cue("NEECHE", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["q"], "tick"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, lerp(980, 1250, _ease(tq / 2.0)), lerp(1.3, 1.0, _ease(tq / 2.0)), k=0.0)
        memorial_bg(ctx, tq)
        pc.cutout(ctx, lambda: obelisk(ctx, 540, 1480, 0.85), edge=6)
        fg.flag(ctx, 790, 1480, tq, kind="india", s=1.3, h=520)
        pc.cutout(ctx, lambda: [circle(ctx, 540 + dx, 1440, 34, hexc(c)) for dx, c in ((-60, "#FF8F1F"), (0, "#F4F0E0"), (60, "#2E8A4E"))],
                  edge=4)
        piece(ctx, lambda: person(ctx, 190, 1790, 0.8, tq, "rz_mortar", pose="salute" if tq > 0.6 else "attention", mood="firm"), 190,
              tq, s=0.8, feet=1790, seed=27)
        piece(ctx, lambda: person(ctx, 900, 1790, 0.8, tq, "rz_jawan", pose="salute" if tq > 0.9 else "attention", mood="firm",
                                  flip=True), 900, tq, s=0.8, feet=1790, seed=28)
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=18, cols=("#FF9933", "#FFFFFF", "#138808", "#FFD27A"), fall=70, drift=40, size=(6, 12), a=0.85)
        if tq < b["q"]:
            pc.label(ctx, 540, 300, ["HAUSLE", "SE", "MORCHA"], t - 0.15, red=("HAUSLE",), size=90, seed=25)
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("REZANG LA KI", "KAUN SI BAAT?"),
                    suggestions=("MAJOR KA HUKM", "7 BAM", "AAKHRI MORCHA"), y=640)
        pc.tear_in(ctx, tq, col="#22305A", seed=25)
        pc.grain(ctx)


SCENES = [Hook(), Chushul(), Topen(), Hamla(), Jawab(), Major(), Chhodo(), Twist(), End()]
SCENE_CLASSES = {
    "hook": Hook, "chushul": Chushul, "topen": Topen, "hamla": Hamla, "jawab": Jawab,
    "major": Major, "chhodo": Chhodo, "twist": Twist, "end": End,
}

UPLOAD = {
    "titles": [
        "Battle of Rezang La 1962: Major Shaitan Singh PVC #shorts",
        "Rezang La 1962: 120 Jawan Aur Aakhri Morcha #shorts",
        "13 Kumaon Rezang La: Jab Topen Bhi Nahi Pahunchi #shorts",
    ],
    "thumb_text": "AAKHRI GOLI TAK",
    "queries": ["battle of rezang la 1962", "major shaitan singh pvc", "rezang la 1962"],
    "description": (
        "Battle of Rezang La 1962: 18 November 1962 ko Ladakh ke Chushul sector mein 16,000 feet par Major Shaitan Singh "
        "PVC aur 13 Kumaon ki Charlie Company ke kareeb 120 jawan kahin badi Chinese fauj ke saamne date rahe.\n\n"
        "Beech ki pahaadi ki wajah se Indian artillery madad nahi kar saki; jawanon ne LMG aur mortar se lehar par lehar "
        "roki. Ghayal Major ne apne jawanon ko jaan bachaane ka hukm diya. 120 mein se 114 shaheed hue; Major Shaitan "
        "Singh ko maranoparaant Param Vir Chakra mila.\n\n"
        "Sources: Param Vir Chakra citation (Gazette of India); MoD History Division - History of the Conflict with China, "
        "1962; MP-IDSA 'Lest We Forget: The Battle of Rezang La'; PIB, Rezang La War Memorial (2021).\n\n"
        "Rezang La ki kaun si baat aapko chhu gayi? Comment mein likhiye."
    ),
    "tags": ["rezang la 1962", "battle of rezang la", "major shaitan singh", "13 kumaon", "param vir chakra",
             "1962 war", "indian army", "reality shift"],
    "hashtags": ["#Shorts", "#RezangLa", "#IndianArmy"],
    "pinned_comment": "Major Shaitan Singh ne ghayal hokar bhi jawanon ko jaan bachaane ka hukm diya. Rezang La ki kaun si baat aapko chhu gayi?",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 540, 1137, 1.6, k=1.0, ay=880)
    path = rezang_ridge(ctx, tq, night=1.0)
    flare(ctx, 700, 900, tq, seed=1)
    wave(ctx, tq, path, 12, 0.9, 0.14, 0.34, seed=3)
    aw.tracers(ctx, 0.3, 840, 1270, 1000, 1240, n=8, spread=90, w=5)
    person(ctx, 350, 1660, 0.66, tq, "rz_major", pose="point", mood="speak")
    shooter(ctx, "rz_lmg", 640, 1680, 0.56, tq, "lmg", 0.9, seed=1)
    sangar(ctx, 420, 1700, 800, 140, seed=5, col="#4A4E58", snow="#8E9CB4")
    ctx.restore()

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.75)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("AAKHRI GOLI", 215, 150, (1.0, 1.0, 1.0), 16)
    big("TAK!", 385, 170, hexc("#FF5A50"), 20)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.rezang_la_1962")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
