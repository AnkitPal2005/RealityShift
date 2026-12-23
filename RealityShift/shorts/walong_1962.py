"""Reality Shift Short - "Battle of Walong 1962: Jab Indian Army Ne Palatwar Kiya" (~57 s, 8 scenes). PAPER CUT-OUT.

Slot: Fri 25 Dec 2026 (Reality Shift Battles & History). Rebuilt 23 Dec 2026 to the RS paper cut-out standard
(garibpur_1971 pattern): every scene shows its own story beat with drawn set pieces and motion.

  1. hook    - Steep Walong ridge: Kumaon, Sikh, Gorkha jawans charge uphill at an enemy bunker; it bursts: ULTA HAMLA
  2. lohit   - Lohit valley: snow peaks, the river, a rope bridge, the small airstrip; an Otter lands; crates unloaded
  3. kibithu - Paper map: the arrow from Tibet hits KIBITHU; then night: Naik Bahadur Singh fires his LMG at the waves
  4. hold    - Walong defences: four sangars fill with Kumaon, Sikh, Gorkha, Dogra jawans; the calendar runs 21 OCT -> 16 NOV
  5. hamla   - 14 Nov: a 3-inch mortar fires, bombs arc onto the enemy bunker, the Kumaonis charge and take it
  6. ulta    - Enemy columns pour down the far ridge, the ammo box is empty; a Dakota drops supplies by parachute
  7. twist   - West Ridge at night: Lt Bikram Singh on the radio, the enemy closing in; then the withdrawal order
  8. end     - Dawn at the Walong memorial: tricolour, salute; paper question card

Facts (see SOURCES): Chinese attack on Kibithu post 21 Oct 1962 (Lohit valley, NEFA, now Arunachal Pradesh); Naik
Bahadur Singh kept firing his LMG until hit (Vir Chakra). 11 Infantry Brigade (Brig N.C. Rawlley: 6 Kumaon, 4 Sikh,
3/3 Gorkha Rifles, 4 Dogra) held Walong for nearly a month; the small Walong airstrip / Otter aircraft could bring in
only a few men at a time. 14 Nov 1962: 6 Kumaon counter-attacked with almost no artillery support (3-inch mortars),
captured Chinese positions but could not hold them (ammunition, casualties, enemy build-up). 15 Nov: IAF Dakotas
dropped ammunition and supplies. 16 Nov: main Chinese attack; Lt Bikram Singh's company held West Ridge beyond its
time ("he would hold on and not withdraw" - Brig Rawlley); the brigade was ordered to withdraw from Walong.

Shared paper props (mountains, sangars, enemy silhouettes, LMG, mortar, flares, planes...) live in this file and are
imported by rezang_la_1962 (rudra_helicopter imports the walong_jawan role: keep that key).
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

TOPIC = "BATTLE OF WALONG 1962 INDIAN ARMY ARUNACHAL PRADESH"
OUTPUTS = {"edge": "walong_1962_short.mp4", "files": "walong_1962_short.mp4"}
LEGO = {"header": "paper_tag", "caption": "paper_off", "transition": "paper_fold", "palette": "intel", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 108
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
    "Ministry of Defence, History Division - History of the Conflict with China, 1962 (Eastern Sector, Walong / Lohit "
    "valley): Kibithu attacked 21 Oct 1962; 11 Infantry Brigade (Brig N.C. Rawlley) with 6 Kumaon, 4 Sikh, 3/3 GR, "
    "4 Dogra; 6 Kumaon counter-attack 14 Nov; withdrawal ordered 16 Nov 1962.",
    "Gallantry awards (Vir Chakra): Naik Bahadur Singh, 6 Kumaon, Kibithu, 21 Oct 1962 - kept firing his LMG until hit.",
    "ThePrint, 'Battle of Walong: how India fought its only counter-attack in 1962' and Tribune / USI accounts: 14 Nov "
    "attack with almost no artillery support (3-inch mortars), positions not held (ammunition, casualties, enemy "
    "build-up); Otter aircraft on the small Walong airstrip; Dakota supply drop 15 Nov; Lt Bikram Singh on West Ridge.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Kumaon, Sikh and Gorkha jawans charge up the Walong ridge at an enemy bunker; it bursts",
       [("बासठ की जंग में,", "BAASATH KI JANG MEIN,"),
        ("ज़्यादातर मोर्चों पर भारत पीछे हट रहा था...", "ZYAADATAR MORCHON PAR BHARAT PEECHHE HAT RAHA THA..."),
        ("पर अरुणाचल के वालोंग में,", "PAR ARUNACHAL KE WALONG MEIN,"),
        ("जवानों ने उल्टा हमला बोल दिया।", "JAWANON NE ULTA HAMLA BOL DIYA.")], "hook", RED),
    _s("lohit", "Lohit valley: peaks, river, rope bridge, small airstrip; an Otter lands; crates unloaded",
       [("लोहित घाटी, तिब्बत सीमा के पास।", "LOHIT GHAATI, TIBBAT SEEMA KE PAAS."),
        ("रसद का सहारा, एक छोटी हवाई पट्टी,", "RASAD KA SAHAARA, EK CHHOTI HAWAAI PATTI,"),
        ("जहां छोटे ऑटर विमान,", "JAHAN CHHOTE OTTER VIMAAN,"),
        ("थोड़े-थोड़े जवान उतारते थे।", "THODE-THODE JAWAN UTAARTE THE.")], "tell", SKY),
    _s("kibithu", "Map arrow from Tibet to Kibithu; night bunker: Naik Bahadur Singh fires the LMG at the waves",
       [("इक्कीस अक्टूबर, किबिथू चौकी पर चीनी हमला।", "IKKEES OCTOBER, KIBITHU CHAUKI PAR CHEENI HAMLA."),
        ("नायक बहादुर सिंह लाइट मशीनगन से,", "NAYAK BAHADUR SINGH LIGHT MACHINE GUN SE,"),
        ("तब तक फायर करते रहे,", "TAB TAK FIRE KARTE RAHE,"),
        ("जब तक गोली नहीं लगी।", "JAB TAK GOLI NAHI LAGI.")], "build", RED),
    _s("hold", "Four sangars fill with Kumaon, Sikh, Gorkha, Dogra jawans; calendar 21 OCT to 16 NOV",
       [("ग्यारह इन्फैंट्री ब्रिगेड वालोंग पर डट गई।", "GYARAH INFANTRY BRIGADE WALONG PAR DAT GAYI."),
        ("कुमाऊं, सिख, गोरखा और डोगरा जवान,", "KUMAON, SIKH, GORKHA AUR DOGRA JAWAN,"),
        ("करीब चार हफ्ते दुश्मन को रोके रखा।", "KAREEB CHAAR HAFTE DUSHMAN KO ROKE RAKHA.")], "tell", GOLD),
    _s("hamla", "14 Nov: mortar fires, bombs burst on the bunker, Kumaonis charge and take it",
       [("चौदह नवंबर को छह कुमाऊं ने पलटवार किया।", "CHAUDAH NOVEMBER KO CHHAH KUMAON NE PALATWAAR KIYA."),
        ("तोपों की मदद लगभग नहीं, भरोसा मोर्टार पर।", "TOPON KI MADAD LAGBHAG NAHI, BHAROSA MORTAR PAR."),
        ("फिर भी दुश्मन के ठिकाने छीन लिए।", "PHIR BHI DUSHMAN KE THIKAANE CHHEEN LIYE.")], "punch", GOLD),
    _s("ulta", "Enemy columns down the far ridge, empty ammo box; a Dakota drops supplies by parachute",
       [("पर गोला-बारूद कम था, घायल बढ़ रहे थे,", "PAR GOLA-BAAROOD KAM THA, GHAAYAL BADH RAHE THE,"),
        ("और दुश्मन की नई टुकड़ियां उतर रही थीं।", "AUR DUSHMAN KI NAYI TUKDIYAAN UTAR RAHI THEEN."),
        ("डकोटा ने ऊपर से रसद गिराई।", "DAKOTA NE OOPAR SE RASAD GIRAAYI.")], "low", SKY),
    _s("twist", "West Ridge night: Lt Bikram Singh on the radio, enemy closing in; then the withdrawal order",
       [("सोलह नवंबर, सबसे बड़ा हमला।", "SOLAH NOVEMBER, SABSE BADA HAMLA."),
        ("वेस्ट रिज पर लेफ्टिनेंट बिक्रम सिंह ने रेडियो पर कहा,", "WEST RIDGE PAR LIEUTENANT BIKRAM SINGH NE RADIO PAR KAHA,"),
        ("कि वो पीछे नहीं हटेंगे।", "KI WO PEECHHE NAHI HATENGE."),
        ("आखिर वालोंग छोड़ने का आदेश मिला।", "AAKHIR WALONG CHHODNE KA AADESH MILA.")], "punch", SAFFRON),
    _s("end", "Dawn at the Walong memorial: tricolour, salute; paper question card",
       [("जंग हारी गई, पर वालोंग ने दिखाया,", "JANG HAARI GAYI, PAR WALONG NE DIKHAAYA,"),
        ("कि हिम्मत हार नहीं मानती।", "KI HIMMAT HAAR NAHI MAANTI."),
        ("बासठ की सबसे बड़ी सीख क्या है?", "BAASATH KI SABSE BADI SEEKH KYA HAI?"),
        ("नीचे लिखिए।", "NEECHE LIKHIYE.")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "WALONG": GOLD, "BAASATH": GOLD, "KUMAON": SAFFRON, "SIKH": SAFFRON, "GORKHA": GREEN, "DOGRA": GREEN,
    "KIBITHU": RED, "OTTER": SKY, "DAKOTA": SKY, "PALATWAAR": RED, "BIKRAM": GOLD, "HIMMAT": GREEN,
}

# ============================================================ cast (1962 olive, winter kit)
FG = 1660
fg.WHO.setdefault("walong_co", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "peaked", "hatc": fg.OLIVE,
                                "band": "#B3202A", "tache": "#8A8480", "hair": "#6A6460", "age": 0.6, "iris": "#3A2414",
                                "medals": 2, "rank": True})                                  # Brig N.C. Rawlley, 11 Bde
fg.WHO.setdefault("walong_jawan", {"skin": fg.DEEP, "cloth": fg.OLIVE, "hat": "helmet", "hatc": fg.OLIVE,
                                   "hair": "#181414", "tache": "#181414", "age": 0.3, "iris": "#3A2414", "medals": 0})  # 6 Kumaon
fg.WHO.setdefault("walong_sikh", {"skin": fg.FAIR, "cloth": fg.OLIVE, "hat": "turban", "hatc": fg.OLIVE,
                                  "hair": "#181414", "tache": "#181414", "beard": "#1E181C", "age": 0.32, "iris": "#3A2414",
                                  "medals": 0})                                              # 4 Sikh
fg.WHO.setdefault("walong_gorkha", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "hair", "hatc": fg.OLIVE,
                                    "hair": "#181414", "age": 0.2, "iris": "#3A2414", "medals": 0})   # 3/3 GR (slouch hat drawn)
fg.WHO.setdefault("walong_naik", {"skin": fg.DEEP, "cloth": fg.PARKA_K, "hat": "hood", "hatc": fg.PARKA_K,
                                  "hair": "#241E1C", "tache": "#241E1C", "age": 0.35, "iris": "#3A2414", "medals": 0,
                                  "glove": fg.GLOVE})                                        # Naik Bahadur Singh, Kibithu
fg.WHO.setdefault("walong_off", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "beret",
                                 "hatc": (hexc("#5A6A3A"), hexc("#34401E"), hexc("#141A0A")),
                                 "hair": "#2A2420", "tache": "#2A2420", "age": 0.22, "iris": "#3A2414", "medals": 0,
                                 "rank": True})                                              # Lt Bikram Singh
fg.WHO.setdefault("walong_dogra", {"skin": fg.TAN, "cloth": fg.KHAKI, "hat": "helmet", "hatc": fg.KHAKI,
                                   "hair": "#1E1A18", "tache": "#1E1A18", "age": 0.5, "iris": "#3A2414", "medals": 1})  # 4 Dogra
fg.WHO.setdefault("walong_kumaon2", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "helmet",
                                     "hatc": (hexc("#7A845A"), hexc("#4A5430"), hexc("#20260E")),
                                     "hair": "#181414", "tache": "#181414", "age": 0.55, "iris": "#3A2414",
                                     "medals": 1})                                           # 6 Kumaon havildar

ENEMY = hexc("#1E1C1E")
PAPERC = (0.98, 0.96, 0.90)


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG, lean=0.0):
    """A cut-out puppet with feet at (x, feet); lean tilts it forward about the feet (a charge)."""
    if lean:
        inner = fn

        def fn():
            ctx.save()
            ctx.translate(x, feet)
            ctx.rotate(lean)
            ctx.translate(-x, -feet)
            inner()
            ctx.restore()
        w = w + 260
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


def world(x, y, s, flip, rx, ry):
    """A point of a person's rig (rx, ry) in scene coordinates (for muzzle flashes drawn outside the cut-out)."""
    return x + (-rx if flip else rx) * s, y + ry * s


