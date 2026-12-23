"""Reality Shift Short - "Rudram-2: Jang Ka Pehla Vaar Dushman Ki Aankhon Par" (~48 s, 8 scenes). PAPER CUT-OUT.

Slot: Wed 23 Dec 2026 (Reality Shift Defence Tech). Rebuilt 23 Dec 2026 in the paper cut-out look (user: "paper cut mai
banani hai ye bhi"): core/papercut.py pieces, torn-paper layers and labels, no subtitles (LEGO caption "none"), the
proper Su-30MKI side view (shorts/su30.py flanker_side: twin fins, canards, roundel), an IAF pilot in a flying helmet
(not the old white Navy uniform), DRDO scientists at the range.

  1. hook    - A huge paper radar dish sweeps, its beam like an eye: PEHLA VAAR / AANKHON PAR
  2. khatra  - Enemy air-defence post: radar, missile launcher, an operator at the scope full of blips
  3. launch  - 29 May 2024, Odisha coast at dawn: Su-30MKI releases Rudram-2, the motor lights; pilot close-up
  4. speed   - The missile tears through paper clouds, shock cone, speed lines (range/speed are reported figures)
  5. shikar  - The jet turns away far off; the missile dives on the radar: blast, the dish tears apart
  6. test    - Range control room: two DRDO scientists, a tracking ship on the window, every trace green
  7. twist   - Torn-paper eye closes; then two Su-30s own the sky: PEHLE AANKHEN BAND / PHIR AASMAAN APNA
  8. end     - Tricolour dawn, the pilot salutes; torn-paper poll card

Facts (see SOURCES): PIB / Ministry of Defence, 29 May 2024: DRDO and IAF flight-tested Rudram-II, an indigenous
solid-propelled air-launched missile, from a Su-30MKI off the Odisha coast; it is meant to neutralise many types of enemy
assets; range-tracking instruments (radars, electro-optical, telemetry) and ship-based equipment validated the flight.
The ~300 km range and Mach 5+ speed are media reports, said as "bataayi jaati hai". The Rudram family's job is
suppression of enemy air defences (Rudram-1, the New Generation Anti-Radiation Missile, was tested from a Su-30MKI in 2020).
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
from shorts.su30 import CAMO as FLANKER, flanker_side

TOPIC = "RUDRAM 2 DRDO SUPERSONIC ANTI RADIATION MISSILE SUKHOI 30MKI"
OUTPUTS = {"edge": "rudram_2_missile_short.mp4", "files": "rudram_2_missile_short.mp4"}
LEGO = {"header": "paper", "caption": "none", "transition": "tear", "palette": "amber", "ending": "paperpoll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 124
MUSIC_STYLE = "pulse"
MUSIC_VOLUME = 0.12          # the user adds their own music on the phone: keep the bed modest
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 58.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")
WHITE = (1, 1, 1)

SOURCES = [
    "PIB / Ministry of Defence press release, 29 May 2024: DRDO and the IAF successfully flight-tested the Rudram-II "
    "air-to-surface missile from a Su-30MKI off the coast of Odisha; an indigenously developed solid-propelled "
    "air-launched missile system meant for neutralising many types of enemy assets; the flight was validated by range "
    "tracking instruments (radar, electro-optical tracking, telemetry) at ITR Chandipur and ship-based equipment.",
    "Media reports (e.g. The Hindu, Hindustan Times, May 2024) give Rudram-II a range of about 300 km and a top speed "
    "above Mach 5; these are not in the official release, so the narration says 'bataayi jaati hai'.",
    "Rudram-1 (New Generation Anti-Radiation Missile) was flight-tested from a Su-30MKI on 9 October 2020 (PIB): the "
    "Rudram family is built for suppression of enemy air defences (SEAD).",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "A huge paper radar dish sweeps like an eye",
       [("जंग में पहला वार,", "JANG MEIN PEHLA VAAR,"),
        ("टैंक या सैनिक पर नहीं...", "TANK YA SAINIK PAR NAHI..."),
        ("दुश्मन की आंखों पर होता है।", "DUSHMAN KI AANKHON PAR HOTA HAI."),
        ("उसके रडार पर।", "USKE RADAR PAR.")], "hook", RED),
    _s("khatra", "Enemy air-defence post: radar, missile launcher, operator at a scope full of blips",
       [("रडार चालू हुआ, तो दूर-दूर तक", "RADAR CHAALU HUA, TO DOOR-DOOR TAK"),
        ("हर विमान उसकी नजर में।", "HAR VIMAAN USKI NAZAR MEIN."),
        ("और पीछे मिसाइलें तैयार।", "AUR PEECHHE MISSILEIN TAIYAAR.")], "build", RED),
    _s("launch", "Odisha coast at dawn: Su-30MKI releases Rudram-2; pilot close-up",
       [("उनतीस मई, दो हजार चौबीस।", "UNTEES MAY, DO HAZAAR CHAUBEES."),
        ("ओडिशा के तट पर, सुखोई तीस से", "ODISHA KE TAT PAR, SUKHOI TEES SE"),
        ("डीआरडीओ की रुद्रम दो दागी गई।", "DRDO KI RUDRAM DO DAAGI GAYI.")], "tell", SKY),
    _s("speed", "The missile tears through paper clouds, shock cone, speed lines",
       [("ठोस ईंधन वाली मिसाइल,", "THOS INDHAN WAALI MISSILE,"),
        ("मार लगभग तीन सौ किलोमीटर,", "MAAR LAGBHAG TEEN SAU KILOMETER,"),
        ("और रफ्तार आवाज से पांच गुना से ज्यादा", "AUR RAFTAAR AAWAAZ SE PAANCH GUNA SE ZYADA"),
        ("बताई जाती है।", "BATAAYI JAATI HAI.")], "punch", GOLD),
    _s("shikar", "The jet turns away far off; the missile dives on the radar; blast",
       [("यानी पायलट दूर रहकर वार करता है,", "YAANI PILOT DOOR REHKAR VAAR KARTA HAI,"),
        ("और दुश्मन का ठिकाना,", "AUR DUSHMAN KA THIKAANA,"),
        ("सीधा निशाने पर।", "SEEDHA NISHAANE PAR.")], "punch", RED),
    _s("test", "Range control room: DRDO scientists, tracking ship, every trace green",
       [("परीक्षण में रडार, टेलीमेट्री और जहाजों ने,", "PAREEKSHAN MEIN RADAR, TELEMETRY AUR JAHAAZON NE,"),
        ("पूरी उड़ान पर नजर रखी।", "POORI UDAAN PAR NAZAR RAKHI."),
        ("हर पैमाना सही निकला।", "HAR PAIMAANA SAHI NIKLA.")], "tell", GREEN),
    _s("twist", "Torn-paper eye closes; then two Su-30s own the sky",
       [("रुद्रम परिवार का काम ही यही है—", "RUDRAM PARIVAAR KA KAAM HI YAHI HAI—"),
        ("पहले आंखें बंद करो,", "PEHLE AANKHEN BAND KARO,"),
        ("फिर आसमान अपना।", "PHIR AASMAAN APNA.")], "low", SAFFRON),
    _s("end", "Tricolour dawn, the pilot salutes; torn-paper poll card",
       [("आपके हिसाब से,", "AAPKE HISAAB SE,"),
        ("भारत की अगली बड़ी मिसाइल कौन सी होगी?", "BHARAT KI AGLI BADI MISSILE KAUN SI HOGI?"),
        ("ब्रह्मोस का नया रूप, या रुद्रम तीन?", "BRAHMOS KA NAYA ROOP, YA RUDRAM TEEN?")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "PEHLA": GOLD, "AANKHON": RED, "RADAR": RED, "RUDRAM": GOLD, "SUKHOI": SKY, "MISSILE": SAFFRON,
    "RAFTAAR": GOLD, "THIKAANA": RED, "PAIMAANA": GREEN, "AASMAAN": SKY, "BRAHMOS": SKY,
}

# ============================================================ cast + framing
FG = 1660
fg.WHO.setdefault("pilot", {"skin": fg.TAN, "cloth": (hexc("#8A9888"), hexc("#56645A"), hexc("#222A24")), "hat": "hair",
                            "tache": "#17131C", "hair": "#17131C", "age": 0.3, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("scientist", {"skin": fg.DEEP, "cloth": fg.COAT, "hat": "hair", "hair": "#2A2420", "tache": "#2A2420",
                                "age": 0.55, "iris": "#3A2212", "glasses": True, "medals": 0})
fg.WHO.setdefault("operator", {"skin": fg.FAIR, "cloth": (hexc("#8A8E96"), hexc("#585C66"), hexc("#22252C")), "hat": "hair",
                               "tache": "#2A2020", "hair": "#2A2020", "age": 0.3, "iris": "#3A2414", "medals": 0})


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


def helmet_front(c):
    aw.helmet(c, mask=True)


# ============================================================ hardware (paper)
def rudram(ctx, x, y, s, ang=0.0, burn=0.0, t=0.0):
    """Rudram-2: slim white body, ogive nose, mid wings and tail fins, nose to +x; burn lights the motor."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burn > 0:
        for k, (c, a) in enumerate(((hexc("#FF6A2B"), 0.7), (hexc("#FFD27A"), 0.9), ((1, 1, 0.95), 1.0))):
            f = burn * (1 + 0.2 * math.sin(t * 40 + k)) * (1 - 0.28 * k)
            ctx.move_to(-200, -18)
            ctx.line_to(-200 - 260 * f, 0)
            ctx.line_to(-200, 18)
            ctx.close_path()
            rgba(ctx, c, a)
            ctx.fill()
    form(ctx, [(-200, -20), (150, -20), (220, -8), (240, 0), (220, 8), (150, 20), (-200, 20)], hexc("#F6F6F2"), hexc("#9AA0A8"),
         (0, -20), (0, 20), k=0.06, w=1.4, blobs=[(0, -12, 160, 4, (1, 1, 1), 0.8)])
    form(ctx, [(150, -20), (220, -8), (240, 0), (220, 8), (150, 20)], hexc("#C8B89A"), hexc("#6A5A40"), (150, -20), (240, 20), w=1.0)
    for d in (-1, 1):
        form(ctx, [(10, d * 20), (60, d * 20), (40, d * 62), (20, d * 62)], hexc("#D8DCE0"), hexc("#7A808A"), (10, 0), (60, 0), w=1.0)
        form(ctx, [(-200, d * 20), (-150, d * 20), (-176, d * 66), (-200, d * 66)], hexc("#D8DCE0"), hexc("#7A808A"), (-200, 0), (-150, 0), w=1.0)
    ctx.rectangle(-60, -20, 10, 40)
    rgba(ctx, hexc("#D8281E"))
    ctx.fill()
    text(ctx, "RUDRAM-II", -100, 2, 18, hexc("#3A3A44"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def radar(ctx, x, y, s, t, spin=1.0, broken=0.0):
    """Air-defence radar on a truck: a big dish on a mast that turns (drawn as a foreshortened ellipse)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-260, 0), (260, 0), (260, -120), (-200, -120), (-260, -60)], hexc("#7A7E70"), hexc("#2E3028"), (0, -120), (0, 0), w=1.4)
    for wx in (-180, -60, 120, 200):
        circle(ctx, wx, 0, 42, hexc("#1A1C18"))
        circle(ctx, wx, 0, 18, hexc("#5A5E52"))
    form(ctx, [(-160, -120), (-150, -220), (60, -220), (80, -120)], hexc("#8A8E80"), hexc("#3A3C34"), (0, -220), (0, -120), w=1.2)
    line(ctx, [(0, -220), (0, -380)], hexc("#3A3C34"), 18)
    ctx.save()
    ctx.translate(0, -470 + 60 * broken)
    ctx.rotate(0.6 * broken)
    sq = abs(math.cos(t * 1.6 * spin))
    ctx.scale(0.25 + 0.75 * sq, 1)
    form(ctx, [(-200, -120), (0, -150), (200, -120), (230, 0), (200, 120), (0, 150), (-200, 120), (-230, 0)],
         hexc("#D8D4C4"), hexc("#6A6658"), (-200, -150), (200, 150), k=0.15, w=1.6)
    for k in range(5):
        line(ctx, [(-200 + 100 * k, -130), (-200 + 100 * k, 130)], hexc("#8A8678"), 2.5, 0.7)
    ctx.restore()
    ctx.restore()


def launcher(ctx, x, y, s):
    """Surface-to-air launcher: four tubes raised on a trailer (generic, no nation)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-220, 0), (220, 0), (220, -90), (-220, -90)], hexc("#6E725E"), hexc("#2A2C22"), (0, -90), (0, 0), w=1.4)
    for wx in (-140, 140):
        circle(ctx, wx, 0, 40, hexc("#1A1C18"))
    ctx.save()
    ctx.translate(-120, -90)
    ctx.rotate(-0.6)
    for k in range(4):
        rrect(ctx, 0, -40 * k - 36, 380, 34, 8)
        rgba(ctx, mix(hexc("#8A8E78"), hexc("#5A5E4A"), k / 4))
        ctx.fill()
    ctx.restore()
    ctx.restore()


