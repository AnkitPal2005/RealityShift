"""Reality Shift Short - "Tiger Hill Capture 1999: 18 Grenadiers aur Yogendra Singh Yadav" (~21 s, 5 scenes / 10 shots).

Fresh angle focused on Tiger Hill (Point 5062 m) — sheer vertical ice-rock face climbed on the night of 3-4 July 1999
by 18 Grenadiers' Ghatak platoon, Grenadier Yogendra Singh Yadav (Param Vir Chakra), and the tricolour hoisted at dawn
on 4 July 1999. Different from tololing_1999.py (which covered Tololing / 2 Raj Rif / Major Vivek Gupta).

Facts (see SOURCES):
  - Tiger Hill overlooks National Highway 1D (Srinagar-Kargil-Leh) in the Dras sector at ~5,062 m (16,608 ft).
  - 18 Grenadiers assaulted on the night of 3-4 July 1999, scaling a nearly vertical cliff face with ropes in darkness.
  - Grenadier Yogendra Singh Yadav (Ghatak Platoon, 18 Grenadiers) climbed up despite multiple gunshot wounds,
    neutralized key enemy positions so his comrades could follow, and was awarded the Param Vir Chakra (he survived).
  - Indian tricolour raised on Tiger Hill Top on the morning of 4 July 1999.

Usage:
  python make.py tiger_hill_1999 --check | --preview | --kiki-export
  python make.py tiger_hill_1999
"""

import importlib
import json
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
from core.figures import camera, contact, flag, flash, form, mix, person, soft, stroke, vgrad
from shorts.chabahar import Cued