# ============================================================ shared paper props

def paper_poly(ctx, pts, col, shadow=0.3, edge=True, down=True, a=1.0):
    """A torn paper shape: lifted shadow, white fibre edge, flat colour. down=True closes it to the frame bottom."""
    def path(dx, dy):
        if down:
            ctx.move_to(pts[0][0] + dx, H + 1400)
        else:
            ctx.move_to(pts[0][0] + dx, pts[0][1] + dy)
        for x, y in pts:
            ctx.line_to(x + dx, y + dy)
        if down:
            ctx.line_to(pts[-1][0] + dx, H + 1400)
        ctx.close_path()
    if shadow:
        path(6, -10 if down else 10)
        ctx.set_source_rgba(0.06, 0.03, 0.02, shadow * a)
        ctx.fill()
    if edge:
        path(0, -4)
        for dx in (-4, 4):
            path(dx, 0)
        ctx.set_source_rgba(*PAPERC, 0.9 * a)
        ctx.fill()
    path(0, 0)
    ctx.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a)
    ctx.fill()


def peaks(ctx, base, col, seed, n=5, h=(260, 520), snow=0.38, snowcol="#F2F6FA", x0=-420, x1=W + 420, shadow=0.3):
    """A range of jagged paper peaks standing on y=base, each with a torn snow cap."""
    r = random.Random(seed)
    pts = [(x0, base - r.uniform(0.1, 0.3) * h[0])]
    tops = []
    for i in range(n):
        px = x0 + (x1 - x0) * (i + 0.5 + r.uniform(-0.18, 0.18)) / n
        py = base - r.uniform(*h)
        lx, ly = pts[-1]
        pts.append((lerp(lx, px, 0.5) + r.uniform(-20, 20), lerp(ly, py, 0.5) + r.uniform(-25, 25)))
        pts.append((px, py))
        tops.append(len(pts) - 1)
        vx = px + (x1 - x0) / n * r.uniform(0.4, 0.6)
        vy = base - r.uniform(0.08, 0.4) * h[0]
        pts.append((lerp(px, vx, 0.5) + r.uniform(-20, 20), lerp(py, vy, 0.5) + r.uniform(-25, 25)))
        pts.append((vx, vy))
    pts.append((x1 + 200, pts[-1][1]))
    paper_poly(ctx, pts, col, shadow=shadow)
    if snow:
        for j in tops:
            ax, ay = pts[j]
            lx, ly = pts[j - 1]
            rx_, ry_ = pts[j + 1]
            f = snow * 2.0
            a = (lerp(ax, lx, f), lerp(ay, ly, f))
            b = (lerp(ax, rx_, f), lerp(ay, ry_, f))
            cap = [(ax, ay), a]
            for k in range(1, 6):
                u = k / 6
                cap.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u) + (22 if k % 2 else -6)))
            cap.append(b)
            paper_poly(ctx, cap, snowcol, shadow=0.12, edge=False, down=False)
    return [pts[j] for j in tops]


def ground(ctx, pts, col, snow=None, seed=0):
    """Foreground slope from a list of top points, closed to the frame bottom; snow=colour lays a torn snow crust."""
    paper_poly(ctx, pts, col, shadow=0.34)
    if snow:
        r = random.Random(seed)
        crust = [(x, y + r.uniform(-3, 3)) for x, y in pts]
        under = [(x, y + 34 + r.uniform(-10, 14)) for x, y in reversed(pts)]
        paper_poly(ctx, crust + under, snow, shadow=0.0, edge=False, down=False)