def scope(ctx, x, y, r, t, blips=6):
    """Round radar scope with a sweep and blips."""
    for dx, dy, c in ((10, 12, (0.02, 0.02, 0.02)), (0, 0, None)):
        ctx.arc(x + dx, y + dy, r + 18, 0, math.tau)
        rgba(ctx, c if c else hexc("#2A2C28"), 0.5 if c else 1)
        ctx.fill()
    ctx.arc(x, y, r, 0, math.tau)
    rgba(ctx, hexc("#0A2214"))
    ctx.fill()
    for k in (0.33, 0.66, 1.0):
        ctx.new_sub_path()
        ctx.arc(x, y, r * k, 0, math.tau)
        stroke(ctx, hexc("#3AE07A"), 2, 0.5)
    an = t * 2.4
    ctx.move_to(x, y)
    ctx.arc(x, y, r, an - 0.5, an)
    ctx.close_path()
    rgba(ctx, hexc("#3AE07A"), 0.35)
    ctx.fill()
    r_ = random.Random(3)
    for i in range(blips):
        a, d = r_.uniform(0, math.tau), r_.uniform(0.25, 0.9)
        glowa = 0.4 + 0.6 * (((an - a) % math.tau) < 1.4)
        circle(ctx, x + r * d * math.cos(a), y + r * d * math.sin(a), 8, hexc("#B8FFD0"), glowa)


