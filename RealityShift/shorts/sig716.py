"""Reality Shift Short - "SIG716: Army ne 2 baar kyun mangayi" (~21s, 6 scenes). Calendar 14 Dec, 11:30 AM.

Facts (see SOURCES): 72,400 SIG716 rifles bought fast-track in 2019 for frontline units; a further 73,000 ordered
(announced 26 Aug 2024). 7.62x51 mm round vs INSAS 5.56 mm; effective range about 600 m. No gore: hits are shown
on steel target plates only.

Usage:
  python make.py sig716 --kiki-export
  python make.py sig716 --check
  python make.py sig716 --preview
  python make.py sig716
"""

import importlib
import json
import math
import sys

import cairo

from core import delivery
from core import engine
from core import lego
from core.engine import *  # noqa: F401,F403
from shorts.chabahar import Cued
from shorts.akash import india_flag
from shorts.akashteer import poly
from shorts.insas import armoury, bullet, rifle, snowy
from shorts.kusha_sudarshan_chakra import jawan, split_divider

TOPIC = "SIG716 RIFLE INDIAN ARMY 72400 PLUS 73000 SECOND ORDER INSAS REPLACEMENT"
OUTPUTS = {"edge": "sig716_short.mp4", "files": "sig716_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "shutter", "palette": "glacier", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 102           # >= 6 away from 110 / 114 / 120 / 124 / 130 used lately
MUSIC_STYLE = "pulse"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["glacier"]
RED = hexc("#E2483A")
SAFFRON = hexc("#FF9933")
GREEN = hexc("#3DDC84")
SKY = hexc("#5FD3FF")
GOLD = hexc("#FFD166")
FIRE = hexc("#FF6A1A")
FDE = hexc("#9A8360")
STEEL = hexc("#8C96A0")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "SIG Sauer (Aug 2024): Indian Army orders an additional 73,000 SIG716 rifles, after 72,400 delivered under the "
    "2019 fast-track contract - https://www.sigsauer.com/blog/indian-army-orders-an-additional-73000-sig716-rifles",
    "ThePrint, 26 Aug 2024: second order of 73,000 SIG716 for frontline troops, DAC approval Dec 2023 - "
    "https://theprint.in/economy/indian-army-orders-an-additional-73000-sig716-rifles-sig-sauer/2241092",
    "The Defense Post, 28 Aug 2024: SIG716 in 7.62x51 mm replaces INSAS 5.56 mm in frontline/CI units - "
    "https://thedefensepost.com/2024/08/28/india-assault-rifles-sig-sauer/amp/",
]