def slope_y(pts, x):
    """Height of a ground line at x."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return lerp(y0, y1, (x - x0) / max(1e-6, x1 - x0))
    return pts[-1][1] if x > pts[-1][0] else pts[0][1]


def pine(ctx, x, y, h, col="#24402C", snow=0.0):
    """Three-tier paper pine."""
    line(ctx, [(x, y), (x, y - h * 0.25)], hexc("#3A2A1E"), max(3, h * 0.05))
    for k in range(3):
        w = h * (0.42 - 0.1 * k)
        yb = y - h * (0.18 + 0.24 * k)
        yt = yb - h * 0.42
        tri = [(x - w, yb), (x, yt), (x + w, yb)]
        paper_poly(ctx, tri, col, shadow=0.18, edge=True, down=False)
        if snow:
            paper_poly(ctx, [(x - w * 0.3, yt + h * 0.13), (x, yt), (x + w * 0.3, yt + h * 0.13)], "#F2F6FA",
                       shadow=0, edge=False, down=False, a=snow)


def sangar(ctx, x, y, w, h, seed=0, col="#6E747C", snow="#EEF4FA"):
    """Stone breastwork (bottom centre at x, y): rows of rounded stones with a snow crust."""
    r = random.Random(seed)
    rows = max(2, int(h / 46))
    for j in range(rows):
        yy = y - (j + 0.5) * h / rows
        xx = x - w / 2 + (j % 2) * 30 - 20
        while xx < x + w / 2:
            sw = r.uniform(70, 120)
            sh = h / rows * r.uniform(1.0, 1.25)
            c = mix(hexc(col), (0, 0, 0), r.uniform(0.0, 0.35))
            rrect(ctx, xx + 5, yy - sh / 2 + 7, sw, sh, sh * 0.45)
            rgba(ctx, (0.05, 0.03, 0.02), 0.35)
            ctx.fill()
            rrect(ctx, xx, yy - sh / 2, sw, sh, sh * 0.45)
            rgba(ctx, c)
            ctx.fill_preserve()
            stroke(ctx, PAPERC, 2.4, 0.8)
            xx += sw - 6
    if snow:
        top = [(x - w / 2 - 20, y - h + 6)]
        for k in range(1, 9):
            top.append((x - w / 2 - 20 + (w + 40) * k / 8, y - h - 8 + r.uniform(-8, 6)))
        top += [(x + w / 2 + 20, y - h + 22), (x - w / 2 - 20, y - h + 24)]
        paper_poly(ctx, top, snow, shadow=0.15, edge=False, down=False)


def bunker(ctx, x, y, w, h, tq, fire=0.0, col="#4A4038"):
    """Enemy bunker on a crest: dark log-and-stone mound with a loophole that flashes."""
    pts = [(x - w / 2, y), (x - w * 0.38, y - h * 0.8), (x - w * 0.1, y - h), (x + w * 0.2, y - h * 0.96),
           (x + w * 0.42, y - h * 0.7), (x + w / 2, y)]
    paper_poly(ctx, pts, col, shadow=0.3, down=False)
    for k in range(4):
        line(ctx, [(x - w * 0.36 + k * w * 0.2, y - h * 0.78), (x - w * 0.26 + k * w * 0.2, y - h * 0.62)],
             hexc("#2A221C"), 8)
    rrect(ctx, x - w * 0.22, y - h * 0.5, w * 0.44, h * 0.16, 6)
    rgba(ctx, (0.04, 0.03, 0.03))
    ctx.fill()
    if fire > 0:
        glow(ctx, x - w * 0.24, y - h * 0.42, 80 * fire, hexc("#FFD27A"), 0.9 * fire)


def flare(ctx, x, y, tq, a=1.0, seed=0):
    """Parachute illumination flare drifting down: a white-hot core, a halo and the little chute."""
    yy = y + (tq * 30 + seed * 40) % 220
    xx = x + 20 * math.sin(tq * 0.8 + seed)
    glow(ctx, xx, yy, 420, hexc("#FFF2C0"), 0.22 * a)
    line(ctx, [(xx, yy - 18), (xx, yy - 70)], hexc("#DCDCDC"), 2, 0.8 * a)
    ctx.move_to(xx - 34, yy - 70)
    ctx.curve_to(xx - 30, yy - 110, xx + 30, yy - 110, xx + 34, yy - 70)
    ctx.close_path()
    rgba(ctx, hexc("#E8E8E0"), 0.85 * a)
    ctx.fill()
    pc.disc(ctx, xx, yy, 14, "#FFFDF0", a=a, lift=3)


def raider(ctx, x, y, s, tq, seed=0, col=ENEMY, run=1.0, flip=True, rim="#7A6A5A"):
    """Enemy soldier as a dark paper silhouette (padded winter cap with ear flaps, rifle), running. Feet at (x, y)."""
    ph = tq * 8 + seed * 1.7
    st = math.sin(ph) * run
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    c = hexc(col) if isinstance(col, str) else col
    hip = (0, -200)
    for d in (1, -1):
        a = 0.5 * st * d
        knee = (hip[0] + 100 * math.sin(a + 0.15), hip[1] + 100 * math.cos(a + 0.15))
        foot = (knee[0] + 100 * math.sin(a - 0.35), knee[1] + 100 * math.cos(a - 0.35))
        line(ctx, [hip, knee, foot], c, 38)
    ctx.move_to(-40, -190)
    ctx.line_to(44, -196)
    ctx.line_to(86, -372)
    ctx.line_to(-6, -392)
    ctx.close_path()
    rgba(ctx, c)
    ctx.fill()
    circle(ctx, 56, -428, 40, c)
    ctx.move_to(8, -440)
    ctx.curve_to(14, -500, 104, -500, 106, -436)
    ctx.line_to(110, -392)
    ctx.line_to(92, -400)
    ctx.line_to(90, -440)
    ctx.line_to(22, -440)
    ctx.line_to(18, -392)
    ctx.line_to(4, -398)
    ctx.close_path()
    ctx.fill()
    line(ctx, [(-60, -250), (190, -350)], c, 13)
    line(ctx, [(40, -360), (90, -300), (140, -330)], c, 24)
    line(ctx, [(-6, -380), (-40, -300), (10, -270)], c, 24)
    line(ctx, [(86, -372), (106, -436)], hexc(rim), 3, 0.6)
    ctx.restore()


def wave(ctx, tq, line_pts, n, prog, s0, s1, seed=0, flip=True, a=1.0, spread=60, col=ENEMY):
    """A wave of raiders spread along a slope; prog 0..1 moves them up the line (or back if it decreases)."""
    r = random.Random(seed)
    items = []
    for i in range(n):
        u = clamp((i + r.uniform(-0.3, 0.3)) / max(1, n - 1) * 0.55 + prog * 0.45)
        k = int(u * (len(line_pts) - 1) * 0.999)
        f = u * (len(line_pts) - 1) - k
        x = lerp(line_pts[k][0], line_pts[k + 1][0], f) + r.uniform(-spread, spread)
        y = lerp(line_pts[k][1], line_pts[k + 1][1], f) + r.uniform(-spread * 0.4, spread * 0.4)
        items.append((y, x, lerp(s0, s1, clamp((y - line_pts[-1][1]) / max(1, line_pts[0][1] - line_pts[-1][1]))), i))
    items.sort()

    def draw():
        for y, x, s, i in items:
            raider(ctx, x, y, s, tq, seed=i + seed, flip=flip, col=col)
    if a < 1:
        ctx.push_group()
        pc.cutout(ctx, draw, edge=4, lift=(5, 7))
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
    else:
        pc.cutout(ctx, draw, edge=4, lift=(5, 7))


def lmg(ctx, x, y, ang, s=1.0):
    """1962 light machine gun (Bren): box body, curved top magazine, finned barrel, bipod. Muzzle along +x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-200, -4), (-196, 30), (-120, 16), (-80, 14), (-80, -14), (-130, -16)], hexc("#A86A34"), hexc("#4A2810"),
         (0, -16), (0, 30), k=0.06, w=1.6)
    form(ctx, [(-84, -22), (70, -22), (70, 14), (-84, 14)], hexc("#5A6250"), hexc("#14180E"), (0, -22), (0, 14), k=0.03, w=1.6)
    form(ctx, [(-30, -22), (-22, -96), (26, -104), (24, -22)], hexc("#6A7258"), hexc("#20241A"), (0, -104), (0, -22), k=0.12, w=1.4)
    form(ctx, [(-40, 12), (-14, 12), (-8, 52), (-30, 54)], hexc("#4A5040"), hexc("#101410"), (0, 12), (0, 54), k=0.04, w=1.4)
    line(ctx, [(70, -6), (300, -6)], hexc("#24282E"), 11)
    for k in range(6):
        line(ctx, [(84 + 14 * k, -16), (84 + 14 * k, 4)], hexc("#3A3E44"), 4)
    form(ctx, [(290, -16), (330, -16), (330, 4), (290, 4)], hexc("#3A3E44"), hexc("#101214"), (290, -16), (330, 4), w=1)
    line(ctx, [(240, 0), (210, 90)], hexc("#24282E"), 6)
    line(ctx, [(240, 0), (262, 92)], hexc("#24282E"), 6)
    ctx.restore()