def ship(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-220, 0), (240, 0), (200, 50), (-190, 50)], hexc("#5A6A7A"), hexc("#1E2834"), (0, 0), (0, 50), w=1.2)
    form(ctx, [(-80, 0), (-60, -70), (60, -70), (80, 0)], hexc("#7A8A9A"), hexc("#2E3A48"), (0, -70), (0, 0), w=1.0)
    line(ctx, [(0, -70), (0, -150)], hexc("#2E3A48"), 6)
    ctx.save()
    ctx.translate(0, -160)
    ctx.scale(1, 0.4)
    ctx.arc(0, 0, 40, math.pi, 0)
    ctx.restore()
    stroke(ctx, hexc("#2E3A48"), 5)
    ctx.restore()


def eye(ctx, x, y, r, close=0.0, t=0.0):
    """A torn-paper eye (the radar as the enemy's eye); close 0..1 shuts it with a torn lid."""
    ctx.save()
    ctx.translate(x, y)
    h = r * 0.55 * (1 - close)
    ctx.move_to(-r, 0)
    ctx.curve_to(-r * 0.5, -h * 1.6, r * 0.5, -h * 1.6, r, 0)
    ctx.curve_to(r * 0.5, h * 1.6, -r * 0.5, h * 1.6, -r, 0)
    ctx.close_path()
    rgba(ctx, hexc("#F6F0E0"))
    ctx.fill_preserve()
    ctx.save()
    ctx.clip()
    circle(ctx, 20 * math.sin(t), 0, r * 0.42, hexc("#B8281E"))
    circle(ctx, 20 * math.sin(t), 0, r * 0.2, hexc("#1A0A08"))
    circle(ctx, 20 * math.sin(t) - r * 0.1, -r * 0.1, r * 0.07, (1, 1, 1))
    ctx.restore()
    ctx.move_to(-r, 0)
    ctx.curve_to(-r * 0.5, -h * 1.6, r * 0.5, -h * 1.6, r, 0)
    stroke(ctx, hexc("#1A1410"), 10)
    ctx.move_to(-r, 0)
    ctx.curve_to(-r * 0.5, h * 1.6, r * 0.5, h * 1.6, r, 0)
    stroke(ctx, hexc("#1A1410"), 10)
    ctx.restore()