TOPIC = "TIGER HILL CAPTURE 1999 18 GRENADIERS YOGENDRA SINGH YADAV PVC KARGIL"
OUTPUTS = {"edge": "tiger_hill_1999_short.mp4", "files": "tiger_hill_1999_short.mp4"}
LEGO = {"header": "radar", "caption": "speech", "transition": "shutter", "palette": "amber", "ending": "prompt"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 104
MUSIC_STYLE = "march"
MUSIC_VOLUME = 0.16
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 27.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")

SOURCES = [
    "Battle of Tiger Hill (Wikipedia): Dras sector, 18 Grenadiers, night of 3-4 July 1999, tricolour hoisted 4 July - "
    "https://en.wikipedia.org/wiki/Battle_of_Tiger_Hill",
    "Yogendra Singh Yadav (Wikipedia): Ghatak Platoon, 18 Grenadiers, Param Vir Chakra for Tiger Hill assault - "
    "https://en.wikipedia.org/wiki/Yogendra_Singh_Yadav",
    "Indian Army / Gallantry Awards citation for Subedar Major (Honorary Captain) Yogendra Singh Yadav, PVC - "
    "https://www.gallantryawards.gov.in/awardee/1056",
]

SPEC = [
    {"key": "chattan", "accent": RED, "text": "",
     "visual": "Frame 0: tricolour on Tiger Hill at dawn; cut to sheer vertical ice-rock cliff at dusk with distant bunker silhouettes on top",
     "vo": [("hook", [("टाइगर हिल की", "TIGER HILL KI"), ("सीधी चट्टान पर,", "SEEDHI CHATTAN PAR,"),
                      ("दुश्मन को चढ़ाई", "DUSHMAN KO CHADHAI"), ("असंभव लगी।", "ASAMBHAV LAGI.")])]},
    {"key": "raat", "accent": SKY, "text": "",
     "visual": "Night of 3 July: snow flurries, jawans of 18 Grenadiers tied to climbing ropes ascending the vertical wall in moonlight",
     "vo": [("tell", [("तीन जुलाई रात,", "3 JULY RAAT,"), ("अठारह ग्रेनेडियर्स", "18 GRENADIERS"),
                      ("रस्सियों से अंधेरे में", "RASSIYON SE ANDHERE MEIN"), ("चढ़े।", "CHADHE.")])]},
    {"key": "yadav", "accent": SAFFRON, "text": "",
     "visual": "Close-up of Yogendra Singh Yadav climbing under tracer streaks, wounded yet eyes locked on the ridge top",
     "vo": [("build", [("गोलियां लगने पर भी,", "GOLIYAN LAGNE PAR BHI,"),
                       ("योगेंद्र यादव घायल होकर", "YOGENDRA YADAV GHAYAL HOKAR"),
                       ("चोटी पर पहुंचे।", "CHOTI PAR PAHUNCHE.")])]},
    {"key": "bunker", "accent": GOLD, "text": "",
     "visual": "Stone bunker burst under dramatic flash; jawans rush up the rope line behind him to hold the crest",
     "vo": [("punch", [("उन्होंने बंकर तोड़ा,", "UNHONE BUNKER TODA,"),
                       ("तो साथियों के लिए", "TO SAATHIYON KE LIYE"),
                       ("ऊपर रास्ता खुल गया।", "UPAR RAASTA KHUL GAYA.")])]},
    {"key": "tiranga", "accent": GREEN, "text": "",
     "visual": "4 July morning dawn: Indian tricolour rises above Tiger Hill peak, jawans salute; loop back to frame 0",
     "vo": [("punch", [("चार जुलाई सुबह", "4 JULY SUBAH"), ("तिरंगा लहराया,", "TIRANGA LEHRAYA,"),
                       ("और टाइगर हिल", "AUR TIGER HILL"), ("भारत का हुआ।", "BHARAT KA HUA.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "TIGER": SAFFRON, "HILL": SAFFRON, "CHATTAN": SKY, "DUSHMAN": RED, "ASAMBHAV": RED,
    "3": GOLD, "4": GOLD, "JULY": GOLD, "18": SAFFRON, "GRENADIERS": SAFFRON,
    "GOLIYAN": RED, "YOGENDRA": SAFFRON, "YADAV": SAFFRON, "BUNKER": GOLD, "TIRANGA": GREEN, "BHARAT": GREEN,
}

TOP = (555, 680)


# ============================================================ painted mountain

def smooth(ctx, pts, k=1 / 6):
    fg.smooth(ctx, pts, k=k)


def line(ctx, pts, col, w, a=1.0):
    if len(pts) < 2:
        return
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgba(col[0], col[1], col[2], a)
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


def tiger_hill(ctx, t, mood="dusk"):
    """Sheer vertical Tiger Hill cliff face with snow patches across dusk/night/dawn."""
    if mood == "night":
        vgrad(ctx, [(0, "#040914"), (0.5, "#0E1D34"), (1, "#122238")], 0, H)
        soft(ctx, 240, 260, 120, 120, hexc("#CFE6FF"), 0.28)
        for k in range(36):
            sx = (k * 173) % W
            sy = (k * 97) % 620
            soft(ctx, sx, sy, 2.5, 2.5, (1, 1, 1), 0.55)
        rock_hi, rock_lo, snow = hexc("#2B394B"), hexc("#0D1520"), hexc("#9AB8D8")
    elif mood == "dawn":
        vgrad(ctx, [(0, "#1D3354"), (0.42, "#C86842"), (0.72, "#FFD280"), (1, "#2B2A38")], 0, H)
        soft(ctx, 560, 620, 440, 240, hexc("#FFE8A6"), 0.50)
        rock_hi, rock_lo, snow = hexc("#6E5848"), hexc("#241C22"), hexc("#FFEEDD")
    else:
        vgrad(ctx, [(0, "#0C152B"), (0.5, "#303854"), (1, "#6B5248")], 0, H)
        soft(ctx, 560, 740, 380, 200, hexc("#FF9E64"), 0.22)
        rock_hi, rock_lo, snow = hexc("#4A4452"), hexc("#181622"), hexc("#C8D4E6")

    # Distant background peaks
    form(ctx, [(-40, 1280), (140, 840), (310, 960), (500, 760), (740, 920), (940, 800), (1120, 1280)],
         mix(rock_hi, (0.5, 0.6, 0.8), 0.25), rock_lo, (540, 760), (540, 1280), k=0.05, w=0)

    # Sheer foreground Tiger Hill vertical face
    cliff = [(-20, H), (-20, 1340), (190, 1180), (330, 960), (430, 740), (555, 680),
             (690, 730), (790, 960), (930, 1240), (1100, 1440), (1100, H)]
    form(ctx, cliff, rock_hi, rock_lo, (540, 680), (540, H), k=0.06, w=2.0)

    # Snow streaks along ridges
    form(ctx, [(455, 720), (555, 680), (655, 725), (605, 810), (540, 770), (470, 820)], snow, rock_hi, (555, 680), (555, 820), k=0.08, w=0)
    form(ctx, [(340, 960), (420, 880), (480, 950), (420, 1080), (360, 1040)], snow, rock_hi, (410, 880), (410, 1080), k=0.08, w=0)

    # Subtle blowing snow
    for k in range(18):
        px = (k * 93 + t * 55) % (W + 40) - 20
        py = (k * 137 + t * 38) % H
        soft(ctx, px, py, 3.2, 3.2, (1, 1, 1), 0.35 if mood == "night" else 0.20)


def tracers(ctx, t, count=4):
    for k in range(count):
        p = ((t * 1.9 + k * 0.27) % 1.0)
        x0, y0 = 560 + (k - 1.5) * 45, 705
        x1, y1 = lerp(x0, 260 + k * 140, p), lerp(y0, 1520, p)
        x_tail, y_tail = lerp(x0, 260 + k * 140, max(0, p - 0.14)), lerp(y0, 1520, max(0, p - 0.14))
        line(ctx, [(x_tail, y_tail), (x1, y1)], hexc("#FF9E48"), 5.5, 0.9)
        line(ctx, [(x_tail, y_tail), (x1, y1)], (1, 1, 0.85), 2.2, 1.0)


def summit_win(ctx, t, q):
    tiger_hill(ctx, t, "dawn")
    flag(ctx, TOP[0] + 10, TOP[1] - 12, t, "india", 1.15 * max(0.2, q), 420)
    for dx, who, pose in ((-130, "fauji", "salute"), (-20, "fauji2", "salute"), (110, "fauji", "cheer")):
        contact(ctx, TOP[0] + dx, TOP[1] + 55, 65, 0.4)
        person(ctx, TOP[0] + dx, TOP[1] + 55, 0.34, t + dx, who, pose, "smile", lit="#FFE4A8", lit_a=0.32)


# ============================================================ scenes

class Chattan(Cued):
    def beats(self, d):
        return {"cut": max(1.0, self.cue("DUSHMAN", d * 0.5) - 0.2)}

    def events(self, d):
        return [(0.1, "thud"), (self.beats(d)["cut"], "whoosh")]

    def draw(self, ctx, t, d):
        cut = self.beats(d)["cut"]
        if t < cut:
            u = clamp(t / cut)
            ctx.save()
            camera(ctx, lerp(1.08, 1.0, ease_in_out(u)), 540, 820)
            summit_win(ctx, t, 1.0)
            ctx.restore()
        else:
            u = clamp((t - cut) / max(0.5, d - cut))
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 555, 860)
            tiger_hill(ctx, t, "dusk")
            # Distant dark silhouettes at crest
            for dx in (-48, 0, 50):
                person(ctx, TOP[0] + dx, TOP[1] + 12, 0.14, t, "fauji", "guard", "firm")
            ctx.restore()


class Raat(Cued):
    def beats(self, d):
        return {"b": max(1.0, self.cue("RASSIYON", d * 0.5) - 0.15)}

    def events(self, d):
        return [(0.1, "thud"), (self.beats(d)["b"], "whoosh")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(0.6, d))
        ctx.save()
        camera(ctx, lerp(1.06, 1.18, ease_in_out(u)), 470, lerp(1300, 960, ease_in_out(u)))
        tiger_hill(ctx, t, "night")
        # Climbing rope
        rope = [(545, 700), (495, 920), (455, 1180), (415, 1460), (390, 1680)]
        line(ctx, rope, hexc("#D8BE94"), 6.0, 0.9)
        for k, p in enumerate((0.18, 0.42, 0.68)):
            jy = lerp(1480, 920, p + u * 0.16)
            jx = lerp(410, 505, p + u * 0.16)
            person(ctx, jx, jy, 0.34, t + k, ("fauji", "fauji2", "fauji")[k], "climb" if hasattr(fg, "climb") else "guard",
                   "firm", lit="#B6D8FF", lit_a=0.25)
        ctx.restore()


class Yadav(Cued):
    def beats(self, d):
        return {"hit": max(0.9, self.cue("YOGENDRA", d * 0.4) - 0.1)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["hit"], "boom")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(0.5, d))
        ctx.save()
        camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 540, 1080)
        tiger_hill(ctx, t, "night")
        tracers(ctx, t, count=5)
        contact(ctx, 500, 1680, 180, 0.48)
        person(ctx, 500, 1680, 1.24, t, "fauji", "guard", "firm", lit="#FFD6A0", lit_a=0.35)
        ctx.restore()
        flash(ctx, t, self.beats(d)["hit"], (1, 0.85, 0.55), 0.35, 0.22)


class Bunker(Cued):
    def beats(self, d):
        return {"boom": max(0.7, self.cue("TODA", d * 0.38) - 0.1)}

    def events(self, d):
        b = self.beats(d)["boom"]
        return [(b, "boom"), (b + 0.15, "thud")]

    def draw(self, ctx, t, d):
        boom = self.beats(d)["boom"]
        u = clamp(t / max(0.5, d))
        ctx.save()
        camera(ctx, lerp(1.18, 1.05, ease_in_out(u)), 555, 820)
        tiger_hill(ctx, t, "night")
        # Stone bunker on crest
        form(ctx, [(485, 700), (505, 650), (615, 650), (635, 700)], hexc("#4A4440"), hexc("#1A1614"), (560, 650), (560, 700), k=0.06, w=2.0)
        if t >= boom:
            q = clamp((t - boom) / 0.55)
            soft(ctx, 560, 675, 190 * (0.4 + q), 150 * (0.4 + q), hexc("#FF9638"), 0.82 * (1.0 - 0.45 * q))
            soft(ctx, 560, 675, 95 * (0.4 + q), 80 * (0.4 + q), hexc("#FFF6C8"), 0.95 * (1.0 - 0.6 * q))
        for k, dx in enumerate((-80, 0, 80)):
            person(ctx, 555 + dx, lerp(920, 760, u), 0.36, t + k, ("fauji", "fauji2", "fauji")[k], "cheer" if t >= boom else "aim", "firm")
        ctx.restore()
        flash(ctx, t, boom, (1, 0.9, 0.6), 0.55, 0.28)


class Tiranga(Cued):
    def beats(self, d):
        return {"f": max(0.8, self.cue("TIRANGA", d * 0.35) - 0.1)}

    def events(self, d):
        f = self.beats(d)["f"]
        return [(0.1, "thud"), (f, "boom"), (f + 0.12, "shimmer")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        q = ease_out_back(clamp((t - f) / 0.5)) if t >= f else 0.18
        ctx.save()
        camera(ctx, lerp(1.12, 1.0, ease_in_out(clamp(t / max(0.6, d)))), 540, 820)
        summit_win(ctx, t, q)
        ctx.restore()
        flash(ctx, t, f, (1, 1, 0.9), 0.52, 0.26)
        if t > d - 0.25:
            ctx.push_group()
            Chattan().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.25)) / 0.25))