def mortar(ctx, x, y, s=1.0, fire=0.0, flip=False):
    """3-inch mortar: round baseplate, tube up at 60 degrees, bipod with a traverse screw; fire 0..1 = muzzle puff."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.save()
    ctx.scale(1, 0.32)
    ctx.arc(0, 0, 90, 0, math.tau)
    ctx.restore()
    rgba(ctx, hexc("#2E3228"))
    ctx.fill()
    ang = -1.05
    L = 300
    tx, ty = L * math.cos(ang), L * math.sin(ang)
    line(ctx, [(0, -8), (tx, ty)], hexc("#1A1E16"), 34)
    line(ctx, [(0, -8), (tx, ty)], hexc("#5A6448"), 24)
    line(ctx, [(4, -14), (tx + 4, ty - 6)], hexc("#8A9470"), 5, 0.7)
    bx, by = 0.62 * tx, 0.62 * ty
    line(ctx, [(bx, by), (bx + 90, 0)], hexc("#2A2E24"), 9)
    line(ctx, [(bx, by), (bx - 30, 0)], hexc("#2A2E24"), 9)
    line(ctx, [(bx + 20, by + 40), (bx + 60, by + 40)], hexc("#2A2E24"), 7)
    if fire > 0:
        soft(ctx, tx + 20, ty - 40, 90 * fire, 70 * fire, hexc("#FFF0B0"), fire)
        soft(ctx, tx + 40, ty - 90, 160 * fire, 120 * fire, hexc("#B8B0A0"), 0.6 * fire)
    ctx.restore()


def bomb_arc(ctx, x0, y0, x1, y1, u, apex=420, s=1.0):
    """Mortar bomb in flight along a parabola (u 0..1) with a short smoke tail."""
    if u <= 0 or u >= 1:
        return
    for k in range(6):
        q = max(0.0, u - k * 0.025)
        px, py = lerp(x0, x1, q), lerp(y0, y1, q) - apex * 4 * q * (1 - q)
        soft(ctx, px, py, 16 * s * (1 + k * 0.4), 12 * s * (1 + k * 0.4), hexc("#C8C0B0"), 0.5 - 0.07 * k)
    px, py = lerp(x0, x1, u), lerp(y0, y1, u) - apex * 4 * u * (1 - u)
    ctx.save()
    ctx.translate(px, py)
    ctx.rotate(math.atan2((y1 - y0) - apex * 4 * (1 - 2 * u), x1 - x0))
    ctx.scale(s, s)
    form(ctx, [(-30, -9), (14, -12), (30, 0), (14, 12), (-30, 9)], hexc("#7A8060"), hexc("#2A2E1E"), (0, -12), (0, 12), w=1.2)
    line(ctx, [(-30, -12), (-44, -16)], hexc("#2A2E1E"), 4)
    line(ctx, [(-30, 12), (-44, 16)], hexc("#2A2E1E"), 4)
    ctx.restore()


def burst(ctx, x, y, q, s=1.0):
    """Shell/bomb burst: core flash plus the airwar smoke blast."""
    if q <= 0 or q >= 1.6:
        return
    aw.blast(ctx, x, y, clamp(q / 1.4), s=s)
    if q < 0.25:
        glow(ctx, x, y - 40 * s, 360 * s, hexc("#FFF0B0"), 0.9 * (1 - q / 0.25))


def aim_arms(ctx, p, gun="rifle", fire=0.0, recoil=0.0):
    """Arms for pose='none': a rifle or LMG shouldered and pointing along +x (rig units)."""
    kick = -10 * recoil
    if gun == "lmg":
        lmg(ctx, 200 + kick, -688, -0.03, 0.85)
        fg.sleeve(ctx, p, (88, -676), (150, -598), (190 + kick, -668), "fist", 1)
        fg.sleeve(ctx, p, (-88, -676), (70, -590), (250 + kick, -690), "fist", -1)
    elif gun == "radio":
        rrect(ctx, 96, -880, 40, 120, 14)
        rgba(ctx, hexc("#1E221A"))
        ctx.fill()
        line(ctx, [(110, -770), (60, -560), (-40, -520)], hexc("#141414"), 4)
        fg.sleeve(ctx, p, (88, -676), (160, -720), (110, -820), "fist", 1)
        fg.sleeve(ctx, p, (-88, -676), (-118, -560), (-108, -446), "relaxed", 1)
    else:
        fg.rifle(ctx, 236 + kick, -694, -0.04, 0.85)
        fg.sleeve(ctx, p, (88, -676), (150, -598), (196 + kick, -670), "fist", 1)
        fg.sleeve(ctx, p, (-88, -676), (70, -590), (276 + kick, -698), "fist", -1)


def muzzle(ctx, x, y, s, flip, fire, gun="rifle"):
    """Muzzle flash for aim_arms, drawn outside the cut-out (no white edge on light)."""
    if fire <= 0:
        return
    mx = 420 if gun == "rifle" else 500
    wx, wy = world(x, y, s, flip, mx, -704)
    soft(ctx, wx, wy, 120 * s * fire, 60 * s * fire, hexc("#FFF0B0"), fire)
    soft(ctx, wx, wy, 220 * s * fire, 100 * s * fire, hexc("#FF8A2A"), 0.6 * fire)


def slouch_hat(ctx, col=None):
    """Gorkha slouch hat (rig units, over the face at y=-792), left brim pinned up."""
    light, base, dark = col or fg.OLIVE
    form(ctx, [(-108, -836), (-60, -852), (60, -852), (112, -840), (104, -822), (0, -830), (-100, -820)], light, dark,
         (-100, -850), (110, -822), k=0.1, w=1.4)
    form(ctx, [(-60, -846), (-54, -900), (-20, -930), (24, -928), (56, -898), (60, -846)], mix(base, light, 0.3), dark,
         (-56, -926), (60, -846), k=0.15, w=1.4)
    line(ctx, [(-60, -850), (60, -850)], hexc("#2A1C14"), 9)
    line(ctx, [(-2, -928), (-2, -880)], dark, 3, 0.7)
    form(ctx, [(-108, -838), (-118, -900), (-92, -908), (-70, -852)], mix(base, light, 0.5), dark, (-118, -906), (-70, -840),
         k=0.1, w=1.2)


def gorkha(ctx, x, y, s, tq, pose="guard", mood="firm", flip=False, walk=False, arms=None):
    person(ctx, x, y, s, tq, "walong_gorkha", pose=pose, mood=mood, flip=flip, walk=walk, arms=arms,
           front=lambda: slouch_hat(ctx))


def calendar(ctx, x, y, s, day, month, year="1962", red=False, seed=1):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate((seed % 3 - 1) * 0.04)
    for dx, dy, c in ((12, 14, (0.04, 0.02, 0.01, 0.5)), (-6, -6, (0.98, 0.96, 0.9, 1)), (0, 0, None)):
        ctx.rectangle(-150 + dx, -170 + dy, 300, 340)
        if c:
            ctx.set_source_rgba(*c)
        else:
            ctx.set_source_rgb(*hexc("#FFF8EA"))
        ctx.fill()
    ctx.rectangle(-150, -170, 300, 80)
    ctx.set_source_rgb(*(hexc("#D8281E") if red else hexc("#3A4A2A")))
    ctx.fill()
    for k in range(2):
        circle(ctx, -80 + 160 * k, -170, 12, hexc("#2A2A2A"))
    text(ctx, month, 0, -130, 52, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, day, 0, 40, 170, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    text(ctx, year, 0, 140, 40, hexc("#5A4A3A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def otter(ctx, x, y, s, tq, ang=0.0, flip=True):
    """DHC-3 Otter: boxy high-wing single-engine utility plane, fixed gear. Nose along +x (flip: to -x)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(-s if flip else s, s)
    body = (hexc("#C8CCB8"), hexc("#7E8472"), hexc("#2E3228"))
    form(ctx, [(-300, -30), (-120, -60), (150, -66), (210, -40), (214, 10), (150, 30), (-120, 20), (-300, -6)], body[0], body[2],
         (0, -66), (0, 30), k=0.08, w=1.6)
    form(ctx, [(-300, -30), (-330, -110), (-290, -112), (-250, -40)], body[1], body[2], (-320, -110), (-260, -30), w=1.4)
    form(ctx, [(-320, -14), (-240, -20), (-236, -4), (-320, 0)], body[1], body[2], (-320, -20), (-240, 0), w=1.2)
    form(ctx, [(-60, -78), (190, -84), (196, -66), (-60, -62)], hexc("#DCE0CC"), body[2], (0, -84), (0, -62), w=1.4)
    form(ctx, [(90, -60), (150, -60), (160, -30), (96, -30)], hexc("#BFE8FF"), hexc("#3E7EA8"), (90, -60), (160, -30), w=1)
    for k in range(3):
        rrect(ctx, -60 + 60 * k, -46, 36, 26, 5)
        rgba(ctx, hexc("#3E5A6E"))
        ctx.fill()
    line(ctx, [(60, -64), (40, 10)], body[2], 5)
    line(ctx, [(60, 24), (40, 74)], hexc("#2A2A2A"), 6)
    circle(ctx, 40, 80, 18, hexc("#141414"))
    circle(ctx, -270, 4, 8, hexc("#141414"))
    aw.tricolour(ctx, -40, -10, 60, 18)
    blur = 0.5 + 0.5 * math.sin(tq * 40)
    ctx.save()
    ctx.translate(220, -14)
    ctx.scale(0.18, 1)
    ctx.arc(0, 0, 90, 0, math.tau)
    ctx.restore()
    rgba(ctx, hexc("#D0D0C8"), 0.35 + 0.2 * blur)
    ctx.fill()
    ctx.restore()


def dakota(ctx, x, y, s, tq, ang=0.0, flip=True):
    """C-47 Dakota: long rounded fuselage, low wing, two radial engines, big fin. Nose along +x (flip: to -x)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(-s if flip else s, s)
    body = (hexc("#B8B8A8"), hexc("#787868"), hexc("#2A2A22"))
    form(ctx, [(-420, -20), (-200, -70), (260, -74), (360, -40), (370, 0), (300, 30), (-200, 24), (-420, 0)], body[0], body[2],
         (0, -74), (0, 30), k=0.1, w=1.6)
    form(ctx, [(-380, -20), (-420, -170), (-360, -172), (-300, -40)], body[1], body[2], (-410, -170), (-300, -20), w=1.4)
    form(ctx, [(-120, 10), (120, 6), (150, 30), (-110, 34)], body[1], body[2], (0, 6), (0, 34), w=1.4)
    for ex in (40, 150):
        form(ctx, [(ex - 50, -10), (ex + 50, -14), (ex + 60, 20), (ex - 50, 24)], hexc("#5A5A50"), body[2], (ex, -14), (ex, 24), w=1.2)
        ctx.save()
        ctx.translate(ex + 66, 4)
        ctx.scale(0.15, 1)
        ctx.arc(0, 0, 80, 0, math.tau)
        ctx.restore()
        rgba(ctx, hexc("#D0D0C8"), 0.4)
        ctx.fill()
    for k in range(6):
        rrect(ctx, -180 + 60 * k, -50, 30, 22, 6)
        rgba(ctx, hexc("#3E5A6E"))
        ctx.fill()
    form(ctx, [(280, -66), (340, -50), (344, -30), (280, -36)], hexc("#BFE8FF"), hexc("#3E7EA8"), (280, -66), (344, -30), w=1)
    circle(ctx, -200, -20, 26, hexc("#FF8F1F"))
    circle(ctx, -200, -20, 17, hexc("#FFFFFF"))
    circle(ctx, -200, -20, 8, hexc("#128A2E"))
    ctx.restore()


def chute(ctx, x, y, s, tq, seed=0):
    """Supply parachute: striped canopy, shroud lines, a crate."""
    sw = 0.08 * math.sin(tq * 2 + seed)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    ctx.scale(s, s)
    for k in range(6):
        a0 = math.pi + k * math.pi / 6
        ctx.move_to(0, 0)
        ctx.arc(0, 0, 120, a0, a0 + math.pi / 6)
        ctx.close_path()
        rgba(ctx, hexc("#F2EEE0" if k % 2 else "#D8C49A"))
        ctx.fill()
    for k in range(7):
        line(ctx, [(-120 + 40 * k, 0), (0, 190)], hexc("#3A3A3A"), 2, 0.8)
    ctx.restore()
    pc.cutout(ctx, lambda: (rrect(ctx, x - 40 * s, y + 180 * s, 80 * s, 60 * s, 6), rgba(ctx, hexc("#7A5A30")), ctx.fill()),
              edge=4, lift=(4, 5))


def river(ctx, pts, col="#4A86B4", tq=0.0, w0=40, w1=220):
    """A paper river ribbon from far (pts[0], narrow) to near (pts[-1], wide), with drifting ripples."""
    left, right = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        w = lerp(w0, w1, i / max(1, n - 1)) / 2
        left.append((x - w, y))
        right.append((x + w, y))
    paper_poly(ctx, left + list(reversed(right)), col, shadow=0.15, down=False)
    for i in range(1, n - 1):
        x, y = pts[i]
        w = lerp(w0, w1, i / max(1, n - 1)) / 2
        dx = (tq * 40 + i * 37) % (w * 1.2) - w * 0.6
        line(ctx, [(x + dx - w * 0.25, y), (x + dx + w * 0.25, y)], hexc("#DCEEFA"), 4, 0.8)


def rope_bridge(ctx, x0, x1, y, sag=60, tq=0.0):
    for x in (x0, x1):
        line(ctx, [(x, y + 20), (x, y - 120)], hexc("#3A2A1E"), 12)
    for dy in (-110, -60):
        ctx.move_to(x0, y + dy)
        ctx.curve_to(lerp(x0, x1, 0.3), y + dy + sag, lerp(x0, x1, 0.7), y + dy + sag, x1, y + dy)
        stroke(ctx, hexc("#2A1E14"), 4)
    ctx.move_to(x0, y)
    ctx.curve_to(lerp(x0, x1, 0.3), y + sag * 0.8, lerp(x0, x1, 0.7), y + sag * 0.8, x1, y)
    stroke(ctx, hexc("#6A4A2A"), 10)
    for k in range(1, 12):
        u = k / 12
        yy = y + sag * 0.8 * 4 * u * (1 - u) * 0.75
        line(ctx, [(lerp(x0, x1, u), yy), (lerp(x0, x1, u), yy - 60)], hexc("#2A1E14"), 2)


def ammo_box(ctx, x, y, s=1.0, rounds=0, open_=True):
    """Olive ammunition box with the lid up; rounds = brass cartridges still inside."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-120, -110), (120, -110), (120, 0), (-120, 0)], hexc("#6E7A44"), hexc("#2A331A"), (0, -110), (0, 0), k=0.02, w=1.6)
    rrect(ctx, -110, -104, 220, 24, 4)
    rgba(ctx, hexc("#1A1E10"))
    ctx.fill()
    for k in range(rounds):
        line(ctx, [(-90 + 22 * k, -100), (-90 + 22 * k, -140)], hexc("#D4A63A"), 12)
    if open_:
        form(ctx, [(-124, -112), (124, -112), (110, -200), (-110, -200)], hexc("#7E8A54"), hexc("#2A331A"), (0, -200), (0, -112),
             k=0.02, w=1.6)
    text(ctx, "7.62", 0, -50, 38, hexc("#E8E2C8"), font=CAPTION_FONT, bold=False)
    ctx.restore()