# ============================================================ paper worlds
def paper_sky(ctx, cols, seed=1):
    pc.paper_sky(ctx, tuple(hexc(c) for c in cols), seed=seed, top=120, span=1000)


def coast(ctx, tq, dawn=1.0):
    paper_sky(ctx, ("#F6C886", "#F0A062", "#C8644E", "#5A3A5A") if dawn else ("#9AB8D8", "#7A98C0", "#5A78A0", "#2A3A5A"), seed=11)
    glow(ctx, 260, 980, 320, hexc("#FFD27A"), 0.5)
    pc.disc(ctx, 260, 980, 90, "#FFE08A")
    for k, (y, c) in enumerate(((1060, "#3A5A8A"), (1140, "#2E4E7E"), (1260, "#24406A"))):
        pc.torn_layer(ctx, y + 6 * math.sin(tq * 2 + k), hexc(c), seed=12 + k + int(tq * 4) % 3, amp=8, wave=0.02, jag=3, shadow=0.2)
    pc.torn_layer(ctx, 1560, hexc("#C8A86A"), seed=16, amp=10, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1720, hexc("#8A6A3A"), seed=17, amp=10, jag=5, shadow=0.4)


def hills(ctx, tq, red=0.0, night=0.6):
    cols = tuple(mix(mix(hexc(a), hexc(b), night), hexc(c), red) for a, b, c in
                 zip(("#C8C0A8", "#A8A088", "#888068", "#585040"), ("#2A3050", "#1E2440", "#161A30", "#0C0E1C"),
                     ("#B8443A", "#7A2424", "#4A1414", "#2A0A0A")))
    pc.paper_sky(ctx, cols, seed=21, top=120, span=1000)
    for k, (y, c) in enumerate(((1060, "#3A3A34"), (1240, "#4A4A3A"), (1500, "#5A5440"), (1720, "#3A3426"))):
        pc.torn_layer(ctx, y, mix(hexc(c), cols[3], 0.4 * night), seed=22 + k, amp=30 - 5 * k, wave=0.006, jag=5, shadow=0.35)