SCENE_CLASSES = {"chattan": Chattan, "raat": Raat, "yadav": Yadav, "bunker": Bunker, "tiranga": Tiranga}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]}
           for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "Tiger Hill 1999: Seedhi Chattan Par 18 Grenadiers Kaise Chadhe? #shorts",
        "Yogendra Singh Yadav PVC: Tiger Hill Ki Asli Kahani #shorts",
        "4 July 1999 Ko Tiger Hill Par Tiranga Kaise Lehraya? #shorts",
    ],
    "title": "Tiger Hill 1999: Seedhi Chattan Par 18 Grenadiers Kaise Chadhe? #shorts",
    "thumb_text": "TIGER HILL 1999",
    "queries": ["tiger hill 1999", "18 grenadiers kargil", "yogendra singh yadav pvc"],
    "description": (
        "Tiger Hill Capture, Kargil 1999: Dras sector ki lagbhag 5,062 meter oonchi is seedhi chattan par dushman ko "
        "lagta tha ki koi neeche se nahi aa sakta.\n\n"
        "3-4 July 1999 ki raat 18 Grenadiers ke Ghatak platoon ne andhere mein rassiyon ke sahare chadhai ki. "
        "Grenadier Yogendra Singh Yadav kai goliyan lagne ke baad bhi upar pahunche aur dushman ke bunker tode "
        "(unhe Param Vir Chakra mila). 4 July ki subah Tiger Hill par Bharat ka tiranga lehraya.\n\n"
        "Comment mein batao: Kargil ki sabse mushkil jeet kaunsi thi — TOLOLING ya TIGER HILL?\n\n"
        "Sources: Wikipedia (Battle of Tiger Hill, Yogendra Singh Yadav), Gallantry Awards India.\n\n"
        "#Shorts #TigerHill #Kargil1999 #IndianArmy #RealityShift"
    ),
    "tags": ["tiger hill", "tiger hill 1999", "18 grenadiers", "yogendra singh yadav", "param vir chakra",
             "kargil war", "indian army", "dras", "reality shift"],
    "hashtags": ["#Shorts", "#TigerHill", "#Kargil1999"],
    "pinned_comment": "Kargil ki sabse mushkil jeet kaunsi thi: TOLOLING (turning point) ya TIGER HILL (seedhi chattan)? Ek chuno! Jai Hind",
}


def thumbnail(ctx):
    tiger_hill(ctx, 1.0, "dawn")
    flag(ctx, 290, 980, 1.0, "india", 1.15, 360)
    person(ctx, 790, 1860, 1.45, 1.0, "fauji", "salute", "firm", lit="#FFE4A8", lit_a=0.35)
    g = cairo.LinearGradient(0, 0, 0, 580)
    g.add_color_stop_rgba(0, 0.03, 0.05, 0.14, 1)
    g.add_color_stop_rgba(0.7, 0.03, 0.05, 0.14, 0.8)
    g.add_color_stop_rgba(1, 0.03, 0.05, 0.14, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 580)
    ctx.fill()
    text(ctx, "TIGER HILL", 540, 220, 152, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=22)
    text(ctx, "18 GRENADIERS 1999", 540, 395, 108, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=22)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=0.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.tiger_hill_1999")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