# ============================================================ backdrops

def walong_ridge(ctx, tq, night=0.0):
    """Steep Walong mountains: snow peaks behind, pine-dark ridges, a bare slope rising to a crest on the right."""
    day = ("#7FA6C8", "#A8C4DA", "#D2DEE6", "#E8E4D8")
    nite = ("#0E1626", "#1E2C44", "#34445E", "#4A5468")
    cols = tuple(mix(hexc(a), hexc(b), night) for a, b in zip(day, nite))
    pc.paper_sky(ctx, cols, seed=3, top=120, span=900)
    peaks(ctx, 940, mix(hexc("#8A9CB2"), hexc("#2A3448"), night), seed=4, n=4, h=(300, 520))
    peaks(ctx, 1120, mix(hexc("#3E5A44"), hexc("#18241C"), night), seed=5, n=6, h=(140, 320), snow=0.12)
    for k in range(12):
        x = -60 + k * 105
        pine(ctx, x, 1140 + 30 * math.sin(k * 1.3), 120 + 40 * ((k * 7) % 3), mix(hexc("#1E3424"), hexc("#0E1810"), night), 0.5)
    slope = [(-400, 1600), (100, 1520), (420, 1360), (700, 1180), (900, 1050), (1060, 980), (1500, 960)]
    ground(ctx, slope, mix(hexc("#6A6A50"), hexc("#262620"), night), snow=mix(hexc("#E8EEF2"), hexc("#8090A4"), night), seed=6)
    return slope


def lohit_valley(ctx, tq):
    """The Lohit valley from above Walong: snow peaks, steep forested walls, the river, rope bridge and the airstrip."""
    pc.paper_sky(ctx, (hexc("#5E8EC0"), hexc("#86B0D6"), hexc("#B8D4EA"), hexc("#E4EEF4")), seed=13, top=120, span=820)
    peaks(ctx, 860, "#9AAEC4", seed=14, n=5, h=(260, 460), snow=0.45)
    paper_poly(ctx, [(-200, 640), (120, 760), (300, 960), (420, 1240), (300, 1500), (-200, 1560)], "#3A5A3E", shadow=0.3)
    paper_poly(ctx, [(1300, 600), (980, 740), (760, 960), (660, 1240), (760, 1500), (1300, 1560)], "#2E4C34", shadow=0.3)
    for k in range(7):
        pine(ctx, 40 + 50 * k, 900 + 70 * k, 110, "#1E3A26", 0.4)
        pine(ctx, 1040 - 50 * k, 880 + 74 * k, 110, "#183020", 0.4)
    river(ctx, [(560, 880), (520, 1000), (580, 1120), (520, 1250), (600, 1400), (540, 1600), (620, 1900)], tq=tq, w0=30, w1=260)
    rope_bridge(ctx, 420, 690, 1200, sag=50, tq=tq)
    terrace = [(-200, 1380), (80, 1330), (480, 1350), (620, 1420), (1300, 1430)]
    ground(ctx, terrace, "#7A7A56", seed=15)
    ctx.move_to(-60, 1500)
    ctx.line_to(560, 1450)
    ctx.line_to(600, 1520)
    ctx.line_to(-80, 1620)
    ctx.close_path()
    rgba(ctx, hexc("#A89A74"))
    ctx.fill()
    for k in range(7):
        x = lerp(0, 560, k / 7)
        line(ctx, [(x, lerp(1550, 1482, k / 7)), (x + 40, lerp(1546, 1478, k / 7))], hexc("#F4EEDC"), 6)
    return terrace