def clouds(ctx, tq, speed=0.0, y0=600, y1=1500, n=7, seed=31, a=0.9):
    r = random.Random(seed)
    for k in range(n):
        y = lerp(y0, y1, k / max(1, n - 1)) + r.uniform(-60, 60)
        x = ((r.uniform(0, 1600) - tq * speed * (0.6 + 0.8 * r.random())) % 2000) - 400
        rad = r.uniform(70, 140)
        for j in range(4):
            pc.disc(ctx, x + j * rad * 0.8, y - (j % 2) * rad * 0.4, rad, "#F6F6F2", a=a, lift=6)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: a huge paper radar dish sweeping against a red sky; on AANKHON it becomes a torn-paper eye."""
    accent = RED

    def beats(self, d):
        return {"a": self.cue("AANKHON", d * 0.55), "r": self.cue("RADAR", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["a"], "whoosh"), (b["r"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        e = _ease((tq - b["a"]) / 0.4) * (1 - _ease((tq - b["r"]) / 0.4))
        sx, sy = pc.shake(tq, b["r"], amp=18)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 540, 1180, lerp(1.35, 1.1, _ease(tq / 1.5)), k=1.0)
        hills(ctx, tq, red=0.7, night=0.5)
        for k in range(3):                                        # radar waves
            q = (tq * 0.8 + k / 3) % 1
            ctx.new_sub_path()
            ctx.arc(540, 1050, 200 + 700 * q, math.pi * 1.1, math.pi * 1.9)
            stroke(ctx, hexc("#FFD27A"), 10 * (1 - q), 0.8 * (1 - q))
        piece(ctx, lambda: radar(ctx, 540, 1600, 1.25, tq), 540, tq, s=1.25, w=360, h=760, feet=1600, seed=1)
        ctx.restore()
        if e > 0:
            pc.cutout(ctx, lambda: eye(ctx, 540, 1080, 300 * e, t=tq), edge=8)
        pc.pulse(ctx, (tq - b["r"]) / 0.6, a=0.45)
        pc.label(ctx, 540, 330, ["PEHLA", "VAAR"], t - 0.1, red=("VAAR",), size=110, seed=1)
        pc.label(ctx, 540, 470, ["AANKHON", "PAR"], t - b["a"], red=("AANKHON",), size=80, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Khatra(Cued):
    """Night air-defence post: radar + launcher on the hill; cut to the operator at a scope full of blips."""
    accent = RED

    def beats(self, d):
        return {"v": self.cue("VIMAAN", d * 0.35), "m": self.cue("MISSILEIN", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["v"], "beep"), (b["m"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["v"]:
            ctx.save()
            pc.cam(ctx, 560, 1300, lerp(1.0, 1.15, clamp(tq / max(b["v"], 0.1))), k=0.2)
            hills(ctx, tq, night=0.9)
            piece(ctx, lambda: radar(ctx, 330, 1520, 0.75, tq), 330, tq, s=0.75, w=360, h=760, feet=1520, seed=2)
            piece(ctx, lambda: launcher(ctx, 800, 1600, 0.8), 800, tq, s=0.8, w=360, h=560, feet=1600, seed=3)
            ctx.restore()
            pc.label(ctx, 540, 330, ["AIR", "DEFENCE"], t - 0.1, red=("DEFENCE",), size=96, seed=3)
        else:
            u = tq - b["v"]
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.08, clamp(u / 2)), k=0.0)
            ctx.set_source_rgb(*hexc("#1A1E22"))
            ctx.rectangle(-900, -900, W + 1800, H + 1800)
            ctx.fill()
            pc.torn_layer(ctx, 1500, hexc("#2A2E30"), seed=41, amp=8, jag=4, shadow=0.4)
            pc.cutout(ctx, lambda: scope(ctx, 540, 860, 300, tq, blips=9), edge=8)
            piece(ctx, lambda: person(ctx, 540, 2020, 1.1, tq, "operator", pose="stand", mood="firm", flip=False), 540, tq, s=1.1,
                  feet=2020, seed=4)
            if tq > b["m"]:
                piece(ctx, lambda: launcher(ctx, 900, 1600, 0.5), 900, tq, s=0.5, w=360, h=560, feet=1600, seed=5, enter=b["m"],
                      side=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["HAR", "VIMAAN", "NAZAR", "MEIN"], t - b["v"], red=("NAZAR",), size=76, seed=4)
            pc.label(ctx, 540, 470, ["MISSILE", "TAIYAAR"], t - b["m"], red=("TAIYAAR",), size=70, bg="#FFF2D0", seed=5)
            pc.tear_in(ctx, u)
        pc.grain(ctx)


class Launch(Cued):
    """Odisha coast at dawn: the Su-30MKI glides in, Rudram-2 drops off and lights; then the pilot in his helmet."""
    accent = SKY

    def beats(self, d):
        return {"s": self.cue("SUKHOI", d * 0.40), "r": self.cue("RUDRAM", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"], "whoosh"), (b["r"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        rel = tq - b["r"]
        if tq < b["s"]:
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.1, clamp(tq / max(b["s"], 0.1))), k=0.0)
            coast(ctx, tq)
            pc.cutout(ctx, lambda: calendar_slip(ctx, 540, 820, tq), edge=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["ODISHA", "TAT"], t - 0.1, red=("ODISHA",), size=96, seed=6)
        elif tq < min(b["s"] + 1.3, b["r"] - 0.7):
            ctx.save()                                              # pilot close-up in the cockpit
            pc.cam(ctx, 540, 900, 1.0, k=0.0)
            paper_sky(ctx, ("#F6D8A8", "#E8B080", "#B8806A", "#5A4A5A"), seed=12)
            clouds(ctx, tq, speed=500, y0=800, y1=1500, n=5, a=0.8)
            piece(ctx, lambda: person(ctx, 540, 2500, 1.7, tq, "pilot", pose="stand", mood="firm", front=lambda: aw.helmet(ctx, mask=True)), 540, tq,
                  s=1.7, feet=2500, seed=7)
            aw.canopy(ctx, tq, 540, 1500, 1.1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["SU-30MKI"], t - b["s"], red=("SU-30MKI",), size=100, seed=7)
        else:
            ctx.save()
            pc.cam(ctx, 540, 900, lerp(1.0, 1.15, clamp((tq - b["s"]) / max(d - b["s"], 0.5))), k=0.0)
            coast(ctx, tq)
            p0 = min(b["s"] + 1.3, b["r"] - 0.7)
            jx = lerp(-200, 620, _ease((tq - p0) / 0.6))
            jy = 640 + 20 * math.sin(tq * 2)
            pc.cutout(ctx, lambda: flanker_side(ctx, jx, jy, 820, -0.04, tq, burner=0.6, c=FLANKER), edge=6)
            if rel > -0.1:
                mx = jx + 60 + 900 * max(0.0, rel - 0.25) ** 1.6
                my = jy + 90 + 40 * min(rel, 0.25) / 0.25
                pc.cutout(ctx, lambda: rudram(ctx, mx, my, 0.85, ang=0.02, burn=_ease((rel - 0.2) / 0.2), t=tq), edge=5)
                if rel > 0.25:
                    aw.smoke(ctx, tq, mx - 170, my, -900, 0, n=12, r=30, col="#E8E4DC", a=0.7, fire=False)
            ctx.restore()
            pc.label(ctx, 540, 330, ["SU-30MKI"], t - b["s"], red=("SU-30MKI",), size=100, seed=7)
            pc.label(ctx, 540, 470, ["RUDRAM-II", "LAUNCH"], t - b["r"], red=("RUDRAM-II",), size=70, bg="#FFF2D0", seed=8)
        pc.grain(ctx)


def calendar_slip(ctx, x, y, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.04)
    ctx.rectangle(-260, -150, 520, 300)
    ctx.set_source_rgb(*hexc("#FFF8EA"))
    ctx.fill()
    ctx.rectangle(-260, -150, 520, 80)
    ctx.set_source_rgb(*hexc("#D8281E"))
    ctx.fill()
    text(ctx, "29 MAY 2024", 0, -110, 52, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, "DRDO + IAF", 0, 0, 72, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    text(ctx, "FLIGHT TEST", 0, 80, 48, hexc("#5A4A3A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


class Speed(Cued):
    """Close on the missile tearing through paper clouds: shock cone, speed lines, clouds whipping past."""
    accent = GOLD

    def beats(self, d):
        return {"m": self.cue("MAAR", d * 0.30), "r": self.cue("RAFTAAR", d * 0.60), "b": self.cue("BATAAYI", d * 0.88)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["m"], "tick"), (b["r"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        boost = _ease((tq - b["r"]) / 0.4)
        sx, sy = pc.shake(tq, b["r"], amp=12, decay=3)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 560, 960, 1.0 + 0.1 * boost, k=0.0)
        paper_sky(ctx, ("#8AB8E8", "#6A98D0", "#4A78B0", "#2A4A80"), seed=51)
        clouds(ctx, tq, speed=900 + 2200 * boost, y0=500, y1=1650, n=9, a=0.85)
        for k in range(14):                                        # speed lines
            y = 700 + 40 * k + 10 * math.sin(k * 3)
            x0 = ((k * 173 - tq * (1800 + 2000 * boost)) % 1600) - 300
            line(ctx, [(x0, y), (x0 + 260, y)], (1, 1, 1), 4, 0.6)
        if boost > 0:                                              # shock cone
            ctx.move_to(800, 960)
            ctx.line_to(520, 760)
            ctx.line_to(520, 1160)
            ctx.close_path()
            rgba(ctx, (1, 1, 1), 0.18 * boost)
            ctx.fill()
            for dy in (-200, 200):
                line(ctx, [(800, 960), (480, 960 + dy * 1.1)], (1, 1, 1), 5, 0.7 * boost)
        pc.cutout(ctx, lambda: rudram(ctx, 560 + 8 * math.sin(tq * 20), 960, 1.6, burn=1.0, t=tq), edge=7)
        ctx.restore()
        pc.label(ctx, 540, 330, ["~300", "KM"], t - b["m"], red=("~300",), size=110, seed=9)
        pc.label(ctx, 540, 470, ["MACH", "5+"], t - b["r"], red=("5+",), size=84, bg="#FFF2D0", seed=10)
        pc.label(ctx, 540, 1720, ["MEDIA", "REPORTS"], t - b["b"], size=44, bg="#F2E2BE", seed=11, rot=0.02)
        pc.grain(ctx)


class Shikar(Cued):
    """Wide: the jet far left turns away; the missile arcs across and dives on the radar; blast; the dish tears."""
    accent = RED

    def beats(self, d):
        return {"p": self.cue("PILOT", d * 0.15), "t": self.cue("THIKAANA", d * 0.55), "n": self.cue("NISHAANE", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["t"], "whoosh"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        fly = clamp(tq / max(b["n"], 0.1))
        hit = tq - b["n"]
        sx, sy = pc.shake(tq, b["n"], amp=30, decay=4)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(500, 760, fly), lerp(1000, 1250, fly), lerp(1.0, 1.25, fly), k=fly * 0.6)
        hills(ctx, tq, night=0.4, red=0.3 * _ease(hit / 0.3))
        pc.cutout(ctx, lambda: flanker_side(ctx, 200 - 80 * fly, 520 - 60 * fly, 360, -0.25 * fly, tq, burner=0.5, c=FLANKER), edge=5)
        piece(ctx, lambda: radar(ctx, 820, 1560, 0.8, tq, broken=_ease(hit / 0.5)), 820, tq, s=0.8, w=360, h=760, feet=1560, seed=6)
        piece(ctx, lambda: launcher(ctx, 420, 1640, 0.6), 420, tq, s=0.6, w=360, h=560, feet=1640, seed=7)
        if hit < 0:
            u = fly
            mx = lerp(260, 820, u)
            my = lerp(600, 1120, u) - 360 * math.sin(u * math.pi) * (1 - u)
            ang = math.atan2(lerp(600, 1120, min(u + 0.02, 1)) - my + 0.1, 12)
            aw.smoke(ctx, tq, mx - 60, my - 10, -300, -120, n=10, r=26, col="#EDE8DC", a=0.6, fire=False)
            pc.cutout(ctx, lambda: rudram(ctx, mx, my, 0.55, ang=0.6 + 0.6 * u, burn=1.0, t=tq), edge=5)
        aw.blast(ctx, 820, 1200, clamp(hit / 1.3), s=1.2)
        if hit > 0:
            pc.bits(ctx, tq, n=30, seed=8, cols=("#D8D4C4", "#6A6658", "#FF8A2A"), fall=200, drift=60, size=(8, 20), y0=700,
                    y1=1500, a=max(0.0, 1 - hit))
        ctx.restore()
        pc.pulse(ctx, hit / 0.6, a=0.5)
        pc.label(ctx, 540, 330, ["DOOR", "SE", "VAAR"], t - b["p"], red=("DOOR",), size=96, seed=12)
        pc.label(ctx, 540, 470, ["SEEDHA", "NISHAANA"], t - b["n"], red=("NISHAANA",), size=72, bg="#FFF2D0", seed=13)
        pc.grain(ctx)


class Test(Cued):
    """Range control room: a big torn-paper screen with the flight trace, a tracking ship in the window, two DRDO
    scientists; on SAHI every tick turns green."""
    accent = GREEN

    def beats(self, d):
        return {"u": self.cue("UDAAN", d * 0.45), "s": self.cue("SAHI", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "beep"), (b["u"], "beep"), (b["s"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        tr = _ease(tq / max(b["s"], 0.1))
        ok = _ease((tq - b["s"]) / 0.4)
        ctx.save()
        pc.cam(ctx, 540, 1100, lerp(1.0, 1.08, clamp(tq / max(d, 0.1))), k=0.0)
        ctx.set_source_rgb(*hexc("#2A3440"))
        ctx.rectangle(-900, -900, W + 1800, H + 1800)
        ctx.fill()
        ctx.rectangle(640, 560, 380, 300)                           # window: sea + tracking ship
        ctx.set_source_rgb(*hexc("#7AA8D8"))
        ctx.fill()
        ctx.rectangle(640, 760, 380, 100)
        ctx.set_source_rgb(*hexc("#2E4E7E"))
        ctx.fill()
        ship(ctx, 830, 790, 0.6)
        line(ctx, [(640, 560), (1020, 560), (1020, 860), (640, 860), (640, 560)], hexc("#1A2028"), 14)

        def screen():
            ctx.rectangle(60, 560, 540, 400)
            ctx.set_source_rgb(*hexc("#0A1A12"))
            ctx.fill()
            for k in range(5):
                line(ctx, [(60, 640 + 70 * k), (600, 640 + 70 * k)], hexc("#1E3A28"), 2)
            pts = [(90 + 480 * (i / 40), 900 - 280 * math.sin(math.pi * i / 40) * (1 - 0.3 * i / 40)) for i in range(41)]
            n = max(2, int(41 * tr))
            line(ctx, pts[:n], hexc("#3AE07A"), 6)
            circle(ctx, *pts[n - 1], 10, hexc("#B8FFD0"))
        pc.cutout(ctx, screen, edge=8)
        for i, lab in enumerate(("RADAR", "EO TRACK", "TELEMETRY")):
            y = 1010 + 70 * i
            pc.paper_label(ctx, 260, y, [lab], size=40, bg=hexc("#F2E2BE"), seed=20 + i, rot=0.0)
            col = mix(hexc("#8A8A8A"), hexc("#2EB85A"), ok)
            circle(ctx, 460, y, 22, col)
            if ok > 0.5:
                line(ctx, [(448, y), (458, y + 10), (474, y - 12)], (1, 1, 1), 5)
        pc.torn_layer(ctx, 1300, hexc("#3A4450"), seed=42, amp=6, jag=3, shadow=0.4)
        piece(ctx, lambda: person(ctx, 300, 2150, 1.0, tq, "scientist", pose="point", mood="calm"), 300, tq, s=1.0, feet=2150, seed=8)
        piece(ctx, lambda: person(ctx, 780, 2150, 1.0, tq, "engineer", pose="cheer" if ok > 0.5 else "stand",
                                  mood="smile" if ok > 0.5 else "calm", flip=True), 780, tq, s=1.0, feet=2150, seed=9)
        ctx.restore()
        pc.label(ctx, 540, 330, ["POORI", "UDAAN", "TRACK"], t - b["u"], red=("TRACK",), size=86, seed=14)
        pc.label(ctx, 540, 470, ["HAR", "PAIMAANA", "SAHI"], t - b["s"], red=("SAHI",), size=70, bg="#FFF2D0", seed=15)
        pc.grain(ctx)


class Twist(Cued):
    """The torn-paper eye shuts on BAND; then two Su-30MKIs sweep a clean sky on AASMAAN."""
    accent = SAFFRON

    def beats(self, d):
        return {"b": self.cue("BAND", d * 0.45), "a": self.cue("AASMAAN", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["b"], "thud"), (b["a"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["a"]:
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.2, clamp(tq / max(b["a"], 0.1))), k=1.0)
            hills(ctx, tq, red=0.5, night=0.7)
            ctx.restore()
            pc.cutout(ctx, lambda: eye(ctx, 540, 1060, 340, close=_ease((tq - b["b"]) / 0.35), t=tq), edge=8)
            pc.label(ctx, 540, 330, ["RUDRAM", "KA", "KAAM"], t - 0.1, red=("RUDRAM",), size=88, seed=16)
            pc.label(ctx, 540, 470, ["PEHLE", "AANKHEN", "BAND"], t - b["b"], red=("BAND",), size=70, bg="#FFF2D0", seed=17)
        else:
            u = tq - b["a"]
            ctx.save()
            pc.cam(ctx, 540, 900, lerp(1.1, 1.0, _ease(u / 1.0)), k=0.0)
            paper_sky(ctx, ("#BFE0FF", "#8AC0F0", "#5A98D8", "#2A60A8"), seed=61)
            clouds(ctx, tq, speed=300, y0=1200, y1=1700, n=5, a=0.9)
            for i, (x0, y, L) in enumerate(((-300, 700, 700), (-600, 1020, 560))):
                x = x0 + 1100 * _ease(u / 1.4) + 40 * i
                pc.cutout(ctx, lambda x=x, y=y, L=L: flanker_side(ctx, x, y, L, -0.06, tq, burner=0.7, c=FLANKER), edge=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["PHIR", "AASMAAN", "APNA"], u, red=("APNA",), size=90, seed=18)
            pc.tear_in(ctx, u, col="#2A1A10")
        pc.grain(ctx)


class End(Cued):
    """Tricolour dawn: the pilot salutes before his Su-30; the torn-paper poll card; loops to the hook."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("AAPKE", d * 0.05), "c": self.cue("BRAHMOS", d * 0.60)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1300, lerp(1.1, 1.0, _ease(tq / 1.5)), k=0.0)
        paper_sky(ctx, ("#FF9933", "#FFC88A", "#FFFFFF", "#8AC88A"), seed=71)
        pc.rays(ctx, 540, 1050, 20, 1500, "#FFD27A", "#FFF2D0", rot=tq * 0.1, a=0.3)
        pc.torn_layer(ctx, 1400, hexc("#5A6A4A"), seed=72, amp=10, jag=4, shadow=0.35)
        pc.cutout(ctx, lambda: flanker_side(ctx, 640, 1300, 700, -0.02, tq, burner=0.0, c=FLANKER), edge=6)
        piece(ctx, lambda: person(ctx, 250, 2080, 1.05, tq, "pilot", pose="salute", mood="firm"), 250, tq, s=1.05, feet=2080, seed=10)
        ctx.restore()
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("AGLI BADI", "MISSILE?"),
                    options=("BRAHMOS-NG", "RUDRAM-3"), y=640)
        pc.grain(ctx)
        if t > d - 0.42:
            v = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook(), Khatra(), Launch(), Speed(), Shikar(), Test(), Twist(), End()]