SPEC = [
    {
        "key": "sarhad",
        "accent": SKY,
        "text": "LOC POST",
        "visual": "Snowy LoC post at night: jawan on watch with binoculars, two more jawans walk the sandbag line",
        "vo": [("hook", [
            ("सरहद पर तैनात जवानों को,", "SARHAD PAR TAINAT JAWANO KO,"),
        ])],
    },
    {
        "key": "sig",
        "accent": GOLD,
        "text": "SIG716",
        "visual": "Same post: the SIG716 slides in big with a cold glow on SIG, the jawan turns and salutes",
        "vo": [("hook", [
            ("सेना ने अमेरिका की", "SENA NE AMERICA KI"),
            ("सिग सात सौ सोलह दी।", "SIG 716 DI."),
        ])],
    },
    {
        "key": "fatafat",
        "accent": GOLD,
        "text": "2019 FAST TRACK",
        "visual": "Armoury: rifle crates drop in rows, a counter rolls up to 72,400 on BAHATTAR",
        "vo": [("build", [
            ("दो हजार उन्नीस में,", "2019 MEIN,"),
            ("बहत्तर हजार राइफलें", "72,000 RIFLES"),
            ("फटाफट मंगाई गईं।", "FATAFAT MANGAYI GAYI."),
        ])],
    },
    {
        "key": "range",
        "accent": SAFFRON,
        "text": "7.62 MM",
        "visual": "Small INSAS 5.56 round next to big 7.62 round; a tracer flies over a valley to a steel plate "
                  "600 m away, distance ticks light up on CHHAH SAU",
        "vo": [("tell", [
            ("इसकी गोली बड़ी है,", "ISKI GOLI BADI HAI,"),
            ("तो छह सौ मीटर तक", "TO 600 METER TAK"),
            ("मार करती है।", "MAAR KARTI HAI."),
        ])],
    },
    {
        "key": "rok",
        "accent": RED,
        "text": "INSAS vs SIG716",
        "visual": "Split: top INSAS round hits a steel plate that only wobbles; bottom SIG round knocks the plate "
                  "flat on ROK",
        "vo": [("punch", [
            ("इंसास की गोली", "INSAS KI GOLI"),
            ("घायल करती थी,", "GHAYAL KARTI THI,"),
            ("ये वहीं रोक देती है।", "YE WAHIN ROK DETI HAI."),
        ])],
    },
    {
        "key": "aur",
        "accent": GREEN,
        "text": "2024: +73,000",
        "visual": "Dawn post: long rows of new crates, tricolour waving, jawans salute with SIG716; loop to frame 0",
        "vo": [("punch", [
            ("इसलिए दो हजार चौबीस में,", "ISLIYE 2024 MEIN,"),
            ("सेना ने तिहत्तर हजार", "SENA NE 73,000"),
            ("और मंगा लीं।", "AUR MANGA LI."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "SARHAD": SKY, "AMERICA": SKY, "SIG": GOLD, "716": GOLD, "2019": GOLD, "72,000": GOLD, "FATAFAT": SAFFRON,
    "BADI": SAFFRON, "600": SAFFRON, "INSAS": RED, "GHAYAL": RED, "ROK": GREEN, "2024": GREEN, "73,000": GREEN,
    "MANGA": GREEN,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


def ashoka_chakra(ctx, x, y, r, a=1.0):
    """Navy Ashoka Chakra: rim, hub and 24 spokes."""
    navy = hexc("#000080")
    ctx.arc(x, y, r, 0, math.tau)
    rgba(ctx, navy, a)
    ctx.set_line_width(max(2.0, r * 0.14))
    ctx.stroke()
    for k in range(24):
        ang = k * math.tau / 24
        line(ctx, [(x, y), (x + r * math.cos(ang), y + r * math.sin(ang))], navy, max(1.0, r * 0.05), a)
    circle(ctx, x, y, r * 0.18, navy, a)


# ============================================================ props

def rifle_crate(ctx, x, y, s, a=1.0, stamp=True):
    """Long olive rifle crate with rope handles and a stencil rifle outline on the lid."""
    if a <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -150, -46, 300, 92, 8)
    rgba(ctx, hexc("#4E5A36"), a)
    ctx.fill_preserve()
    rgba(ctx, hexc("#2E361E"), a)
    ctx.set_line_width(5)
    ctx.stroke()
    for bx in (-110, 110):
        line(ctx, [(bx, -46), (bx, 46)], hexc("#3A4428"), 8, a)
    if stamp:
        line(ctx, [(-70, -4), (70, -4)], hexc("#E8E0C8"), 6, 0.8 * a)
        line(ctx, [(-40, -4), (-48, 18)], hexc("#E8E0C8"), 6, 0.8 * a)
        line(ctx, [(-10, -4), (-4, 16)], hexc("#E8E0C8"), 6, 0.8 * a)
        line(ctx, [(70, -4), (92, -4)], hexc("#E8E0C8"), 3, 0.8 * a)
    ctx.restore()


def steel_plate(ctx, x, y, s, fall=0.0, wob=0.0, hit=0.0):
    """Steel target plate on a post. fall 0..1 tips it flat backwards; wob = small swing; hit = spark flash."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    line(ctx, [(0, 0), (0, -140)], hexc("#4A4F55"), 12)
    rrect(ctx, -70, 0, 140, 24, 6)
    rgba(ctx, hexc("#3A3F45"))
    ctx.fill()
    ctx.translate(0, -140)
    ctx.rotate(0.12 * math.sin(wob) + 1.45 * ease_out_cubic(clamp(fall)))
    ctx.arc(0, -90, 80, 0, math.tau)
    g = cairo.LinearGradient(-80, -170, 80, -10)
    g.add_color_stop_rgb(0, *shade(STEEL, 1.25))
    g.add_color_stop_rgb(1, *shade(STEEL, 0.7))
    ctx.set_source(g)
    ctx.fill()
    for r in (55, 28):
        ctx.arc(0, -90, r, 0, math.tau)
        rgba(ctx, RED, 0.85)
        ctx.set_line_width(7)
        ctx.stroke()
    if hit > 0:
        glow(ctx, 0, -90, 120 * hit, GOLD, 0.9 * hit)
        for k in range(8):
            ang = k * math.tau / 8 + 0.3
            line(ctx, [(30 * math.cos(ang), -90 + 30 * math.sin(ang)),
                       ((30 + 70 * hit) * math.cos(ang), -90 + (30 + 70 * hit) * math.sin(ang))], GOLD, 5, hit)
    ctx.restore()


def valley(ctx, t, top=0, bottom=H):
    """Cold mountain valley at dusk between y top..bottom; far ridges and a snow floor."""
    g = cairo.LinearGradient(0, top, 0, bottom)
    g.add_color_stop_rgb(0, *hexc("#1B2440"))
    g.add_color_stop_rgb(0.7, *hexc("#7A6A8A"))
    g.add_color_stop_rgb(1, *hexc("#D8C8C0"))
    ctx.set_source(g)
    ctx.rectangle(-80, top, W + 160, bottom - top)
    ctx.fill()
    for k, (base, c) in enumerate(((0.62, "#4A5678"), (0.74, "#6A7898"))):
        yb = top + (bottom - top) * base
        ctx.move_to(-80, bottom)
        for x in range(-80, W + 120, 50):
            ctx.line_to(x, yb - (bottom - top) * 0.22 * abs(math.sin(x / 190 + k * 2.1)) * (0.5 + 0.5 * k))
        ctx.line_to(W + 80, bottom)
        ctx.close_path()
        rgba(ctx, hexc(c))
        ctx.fill()
    ctx.rectangle(-80, top + (bottom - top) * 0.86, W + 160, (bottom - top) * 0.14)
    rgba(ctx, hexc("#E8EEF8"))
    ctx.fill()


def snowfall(ctx, t, n=50, a=0.7):
    for i in range(n):
        x = (rnd(i, 1.3) * W + 30 * math.sin(t + i)) % W
        y = (rnd(i, 4.1) * H + t * (60 + 40 * rnd(i, 2.2))) % H
        circle(ctx, x, y, 2 + 3 * rnd(i, 7.7), WHITE, a)


# ============================================================ scenes

def post(ctx, t):
    """Snowy LoC post at night: moon, sandbag bunker line."""
    snowy(ctx, t)
    glow(ctx, 820, 300, 120, hexc("#DDE6FF"), 0.35)
    circle(ctx, 820, 300, 40, hexc("#EEF2FF"))
    for k in range(8):  # sandbag bunker
        ctx.save()
        ctx.translate(90 + 130 * k, 1030)
        ctx.scale(70, 30)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        rgba(ctx, hexc("#B8B0A0"))
        ctx.fill()


class Sarhad(Cued):
    def events(self, d):
        return [(0.05, "whoosh")]

    def draw(self, ctx, t, d):
        z = 1.12 - 0.08 * clamp(t / max(0.5, d))
        ctx.save()
        ctx.translate(540, 900)
        ctx.scale(z, z)
        ctx.translate(-540, -900)
        post(ctx, t)
        for i, x in enumerate((640, 900)):  # patrol along the sandbags
            jawan(ctx, x - 60 * (t / max(0.5, d)), 1150, 0.62, t + i, "stand", flip=True)
        jawan(ctx, 300, 1170, 0.86, t, "binocs")
        ctx.restore()
        snowfall(ctx, t)


class Sig(Cued):
    def beats(self, d):
        return {"sig": self.cue("SIG", d * 0.7)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["sig"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        post(ctx, t)
        jawan(ctx, 260, 1170, 0.82, t, "salute" if t > b["sig"] else "stand")
        u = ease_out_cubic(clamp((t - 0.15) / 0.9))
        rifle(ctx, lerp(1300, 640, u), 720, 1.05, kind="sig716", glow_c=SKY if t > b["sig"] - 0.2 else None,
              t=t, ang=-0.08 + 0.03 * math.sin(t * 1.5))
        snowfall(ctx, t)


class Fatafat(Cued):
    def beats(self, d):
        return {"n": self.cue("72,000", d * 0.45)}

    def events(self, d):
        n = self.beats(d)["n"]
        return [(0.1, "pop")] + [(n + 0.18 * k, "thud") for k in range(5)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        armoury(ctx, t)
        slots = [(260 + 280 * (k % 3), 1090 - 104 * (k // 3)) for k in range(12)]
        for k, (x, y) in enumerate(slots):
            drop = clamp((t - 0.25 - 0.16 * k) / 0.3)
            if drop <= 0:
                continue
            rifle_crate(ctx, x, lerp(y - 500, y, ease_out_cubic(drop)), 0.85)
        count = int(72400 * ease_out_cubic(clamp((t - b["n"] + 0.4) / 1.4)))
        rrect(ctx, 290, 250, 500, 150, 26)
        rgba(ctx, hexc("#111418"), 0.85)
        ctx.fill()
        text(ctx, f"{count:,}", 540, 328, 104, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=8)
        rifle(ctx, 540, 600, 0.75, kind="sig716", t=t, ang=0.0)


class Range(Cued):
    def beats(self, d):
        return {"m": self.cue("600", d * 0.5)}

    def events(self, d):
        m = self.beats(d)["m"]
        return [(0.1, "pop"), (m - 0.2, "whoosh"), (m + 0.9, "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        valley(ctx, t)
        # bullet compare on the left
        rrect(ctx, 50, 230, 330, 420, 28)
        rgba(ctx, hexc("#101419"), 0.75)
        ctx.fill()
        grow = ease_out_cubic(clamp(t / 0.6))
        bullet(ctx, 140, 590, 1.0, 190 * grow, 34)
        bullet(ctx, 285, 590, 1.0, 290 * grow, 50)
        text(ctx, "5.56", 140, 620, 34, WHITE, font=CAPTION_FONT, bold=False)
        text(ctx, "7.62", 285, 620, 34, SAFFRON, font=CAPTION_FONT, bold=False)
        # range line with ticks, tracer, plate far right
        y0 = 1000
        line(ctx, [(120, y0 + 60), (960, y0 + 60)], hexc("#2B3440"), 8, 0.8)
        fly = clamp((t - b["m"] + 0.2) / 1.0)
        for k in range(7):
            x = 120 + 140 * k
            lit = fly >= k / 6
            line(ctx, [(x, y0 + 40), (x, y0 + 80)], GOLD if lit else hexc("#2B3440"), 6)
            text(ctx, str(100 * k), x, y0 + 110, 30, GOLD if lit else WHITE, font=CAPTION_FONT, bold=False,
                 a=0.95 if lit else 0.5)
        hit = fly >= 1.0
        steel_plate(ctx, 960, y0 + 40, 0.6, hit=max(0.0, 1 - (t - b["m"] - 0.8) * 3) if hit else 0.0)
        jawan(ctx, 110, 1180, 0.55, t, "point")
        if 0 < fly < 1:
            x = lerp(200, 940, fly)
            line(ctx, [(x - 160, y0 - 54), (x, y0 - 54)], GOLD, 6, 0.9)
            circle(ctx, x, y0 - 54, 9, hexc("#FFF2C0"))
        rifle(ctx, 250, 1035, 0.36, kind="sig716", t=t)


class Rok(Cued):
    def beats(self, d):
        return {"g": self.cue("GHAYAL", d * 0.35), "rok": self.cue("ROK", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["g"], "beep"), (b["rok"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        for top, bottom, kind, key in ((150, 640, "insas", "g"), (640, 1200, "sig716", "rok")):
            ctx.save()
            ctx.rectangle(-80, top, W + 160, bottom - top)
            ctx.clip()
            valley(ctx, t, top - 200, bottom)
            hit_t = b[key]
            fly = clamp((t - hit_t + 0.5) / 0.5)
            cy = (top + bottom) / 2 + 40
            rifle(ctx, 230, cy, 0.62, kind=kind, t=t)
            if 0 < fly < 1:
                x = lerp(470, 800, fly)
                line(ctx, [(x - 120, cy - 5), (x, cy - 5)], GOLD, 6, 0.9)
            after = t - hit_t
            if kind == "insas":
                steel_plate(ctx, 860, cy + 150, 0.7, wob=after * 9 * math.exp(-max(0.0, after) * 1.2) if after > 0
                            else 0.0, hit=max(0.0, 1 - after * 3) if after > 0 else 0.0)
            else:
                steel_plate(ctx, 860, cy + 170, 0.7, fall=clamp(after / 0.45) if after > 0 else 0.0,
                            hit=max(0.0, 1 - after * 3) if after > 0 else 0.0)
            text(ctx, "INSAS" if kind == "insas" else "SIG716", 230, top + 70, 54,
                 RED if kind == "insas" else GREEN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=8)
            ctx.restore()
        split_divider(ctx, 640, GOLD)


class Aur(Cued):
    def beats(self, d):
        return {"n": self.cue("73,000", d * 0.5)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["n"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, *hexc("#2A3A6A"))
        g.add_color_stop_rgb(0.55, *hexc("#F4A86A"))
        g.add_color_stop_rgb(1, *hexc("#F8E0B8"))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        glow(ctx, 540, 640, 260, hexc("#FFE0A0"), 0.6)
        ctx.move_to(-80, 900)
        for x in range(-80, W + 120, 50):
            ctx.line_to(x, 760 - 140 * abs(math.sin(x / 230 + 0.4)))
        ctx.line_to(W + 80, 900)
        ctx.close_path()
        rgba(ctx, hexc("#7A8AAA"))
        ctx.fill()
        ctx.rectangle(-80, 880, W + 160, H)
        rgba(ctx, hexc("#E8EEF8"))
        ctx.fill()
        line(ctx, [(540, 900), (540, 300)], hexc("#C8C8C8"), 8)
        india_flag(ctx, 540, 300, 230, 150, t)
        ashoka_chakra(ctx, 655, 375 + 5 * math.sin(t * 4 + 13), 20)
        n = clamp((t - b["n"] + 0.3) / 1.2)
        for r in range(3):  # rows of new crates fanning back to the horizon
            for k in range(7):
                if (r * 7 + k) / 21 > n:
                    continue
                s = 0.36 + 0.14 * r
                rifle_crate(ctx, 90 + k * 150 + 40 * r, 840 + 50 * r, s)
        for i, x in enumerate((150, 400, 680, 930)):
            jawan(ctx, x, 1190, 0.6, t + i, "salute" if t > b["n"] else "stand")
        count = int(73000 * ease_out_cubic(n))
        text(ctx, f"+{count:,}", 540, 200, 92, GREEN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
        if t > d - 0.45:  # loop back into the hook's first frame
            ctx.push_group()
            Sarhad().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.45)) / 0.45))


SCENES = [Sarhad, Sig, Fatafat, Range, Rok, Aur]
SCENE_CLASSES = {"sarhad": Sarhad, "sig": Sig, "fatafat": Fatafat, "range": Range, "rok": Rok, "aur": Aur}


def write_alignment(final):
    out = [
        {
            "key": spec["key"],
            "start": round(s["start"], 3),
            "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]],
        }
        for spec, s in zip(SPEC, engine.SCENES)
    ]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "Army Ne SIG716 Do Baar Kyun Mangayi? 72,000 + 73,000 Rifles #shorts",
        "SIG716 vs INSAS: Frontline Jawan Ko Nayi Rifle Kyun Mili? #shorts",
        "Ek Rifle, Do Order: SIG716 Ka Sach #shorts",
    ],
    "title": "Army Ne SIG716 Do Baar Kyun Mangayi? 72,000 + 73,000 Rifles #shorts",
    "thumb_text": "DO BAAR KYUN MANGAYI",
    "queries": ["sig716 indian army", "sig 716 vs insas", "sig716 73000 order", "indian army new rifle"],
    "description": (
        "SIG716 Indian Army: 2019 mein fast-track se 72,400 SIG716 rifles aayi, frontline aur LoC ke jawanon ke "
        "liye. 7.62x51 mm ki badi goli, lagbhag 600 meter tak effective. INSAS ki 5.56 mm goli ke mukable ye zyada "
        "stopping power deti hai. Isliye August 2024 mein Army ne 73,000 SIG716 aur order ki.\n\n"
        "Frontline ke liye SIG716 behtar ya Made in India AK-203? Comment mein likho.\n\n"
        "Sources: SIG Sauer (Aug 2024), ThePrint (26 Aug 2024), The Defense Post (28 Aug 2024).\n\n"
        "#Shorts #SIG716 #IndianArmy #INSAS #RealityShift"
    ),
    "tags": [
        "sig716", "sig 716 indian army", "sig716 vs insas", "insas rifle", "ak 203", "indian army rifle",
        "indian army new rifle", "reality shift", "defence shorts",
    ],
    "hashtags": ["#Shorts", "#SIG716", "#IndianArmy"],
    "pinned_comment": "Debate: frontline jawan ke haath mein kya ho - SIG716 (America, 7.62 badi goli) ya AK-203 "
                      "(Made in India, Amethi)? Apna vote likho 👇",
}


def thumbnail(ctx):
    snowy(ctx, 0.4)
    glow(ctx, 540, 1050, 420, SKY, 0.35)
    rifle(ctx, 560, 1050, 1.25, kind="sig716", glow_c=SKY, t=0.3, ang=-0.08)
    jawan(ctx, 200, 1600, 0.9, 0.3, "salute")
    text(ctx, "SIG716", 540, 250, 150, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "DO BAAR KYUN", 540, 410, 120, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "72,000 + 73,000", 540, 540, 80, GREEN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=12)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, WHITE, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.sig716")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