def nefa_map(ctx, tq, arrow=0.0, walong=0.0):
    """Torn paper map: Tibet to the north, the dashed border, the Lohit river running south past KIBITHU to WALONG."""
    ctx.set_source_rgb(*hexc("#E8D6A8"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(34):
        line(ctx, [(-100 + 60 * k, -200), (-100 + 60 * k, H + 200)], hexc("#C8B482"), 1.2, 0.5)
        line(ctx, [(-200, 60 * k), (W + 200, 60 * k)], hexc("#C8B482"), 1.2, 0.5)
    tib = [(-300, 200), (1400, 200), (1400, 600), (900, 660), (600, 720), (300, 640), (-300, 700)]
    ctx.move_to(*tib[0])
    for p in tib[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    rgba(ctx, hexc("#C89A6A"), 0.55)
    ctx.fill()
    ctx.move_to(*tib[-1])
    for p in reversed(tib[2:-1]):
        ctx.line_to(*p)
    ctx.set_dash([20, 12])
    stroke(ctx, hexc("#8A1A14"), 6)
    ctx.set_dash([])
    r = random.Random(3)
    for k in range(26):                                     # hill hachures
        x, y = r.uniform(-50, 1130), r.uniform(760, 1700)
        for j in range(3):
            line(ctx, [(x + j * 14, y), (x + j * 14 + 20, y - 26), (x + j * 14 + 40, y)], hexc("#A88A5A"), 3, 0.6)
    ctx.move_to(640, 300)
    ctx.curve_to(600, 600, 700, 760, 600, 900)
    ctx.curve_to(520, 1060, 640, 1240, 560, 1460)
    ctx.curve_to(520, 1600, 600, 1700, 560, 1900)
    stroke(ctx, hexc("#4A7AA8"), 11)
    circle(ctx, 620, 860, 16, hexc("#D8281E"))
    pc.paper_label(ctx, 820, 860, ["KIBITHU"], size=46, bg=hexc("#FFF2D0"), seed=4)
    circle(ctx, 578, 1300, 16 + 6 * walong, hexc("#2A6A2A"))
    pc.paper_label(ctx, 790, 1300, ["WALONG"], red=("WALONG",) if walong > 0 else (), size=50, bg=hexc("#FFF2D0"), seed=5)
    pc.paper_label(ctx, 300, 420, ["TIBET"], size=48, bg=hexc("#F2E2BE"), seed=6, rot=0.03)
    pc.paper_label(ctx, 260, 1560, ["NEFA"], size=44, bg=hexc("#F2E2BE"), seed=7)
    if arrow > 0:
        k = _ease(arrow)
        x0, y0, x1, y1 = 700, 420, 640, 820
        xe, ye = lerp(x0, x1, k), lerp(y0, y1, k)
        line(ctx, [(x0, y0), (xe, ye)], hexc("#D8281E"), 22)
        ang = math.atan2(y1 - y0, x1 - x0)
        ctx.move_to(xe + 46 * math.cos(ang), ye + 46 * math.sin(ang))
        for da in (2.4, -2.4):
            ctx.line_to(xe + 46 * math.cos(ang + da), ye + 46 * math.sin(ang + da))
        ctx.close_path()
        rgba(ctx, hexc("#D8281E"))
        ctx.fill()


def night_post(ctx, tq):
    """Kibithu at night: moonlit mountains, the slope down to the right where the enemy climbs."""
    pc.paper_sky(ctx, (hexc("#0A0E1A"), hexc("#141C30"), hexc("#222C44"), hexc("#2E3850")), seed=31, top=120, span=900)
    pc.disc(ctx, 830, 420, 60, "#EDEBD8", a=0.9)
    peaks(ctx, 1000, "#283246", seed=32, n=4, h=(260, 460), snow=0.3, snowcol="#8C9AB0")
    far = [(-300, 1240), (300, 1180), (700, 1080), (1000, 1000), (1400, 960)]
    ground(ctx, far, "#2A2C2A", snow="#56607A", seed=33)
    return [(1200, 1010), (980, 1060), (820, 1120), (660, 1200)]


def walong_defences(ctx, tq):
    """The Walong position from the side: stepped ridge, four sangars, the valley and peaks behind."""
    pc.paper_sky(ctx, (hexc("#5A6E86"), hexc("#7A90A8"), hexc("#A8B8C8"), hexc("#CCD4D8")), seed=41, top=120, span=900)
    peaks(ctx, 980, "#7A8CA0", seed=42, n=5, h=(240, 420), snow=0.4)
    for k in range(14):
        pine(ctx, -40 + 90 * k, 1020 + 20 * math.sin(k), 130, "#2A4430", 0.3)
    steps = [(-300, 1560), (60, 1540), (160, 1440), (420, 1420), (520, 1320), (760, 1300), (840, 1200), (1400, 1180)]
    ground(ctx, steps, "#6E6A4E", snow="#E4EAEE", seed=43)
    return steps


def memorial(ctx, x, y, s, glow_a=0.0):
    """War memorial: stepped plinth, tall stone pillar with a bronze plaque and an urn of flame."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if glow_a > 0:
        glow(ctx, 0, -500, 520, hexc("#FFD27A"), 0.45 * glow_a)
    for k, (w, h) in enumerate(((520, 70), (420, 70), (320, 60))):
        paper_poly(ctx, [(-w / 2, -70 * k), (-w / 2, -70 * k - h), (w / 2, -70 * k - h), (w / 2, -70 * k)],
                   mix(hexc("#B8AC94"), hexc("#7A6E5A"), 0.2 * k), shadow=0.25, down=False)
    paper_poly(ctx, [(-90, -200), (-70, -880), (0, -960), (70, -880), (90, -200)], "#D8CCB4", shadow=0.3, down=False)
    line(ctx, [(0, -950), (0, -220)], hexc("#B8AC94"), 4, 0.8)
    rrect(ctx, -60, -560, 120, 150, 8)
    rgba(ctx, hexc("#8A6A34"))
    ctx.fill()
    for k in range(6):
        line(ctx, [(-40, -535 + 20 * k), (40, -535 + 20 * k)], hexc("#D8B870"), 3, 0.8)
    ctx.restore()


def dawn_sky(ctx, tq):
    pc.paper_sky(ctx, (hexc("#22305A"), hexc("#4A5E92"), hexc("#E8A060"), hexc("#FCE29A")), seed=51, top=120, span=900)
    pc.rays(ctx, 540, 1000, 18, 1400, "#F6C86A", "#FFE0A0", rot=tq * 0.08, a=0.22)
    pc.disc(ctx, 540, 1000, 110, "#FFE6A0", a=0.95)
    peaks(ctx, 1150, "#5A4A6A", seed=52, n=5, h=(240, 440), snow=0.35, snowcol="#F8E0C8")


# ============================================================ scenes

class Hook(Cued):
    """Frame 0: Kumaon jawan charging uphill right in front of camera; pull out to the whole charge; the bunker bursts."""
    accent = RED

    def beats(self, d):
        return {"w": self.cue("WALONG", d * 0.45), "h": self.cue("ULTA", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["w"], "whoosh"), (b["h"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = _ease(tq / max(b["w"], 0.1))
        hit = tq - b["h"]
        sx, sy = pc.shake(tq, 0.0, amp=18, decay=5)
        gx, gy = pc.shake(tq, b["h"], amp=26, decay=4)
        ctx.save()
        ctx.translate(sx + gx, sy + gy)
        pc.cam(ctx, lerp(560, 600, u), lerp(860, 800, u), lerp(1.5, 1.0, u), k=1.0, ay=lerp(1000, 1110, u))
        slope = walong_ridge(ctx, tq, night=0.55)
        flare(ctx, 300, 300, tq, seed=1)
        flare(ctx, 860, 380, tq, a=0.8, seed=2)
        bunker(ctx, 960, 990, 260, 150, tq, fire=0.0 if hit > 0 else 0.6 + 0.4 * math.sin(tq * 30))
        aw.tracers(ctx, tq, 860, 950, 300, 1300, n=6, spread=60, w=4) if hit < 0 else None
        burst(ctx, 960, 960, hit / 1.2, s=0.9)
        run = clamp(tq / max(d, 0.1))
        for i, (who, x0, sc, seed) in enumerate((("walong_gorkha", 120, 0.62, 3), ("walong_sikh", 300, 0.74, 2),
                                                  ("walong_jawan", 380, 0.95, 1))):
            x = x0 + 240 * run + 40 * i
            y = slope_y(slope, x) + 30
            pose = "guard" if hit < 0 else ("cheer" if i == 0 else "point")
            mood = "firm" if hit < 0 else "strain"
            if who == "walong_gorkha":
                piece(ctx, lambda x=x, y=y, sc=sc, pose=pose, mood=mood: gorkha(ctx, x, y, sc, tq, pose=pose, mood=mood, walk=True),
                      x, tq, s=sc, feet=y, seed=seed, lean=0.14, enter=0.5, side=-1)
            else:
                piece(ctx, lambda who=who, x=x, y=y, sc=sc, pose=pose, mood=mood: person(ctx, x, y, sc, tq, who, pose=pose, mood=mood,
                                                                                          walk=True, flip=False),
                      x, tq, s=sc, feet=y, seed=seed, lean=0.14 if hit < 0 else 0.04, enter=None if i == 2 else 0.8, side=-1)
        ctx.restore()
        pc.bits(ctx, tq, n=22, seed=6, cols=("#FFD27A", "#FF8A4A", "#F4F4F4"), fall=-120, drift=40, size=(5, 11), y0=700, y1=1700)
        pc.pulse(ctx, hit / 0.6, a=0.5)
        pc.label(ctx, 540, 300, ["1962", "KI", "JANG"], t - 0.05, red=("1962",), size=96, seed=1)
        pc.label(ctx, 540, 440, ["ULTA", "HAMLA!"], t - b["h"] + 0.1, red=("HAMLA!",), size=92, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Lohit(Cued):
    """Wide Lohit valley; an Otter glides in and lands on the strip; push in: the CO points, a jawan unloads crates."""
    accent = SKY

    def beats(self, d):
        return {"p": self.cue("PATTI", d * 0.35), "o": self.cue("OTTER", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["p"], "thud"), (b["o"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["p"]) / 1.2)
        land = clamp(tq / max(b["o"] + 1.0, 0.1))
        ctx.save()
        pc.cam(ctx, lerp(540, 300, push), lerp(1000, 1420, push), lerp(1.0, 1.55, push), k=push)
        lohit_valley(ctx, tq)
        ox = lerp(1250, 330, land)
        oy = lerp(700, 1455, _ease(land * 1.15))
        ang = lerp(0.18, 0.0, clamp(land * 1.4 - 0.4))
        pc.cutout(ctx, lambda: otter(ctx, ox, oy, 0.75, tq, ang=-ang, flip=True), edge=5)
        if push > 0.05:
            for k in range(3):
                pc.cutout(ctx, lambda k=k: (rrect(ctx, 120 + 46 * k, 1470 - 36 * (k % 2), 44, 34, 4), rgba(ctx, hexc("#7A5A30")),
                                            ctx.fill()), edge=3, lift=(3, 4))
            piece(ctx, lambda: person(ctx, 470, 1560, 0.3, tq, "walong_co", pose="point" if tq < b["o"] + 0.6 else "stand",
                                      mood="speak", flip=True), 470, tq, s=0.3, feet=1560, seed=4)
            piece(ctx, lambda: person(ctx, 230, 1556, 0.28, tq, "walong_dogra", pose="cheer" if (tq * 2) % 2 < 1 else "attention",
                                      mood="strain"), 230, tq, s=0.28, feet=1556, seed=5)
        ctx.restore()
        pc.bits(ctx, tq, n=14, seed=9, cols=("#FFFFFF", "#DCEAF4"), fall=60, drift=50, size=(4, 9), a=0.7)
        pc.label(ctx, 540, 300, ["LOHIT", "GHAATI"], t - 0.1, red=("LOHIT",), size=96, seed=3)
        if tq > b["p"]:
            pc.label(ctx, 540, 440, ["CHHOTI", "HAWAI", "PATTI"], t - b["p"], red=("PATTI",), size=74, bg="#FFF2D0", seed=4)
        pc.tear_in(ctx, tq - b["p"], col="#1E2A3A", seed=12) if tq > b["p"] else None
        pc.grain(ctx)


class Kibithu(Cued):
    """Map: red arrow from Tibet onto KIBITHU. Cut: night post, Naik Bahadur Singh fires the LMG at the climbing wave."""
    accent = RED

    def beats(self, d):
        return {"n": self.cue("NAYAK", d * 0.32), "g": self.cue("GOLI", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "tick"), (0.4, "whoosh"), (b["n"], "boom")] + [(b["n"] + 0.3 * k, "tick") for k in range(1, 6)] + [(b["g"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["n"]:
            k = _ease(tq / max(b["n"], 0.1))
            ctx.save()
            pc.cam(ctx, 640, 860, lerp(1.0, 1.4, k), k=k)
            nefa_map(ctx, tq, arrow=(tq - 0.3) / 0.8)
            ctx.restore()
            pc.label(ctx, 540, 300, ["21", "OCT", "1962"], t - 0.05, red=("21",), size=96, seed=5)
        else:
            u = tq - b["n"]
            hit = tq - b["g"]
            fire = 0.6 + 0.4 * math.sin(tq * 40) if hit < 0.3 else 0.0
            sx, sy = pc.shake(tq, b["g"], amp=22, decay=5)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, lerp(700, 420, _ease(u / 2.5)), lerp(1100, 1180, _ease(u / 2.5)), lerp(1.0, 1.3, _ease(u / 2.5)), k=0.6)
            path = night_post(ctx, tq)
            flare(ctx, 820, 330, tq, seed=3)
            wave(ctx, tq, path, 9, clamp(u / 3.0) * (0.0 if hit < 0 else 1.0) + clamp(u / 3.0), 0.18, 0.34, seed=4)
            if fire:
                aw.tracers(ctx, tq, 620, 1230, 1100, 1080, n=8, spread=70, w=5)
            slump = _ease(hit / 0.5) * 0.12 if hit > 0 else 0.0
            ctx.save()
            ctx.translate(330, 1700)
            ctx.rotate(-slump)
            ctx.translate(-330, -1700)
            piece(ctx, lambda: person(ctx, 330, 1700, 0.72, tq, "walong_naik", pose="none", mood="firm" if hit < 0 else "strain",
                                      arms=lambda: aim_arms(ctx, fg.WHO["walong_naik"], "lmg", recoil=fire), flip=False),
                  330, tq, s=0.72, w=520, feet=1700, seed=6)
            ctx.restore()
            muzzle(ctx, 330, 1700, 0.72, False, fire, gun="lmg")
            sangar(ctx, 360, 1700, 700, 260, seed=7, col="#4A4E54", snow="#9AA6BA")
            ctx.restore()
            pc.pulse(ctx, hit / 0.7, a=0.55)
            pc.label(ctx, 540, 300, ["KIBITHU", "CHAUKI"], t - b["n"], red=("KIBITHU",), size=92, seed=6)
            pc.label(ctx, 540, 440, ["LMG:", "AAKHRI", "DAM", "TAK"], t - b["n"] - 0.5, red=("LMG:",), size=70, bg="#FFF2D0", seed=7)
            pc.tear_in(ctx, u, col="#0A0E1A", seed=13)
        pc.bits(ctx, tq, n=12, seed=11, cols=("#FFD27A", "#FF8A4A"), fall=-80, size=(4, 9), y0=900, y1=1700, a=0.7)
        pc.grain(ctx)


class Hold(Cued):
    """The Walong defences: the four regiments pop into their sangars one by one; then the calendar runs to 16 NOV."""
    accent = GOLD

    def beats(self, d):
        return {"k": self.cue("KUMAON", d * 0.30), "s": self.cue("SIKH", d * 0.40), "g": self.cue("GORKHA", d * 0.50),
                "dg": self.cue("DOGRA", d * 0.58), "h": self.cue("HAFTE", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["k"], "thud"), (b["s"], "thud"), (b["g"], "thud"), (b["dg"], "thud"), (b["h"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        cal = _ease((tq - b["h"]) / 0.5)
        ctx.save()
        pc.cam(ctx, lerp(520, 580, cal), lerp(1380, 1300, cal), lerp(1.3, 1.15, _ease(tq / 3.0)), k=0.5)
        walong_defences(ctx, tq)
        posts = ((180, 1540, "walong_jawan", "k", 0.5), (440, 1420, "walong_sikh", "s", 0.46), (680, 1300, "walong_gorkha", "g", 0.42),
                 (960, 1190, "walong_dogra", "dg", 0.38))
        for i, (x, y, who, key, sc) in enumerate(posts):
            fire = (0.5 + 0.5 * math.sin(tq * 34 + i)) if tq > b["h"] else 0.0
            flip = i % 2 == 1
            if tq > b[key] - 0.3:
                arms = (lambda who=who, fire=fire: aim_arms(ctx, fg.WHO[who], "rifle", recoil=fire)) if tq > b["h"] else None
                pose = "none" if arms else "salute"
                if who == "walong_gorkha":
                    fn = (lambda x=x, y=y, sc=sc, pose=pose, arms=arms, flip=flip:
                          gorkha(ctx, x, y + 60, sc, tq, pose=pose, mood="firm", flip=flip, arms=arms))
                else:
                    fn = (lambda who=who, x=x, y=y, sc=sc, pose=pose, arms=arms, flip=flip:
                          person(ctx, x, y + 60, sc, tq, who, pose=pose, mood="firm", flip=flip, arms=arms))
                piece(ctx, fn, x, tq, s=sc, w=520, feet=y + 60, seed=20 + i, enter=b[key] - 0.3, side=-1 if i % 2 else 1)
                muzzle(ctx, x, y + 60, sc, flip, fire)
            sangar(ctx, x, y + 40, 300, 110, seed=40 + i, col="#7A7466")
        if tq < b["k"]:
            piece(ctx, lambda: person(ctx, 860, 1820, 0.72, tq, "walong_co", pose="point" if tq < b["k"] - 0.6 else "salute",
                                      mood="speak", flip=True), 860, tq, s=0.72, feet=1820, seed=27)
        ctx.restore()
        if cal > 0:
            days = int(lerp(21, 47, clamp((tq - b["h"]) / 1.6)))
            day, mon = (str(days), "OCT") if days <= 31 else (str(days - 31), "NOV")
            pc.cutout(ctx, lambda: calendar(ctx, 200, 640 - (1 - cal) * 600, 0.7, day, mon, red=mon == "NOV", seed=2), edge=6)
        pc.bits(ctx, tq, n=16, seed=12, cols=("#FFFFFF", "#DCEAF4"), fall=110, drift=40, size=(4, 9), a=0.8)
        pc.label(ctx, 540, 300, ["11", "BRIGADE"], t - 0.1, red=("11",), size=96, seed=8)
        pc.label(ctx, 540, 440, ["KAREEB", "4", "HAFTE"], t - b["h"], red=("4",), size=80, bg="#FFF2D0", seed=9)
        pc.grain(ctx)


class Hamla(Cued):
    """14 Nov: the havildar drops a bomb in the 3-inch mortar; bombs arc onto the bunker; the Kumaonis charge and take it."""
    accent = GOLD

    def beats(self, d):
        return {"m": self.cue("MORTAR", d * 0.30), "c": self.cue("CHHEEN", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["m"], "thud"), (b["m"] + 0.9, "boom"), (b["m"] + 1.4, "boom"), (b["c"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        took = tq - b["c"]
        if took < 0:
            fire = max(0.0, 1 - ((tq - b["m"]) % 0.5) * 4) if tq > b["m"] else 0.0
            u = _ease(tq / max(b["c"], 0.1))
            sx, sy = pc.shake(tq, b["m"] + 0.9, amp=14, decay=5)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, lerp(420, 700, u), lerp(1300, 1150, u), lerp(1.3, 1.05, u), k=0.7)
            slope = walong_ridge(ctx, tq, night=0.15)
            bunker(ctx, 960, 990, 260, 150, tq, fire=0.5 + 0.5 * math.sin(tq * 25))
            for k in range(3):
                q = (tq - b["m"] - 0.5 * k) / 0.9
                bomb_arc(ctx, 470, 1350, 950, 960, q, apex=380, s=0.8)
                burst(ctx, 950 + 40 * (k - 1), 970, q - 1.0, s=0.6)
            piece(ctx, lambda: person(ctx, 290, 1640, 0.62, tq, "walong_kumaon2", pose="point" if fire > 0.4 else "attention",
                                      mood="strain" if fire > 0.4 else "firm"), 290, tq, s=0.62, feet=1640, seed=7)
            pc.cutout(ctx, lambda: mortar(ctx, 430, 1560, 0.8), edge=5)
            if fire > 0:
                mortar(ctx, 430, 1560, 0.8, fire=fire)
            run = clamp((tq - b["m"]) / 2.5)
            for i, (who, x0) in enumerate((("walong_jawan", 560), ("walong_sikh", 470))):
                x = lerp(x0, x0 + 260, run)
                piece(ctx, lambda who=who, x=x: person(ctx, x, slope_y(slope, x) + 40, 0.5 - 0.06 * i, tq, who, pose="guard", mood="firm",
                                                       walk=True), x, tq, s=0.5, feet=slope_y(slope, x) + 40, seed=8 + i,
                      enter=b["m"] - 0.2 + 0.3 * i, side=-1, lean=0.14)
            ctx.restore()
            pc.label(ctx, 540, 300, ["14", "NOV", "PALATWAAR"], t - 0.1, red=("14",), size=86, seed=10)
            pc.label(ctx, 540, 440, ["BHAROSA:", "MORTAR"], t - b["m"], red=("MORTAR",), size=80, bg="#FFF2D0", seed=11)
        else:
            sx, sy = pc.shake(tq, b["c"], amp=20, decay=5)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 900, 900, lerp(1.7, 1.4, _ease(took / 1.5)), k=1.0, ay=1000)
            walong_ridge(ctx, tq, night=0.1)
            bunker(ctx, 960, 990, 260, 150, tq)
            aw.smoke(ctx, tq, 1010, 880, 60, -300, n=8, r=30, col="#3A342C", a=0.5, fire=False)
            piece(ctx, lambda: person(ctx, 950, 975, 0.36, tq, "walong_jawan", pose="cheer", mood="smile"), 950, tq, s=0.36, feet=975,
                  seed=9, enter=b["c"], side=1)
            piece(ctx, lambda: person(ctx, 830, 1050, 0.4, tq, "walong_kumaon2", pose="point" if took < 1 else "cheer", mood="smile",
                                      flip=True), 830, tq, s=0.4, feet=1050, seed=10, enter=b["c"] + 0.2, side=-1)
            ctx.restore()
            pc.label(ctx, 540, 300, ["THIKANE", "CHHEENE!"], t - b["c"], red=("CHHEENE!",), size=92, seed=12)
            pc.tear_in(ctx, took, col="#1A2230", seed=14)
        pc.bits(ctx, tq, n=18, seed=13, cols=("#8A7A5A", "#5A4A3A", "#FFD27A"), fall=-70, drift=30, size=(5, 12), y0=800, y1=1600)
        pc.pulse(ctx, took / 0.6, col=(1.0, 0.75, 0.2), a=0.4)
        pc.grain(ctx)


class Ulta(Cued):
    """Enemy columns pour down the far ridge, the ammo box is nearly empty, a wounded Sikh; then a Dakota drops supplies."""
    accent = SKY

    def beats(self, d):
        return {"n": self.cue("NAYI", d * 0.30), "dk": self.cue("DAKOTA", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "thud"), (b["n"], "whoosh"), (b["dk"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["dk"]:
            u = _ease(tq / max(b["dk"], 0.1))
            ctx.save()
            pc.cam(ctx, lerp(460, 700, u), lerp(1280, 1000, u), lerp(1.2, 1.15, u), k=0.7)
            walong_defences(ctx, tq)
            down = [(1300, 940), (1100, 1000), (980, 1080), (900, 1170)]
            wave(ctx, tq, down, 12, clamp((tq - b["n"] + 0.6) / 2.0), 0.14, 0.24, seed=7, flip=True)
            pc.cutout(ctx, lambda: ammo_box(ctx, 470, 1520, 0.8, rounds=2), edge=5)
            piece(ctx, lambda: person(ctx, 290, 1640, 0.62, tq, "walong_sikh", pose="behind" if tq < b["n"] else "guard", mood="strain",
                                      front=lambda: (line(ctx, [(-50, -846), (50, -836)], (0.96, 0.96, 0.94), 18),
                                                     circle(ctx, 28, -840, 8, hexc("#B8282A")))),
                  290, tq, s=0.62, feet=1640, seed=11)
            piece(ctx, lambda: person(ctx, 680, 1620, 0.58, tq, "walong_off", pose="point" if tq > b["n"] else "stand", mood="firm",
                                      flip=True), 680, tq, s=0.58, feet=1620, seed=12)
            sangar(ctx, 400, 1660, 760, 120, seed=44, col="#7A7466")
            ctx.restore()
            pc.label(ctx, 540, 300, ["GOLA", "BAAROOD", "KAM"], t - 0.1, red=("KAM",), size=90, seed=13)
            pc.label(ctx, 540, 440, ["NAYI", "TUKDIYAAN"], t - b["n"], red=("NAYI",), size=78, bg="#FFF2D0", seed=14)
        else:
            u = tq - b["dk"]
            ctx.save()
            pc.cam(ctx, 540, lerp(800, 1100, _ease(u / 2.5)), lerp(1.0, 1.1, _ease(u / 2.5)), k=0.0)
            walong_defences(ctx, tq)
            px = lerp(1400, -500, clamp(u / 2.6))
            pc.cutout(ctx, lambda: dakota(ctx, px, 520, 0.62, tq, ang=0.0, flip=True), edge=5)
            for k in range(4):
                dt = u - 0.35 * k - 0.2
                if dt > 0:
                    cx = lerp(1400, -500, clamp((0.35 * k + 0.2) / 2.6)) + 40
                    chute(ctx, cx + 20 * dt, 600 + 160 * dt, 0.55, tq, seed=k)
            piece(ctx, lambda: person(ctx, 260, 1660, 0.6, tq, "walong_dogra", pose="cheer", mood="smile"), 260, tq, s=0.6, feet=1660,
                  seed=13)
            piece(ctx, lambda: gorkha(ctx, 820, 1660, 0.6, tq, pose="point" if u < 1.2 else "cheer", mood="awe", flip=True), 820, tq,
                  s=0.6, feet=1660, seed=14)
            ctx.restore()
            pc.label(ctx, 540, 300, ["DAKOTA", "SE", "RASAD"], t - b["dk"], red=("DAKOTA",), size=90, seed=15)
            pc.tear_in(ctx, u, col="#2A3448", seed=15)
        pc.bits(ctx, tq, n=18, seed=14, cols=("#FFFFFF", "#DCEAF4"), fall=120, drift=50, size=(4, 9), a=0.8)
        pc.grain(ctx)


class Twist(Cued):
    """West Ridge, night: close on Lt Bikram Singh with the radio as the enemy closes; cut: the Brigadier gives the order."""
    accent = SAFFRON

    def beats(self, d):
        return {"r": self.cue("RADIO", d * 0.30), "a": self.cue("AADESH", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["r"], "tick"), (b["a"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["a"]:
            u = _ease(tq / max(b["a"], 0.1))
            sx, sy = pc.shake(tq, 0.02, amp=16, decay=4)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, lerp(540, 380, u), lerp(1200, 1000, u), lerp(1.0, 1.45, u), k=u)
            path = night_post(ctx, tq)
            flare(ctx, 700, 300, tq, seed=5)
            flare(ctx, 200, 420, tq, a=0.7, seed=6)
            wave(ctx, tq, path, 10, clamp(tq / max(b["a"], 0.1)), 0.16, 0.3, seed=9)
            burst(ctx, 820, 1150, (tq % 1.6) / 1.2, s=0.5)
            aw.tracers(ctx, tq, 1000, 1050, 500, 1400, n=5, spread=90, w=4)
            radio = tq > b["r"]
            piece(ctx, lambda: person(ctx, 380, 1640, 0.82, tq, "walong_off", pose="none" if radio else "guard", mood="speak" if radio else "firm",
                                      arms=(lambda: aim_arms(ctx, fg.WHO["walong_off"], "radio")) if radio else None, flip=False),
                  380, tq, s=0.82, w=420, feet=1640, seed=15)
            sangar(ctx, 380, 1660, 640, 180, seed=8, col="#3E4248", snow="#7A869A")
            ctx.restore()
            pc.label(ctx, 540, 300, ["WEST", "RIDGE"], t - 0.05, red=("WEST",), size=96, seed=16)
            pc.label(ctx, 540, 440, ["PEECHHE", "NAHI", "HATENGE"], t - b["r"] - 0.6, red=("NAHI",), size=72, bg="#FFF2D0", seed=17)
        else:
            u = tq - b["a"]
            ctx.save()
            pc.cam(ctx, 540, 1200, lerp(1.25, 1.05, _ease(u / 1.2)), k=0.3)
            walong_defences(ctx, tq)
            for k, (who, x, y) in enumerate((("walong_jawan", 720, 1560), ("walong_sikh", 880, 1500))):
                q = clamp(u / 2.0)
                xx, yy, ss = lerp(x, x + 90, q), lerp(y, y - 230, q), lerp(0.5, 0.3, q) - 0.05 * k
                piece(ctx, lambda who=who, xx=xx, yy=yy, ss=ss: person(ctx, xx, yy, ss, tq, who, pose="guard", mood="sad", walk=True,
                                                                       flip=True), xx, tq, s=ss, feet=yy, seed=30 + k)
            piece(ctx, lambda: person(ctx, 360, 1700, 0.92, tq, "walong_co", pose="point" if u < 0.8 else "behind", mood="sad", flip=False),
                  360, tq, s=0.92, feet=1700, seed=16)
            ctx.restore()
            pc.label(ctx, 540, 300, ["WAPSI", "KA", "AADESH"], t - b["a"], red=("AADESH",), size=90, seed=18)
            pc.tear_in(ctx, u, col="#101824", seed=16)
        pc.bits(ctx, tq, n=14, seed=15, cols=("#FFD27A", "#FF8A4A", "#FFFFFF"), fall=-60, size=(4, 9), y0=900, y1=1700, a=0.7)
        pc.grain(ctx)


class End(Cued):
    """Dawn at the Walong memorial: the tricolour, a Kumaon and a Gorkha jawan salute; paper question card."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("SEEKH", d * 0.45), "c": self.cue("NEECHE", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["q"], "tick"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, lerp(1000, 1250, _ease(tq / 2.0)), lerp(1.3, 1.0, _ease(tq / 2.0)), k=0.0)
        dawn_sky(ctx, tq)
        ground(ctx, [(-300, 1500), (300, 1470), (800, 1480), (1400, 1460)], "#5A5A40", snow="#F0E4D4", seed=61)
        pc.cutout(ctx, lambda: memorial(ctx, 540, 1480, 0.85), edge=6)
        fg.flag(ctx, 780, 1480, tq, kind="india", s=1.3, h=520)
        pc.cutout(ctx, lambda: [circle(ctx, 540 + dx, 1440, 34, hexc(c)) for dx, c in ((-60, "#FF8F1F"), (0, "#F4F0E0"), (60, "#2E8A4E"))],
                  edge=4)
        piece(ctx, lambda: person(ctx, 190, 1790, 0.8, tq, "walong_jawan", pose="salute" if tq > 0.6 else "attention", mood="firm"), 190,
              tq, s=0.8, feet=1790, seed=17)
        piece(ctx, lambda: gorkha(ctx, 900, 1790, 0.8, tq, pose="salute" if tq > 0.9 else "attention", mood="firm", flip=True), 900, tq,
              s=0.8, feet=1790, seed=18)
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=16, cols=("#FF9933", "#FFFFFF", "#138808", "#FFD27A"), fall=70, drift=40, size=(6, 12), a=0.85)
        if tq < b["q"]:
            pc.label(ctx, 540, 300, ["HIMMAT", "NAHI", "HAARI"], t - 0.15, red=("HIMMAT",), size=90, seed=19)
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("1962 KI", "BADI SEEKH?"),
                    suggestions=("TAIYAARI", "RASAD", "HIMMAT"), y=640)
        pc.tear_in(ctx, tq, col="#22305A", seed=17)
        pc.grain(ctx)


SCENES = [Hook(), Lohit(), Kibithu(), Hold(), Hamla(), Ulta(), Twist(), End()]
SCENE_CLASSES = {"hook": Hook, "lohit": Lohit, "kibithu": Kibithu, "hold": Hold, "hamla": Hamla, "ulta": Ulta, "twist": Twist,
                 "end": End}

UPLOAD = {
    "titles": [
        "Battle of Walong 1962 War: Indian Army Ka Palatwar #shorts",
        "Walong 1962: Jab Kumaon Ne Ulta Hamla Bola #shorts",
        "1962 War Arunachal: Walong Mein 4 Hafte Ki Jang #shorts",
    ],
    "thumb_text": "ULTA HAMLA",
    "queries": ["battle of walong 1962", "walong indian army", "walong war 1962"],
    "description": (
        "Battle of Walong 1962: 1962 war mein Arunachal (NEFA) ki Lohit ghaati mein Indian Army ki 11 Infantry Brigade "
        "kareeb 4 hafte daati rahi, aur 14 November ko 6 Kumaon ne palatwar kiya.\n\n"
        "21 October ko Kibithu par hamla hua, Naik Bahadur Singh LMG se tab tak fire karte rahe jab tak goli nahi lagi. "
        "15 November ko Dakota se rasad giri, 16 November ko West Ridge par Lt Bikram Singh date rahe, phir brigade ko "
        "Walong chhodne ka aadesh mila.\n\n"
        "Sources: MoD History Division - History of the Conflict with China, 1962 (Eastern Sector); Vir Chakra "
        "citation, Naik Bahadur Singh; ThePrint / Tribune / USI accounts of the Battle of Walong.\n\n"
        "Aapke hisaab se 1962 ki sabse badi seekh kya hai? Comment mein likhiye."
    ),
    "tags": ["battle of walong", "walong 1962", "1962 war", "indian army", "arunachal pradesh", "6 kumaon",
             "reality shift", "indian military history"],
    "hashtags": ["#Shorts", "#Walong1962", "#IndianArmy"],
    "pinned_comment": "Haari hui jang mein bhi Walong par palatwar hua. Aapke hisaab se 1962 ki sabse badi seekh kya hai?",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 600, 560, 1.45, k=1.0, ay=880)
    slope = walong_ridge(ctx, tq, night=0.5)
    flare(ctx, 900, 330, tq, seed=1)
    burst(ctx, 860, 760, 0.18, s=0.9)
    aw.tracers(ctx, 0.3, 900, 700, 400, 900, n=6, spread=60, w=5)
    gorkha(ctx, 380, slope_y(slope, 380) + 30, 0.7, tq, pose="guard", mood="firm", walk=True)
    person(ctx, 600, slope_y(slope, 600) + 40, 0.95, tq, "walong_jawan", pose="guard", mood="strain", walk=True)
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
    big("ULTA", 215, 170, (1.0, 1.0, 1.0), 16)
    big("HAMLA!", 385, 170, hexc("#FF5A50"), 20)
    pc.paper_label(ctx, 540, 1700, ["WALONG"], red=("WALONG",), size=80, bg=hexc("#FFD93B"), seed=3)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.walong_1962")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