SCENE_CLASSES = {"hook": Hook, "khatra": Khatra, "launch": Launch, "speed": Speed, "shikar": Shikar, "test": Test,
                 "twist": Twist, "end": End}

UPLOAD = {
    "titles": [
        "Rudram-2: Jang Ka Pehla Vaar Dushman Ke Radar Par #shorts",
        "Rudram-2 Missile Kya Karti Hai? Su-30MKI Se DRDO Test #shorts",
        "DRDO Rudram-2: Pehle Aankhen Band, Phir Aasmaan Apna #shorts",
    ],
    "thumb_text": "PEHLA VAAR",
    "queries": ["rudram 2 missile", "drdo rudram 2", "rudram missile kya hai"],
    "description": (
        "Rudram-2 missile kya hai? 29 May 2024 ko DRDO aur IAF ne Odisha tat ke paas Su-30MKI se Rudram-II ka "
        "flight-test kiya: desi, thos indhan wali air-launched missile, jo dushman ke kai tarah ke thikaano ko "
        "nishana banane ke liye hai. Jang mein pehla vaar dushman ki aankhon par hota hai: uske radar aur air defence par.\n\n"
        "Range ~300 km aur Mach 5+ speed media reports mein bataayi gayi hai, official release mein nahi.\n\n"
        "Sources: PIB / Ministry of Defence (29 May 2024, Rudram-II flight test); PIB (9 Oct 2020, Rudram-1 NGARM).\n\n"
        "Aapke hisaab se Bharat ki agli badi missile kaun si hogi? Comment mein likhiye."
    ),
    "tags": ["rudram 2", "rudram missile", "drdo", "su 30 mki", "indian air force", "sead", "reality shift",
             "indian defence"],
    "hashtags": ["#Shorts", "#Rudram2", "#DRDO"],
    "pinned_comment": "Pehle aankhen band, phir aasmaan apna. Agli badi missile kaun si: BrahMos-NG ya Rudram-3?",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 560, 1150, 1.1, k=1.0, ay=1150)
    hills(ctx, 0.5, red=0.6, night=0.5)
    piece(ctx, lambda: radar(ctx, 760, 1640, 0.9, 0.3, broken=0.3), 760, 0.0, s=0.9, w=360, h=760, feet=1640, seed=6)
    aw.blast(ctx, 760, 1300, 0.35, s=1.1)
    pc.cutout(ctx, lambda: rudram(ctx, 420, 980, 1.3, ang=0.55, burn=1.0, t=0.5), edge=7)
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
    big("PEHLA", 215, 160, (1.0, 1.0, 1.0), 16)
    big("VAAR!", 380, 160, hexc("#FF5A50"), 20)
    text(ctx, "RUDRAM-II", 540, 1720, 70, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.rudram_2_missile")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
