"""Reality Shift Short: Malacca Dilemma — China Ki Sabse Badi Kamzori Bharat Ke Haath Mein (~30s, 5 scenes).

Verified facts:
- China operates the world's largest navy by hull count (~370+ battle force ships, US DoD China Military Power Report).
- ~80% of China's seaborne crude oil imports and major trade transit the narrow Malacca Strait (CSIS / ORF).
- India's Andaman & Nicobar Command (ANC) sits directly at the western entrance of the Malacca Strait.
"""

import importlib
import json
import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core import delivery, engine, lego  # noqa: F401
from core.engine import *  # noqa: F401,F403
from shorts.chabahar import Cued
from shorts.malacca import (
    ACEH, CAMPBELL_BAY, CHANNEL, GALATHEA, GATE, GN, INDIRA_POINT, MALACCA, MID,
    ROUTE, WIDE, draw_map, jet, poly, proj, tanker, warship,
)

TOPIC = "CHINA MALACCA DILEMMA ANDAMAN NICOBAR NAVAL BLOCKADE"
OUTPUTS = {"edge": "malacca_dilemma_short.mp4", "files": "malacca_dilemma_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "scan", "palette": "glacier", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 116
MUSIC_STYLE = "tension"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 42.0

PAL = lego.PALETTES["glacier"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
CYAN = hexc("#5FD3FF")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "US DoD China Military Power Report / IISS Military Balance: PLAN as the world's largest navy by ship count.",
    "CSIS / Observer Research Foundation (ORF): The Malacca Dilemma (~80% of China's seaborne oil imports transit "
    "the Strait of Malacca, adjacent to India's Andaman and Nicobar Command).",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "",
        "visual": "Indian Ocean map: Chinese warships close-up; red warning zone locks onto Andaman & Nicobar choke point",
        "vo": [("hook", [("चीन के पास दुनिया की सबसे बड़ी नेवी है", "CHEEN KE PAAS DUNIYA KI SABSE BADI NAVY HAI"),
                         ("पर एक जगह ऐसी है", "PAR EK JAGAH AISI HAI"),
                         ("जहां वो भारत के सामने", "JAHAN WO BHARAT KE SAAMNE"),
                         ("बिल्कुल बेबस हो जाता है।", "BILKUL BEBAS HO JATA HAI.")])],
    },
    {
        "key": "strait",
        "accent": GOLD,
        "text": "",
        "visual": "Narrow Malacca Strait zoom: oil tankers and cargo ships stream through; '80% OIL & TRADE' callout",
        "vo": [("build", [("इसे कहते हैं मलक्का स्ट्रेट", "ISE KEHTE HAIN MALACCA STRAIT"),
                          ("एक संकरा समुद्री रास्ता", "EK SANKRA SAMUNDARI RAASTA"),
                          ("जहां से चीन का अस्सी प्रतिशत", "JAHAN SE CHEEN KA 80%"),
                          ("तेल और ट्रेड गुजरता है।", "TEL AUR TRADE GUZARTA HAI.")])],
    },
    {
        "key": "andaman",
        "accent": SAFFRON,
        "text": "",
        "visual": "Andaman & Nicobar Islands right at the strait entrance with glowing Indian naval radar & fighter patrol",
        "vo": [("tell", [("असली ट्विस्ट यह है कि", "ASLI TWIST YEH HAI KI"),
                         ("इस रास्ते के बिल्कुल मुंह पर", "IS RAASTE KE BILKUL MUNH PAR"),
                         ("भारत के अंडमान और निकोबार", "BHARAT KE ANDAMAN AUR NICOBAR"),
                         ("आइलैंड्स मौजूद हैं।", "ISLANDS MAUJOOD HAIN.")])],
    },
    {
        "key": "block",
        "accent": RED,
        "text": "",
        "visual": "Indian Navy warships patrol the channel; red BLOCKADE barrier cuts China's shipping line",
        "vo": [("punch", [("अगर जंग जैसे हालात बने", "AGAR JANG JAISE HALAAT BANE"),
                          ("तो इंडियन नेवी बिना एक गोली चलाए", "TO INDIAN NAVY BINA EK GOLI CHALAAYE"),
                          ("चीन की सप्लाई लाइन रोक सकती है।", "CHEEN KI SUPPLY LINE ROK SAKTI HAI.")])],
    },
    {
        "key": "dilemma",
        "accent": CYAN,
        "text": "",
        "visual": "Fast zoom-out map view of Indian Ocean with 'MALACCA DILEMMA' & debate question",
        "vo": [("punch", [("इसी डर को चीन मलक्का डिलेमा कहता है।", "ISI DAR KO CHEEN MALACCA DILEMMA KEHTA HAI."),
                          ("क्या भारत को यहां अपनी ताकत और बढ़ानी चाहिए।", "KYA BHARAT KO YAHAN TAAKAT AUR BADHANI CHAHIYE."),
                          ("कमेंट्स में जरूर बताएं।", "COMMENTS MEIN ZAROOR BATAAYEIN.")])],
    },
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]

HOT = {
    "CHEEN": RED, "NAVY": RED, "BHARAT": SAFFRON, "BEBAS": RED,
    "MALACCA": GOLD, "80%": GOLD, "TEL": GOLD, "TRADE": CYAN,
    "ANDAMAN": SAFFRON, "NICOBAR": SAFFRON, "INDIAN": SAFFRON,
    "SUPPLY": RED, "ROK": RED, "DILEMMA": GOLD, "TAAKAT": SAFFRON, "COMMENTS": CYAN,
}


# ============================================================ Scenes
class Hook(Cued):
    def beats(self, d):
        return {"bebas": d * 0.7}

    def events(self, d):
        return [(0.15, "whoosh", 0.5), (d * 0.7, "beep", 0.5)]

    def draw(self, ctx, t, d):
        u = clamp(t / max(d, 0.1))
        draw_map(ctx, WIDE, t)
        # Chinese ships approaching from East
        for k, (lon, lat) in enumerate(((102.5, 2.0), (100.5, 3.0), (98.5, 4.2))):
            px, py = proj(WIDE, lon - u * 1.2, lat)
            warship(ctx, px, py, s=0.75, ang=-0.4)
        # Red warning ring over Andaman & Nicobar
        ax, ay = proj(WIDE, *GN)
        r = 55 + 22 * math.sin(t * 6)
        glow(ctx, ax, ay, 140, RED, 0.45)
        rgba(ctx, RED, 0.9)
        ctx.set_line_width(5)
        ctx.arc(ax, ay, r, 0, 2 * math.pi)
        ctx.stroke()


class Strait(Cued):
    def beats(self, d):
        return {"pct": d * 0.6}

    def events(self, d):
        return [(0.15, "whoosh", 0.45)]

    def draw(self, ctx, t, d):
        draw_map(ctx, CHANNEL, t)
        # Oil tankers moving along ROUTE
        for i in range(4):
            idx = (i * 0.24 + t * 0.08) % 0.95
            p = int(idx * (len(ROUTE) - 1))
            lon, lat = ROUTE[p]
            px, py = proj(CHANNEL, lon, lat)
            tanker(ctx, px, py, s=0.85, ang=-0.6)
        text(ctx, "80% OIL & TRADE", 540, 320, 68, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=14)


class Andaman(Cued):
    def beats(self, d):
        return {"isl": d * 0.55}

    def events(self, d):
        return [(0.2, "shimmer", 0.5)]

    def draw(self, ctx, t, d):
        draw_map(ctx, MID, t)
        ax, ay = proj(MID, *GN)
        # Radar sweep from Andaman & Nicobar
        glow(ctx, ax, ay, 240, SAFFRON, 0.35)
        rgba(ctx, CYAN, 0.7)
        ctx.set_line_width(4)
        for rr in (90, 160, 230):
            ctx.arc(ax, ay, rr, 0, 2 * math.pi)
            ctx.stroke()
        jet(ctx, ax + 90 * math.cos(t * 2), ay - 70 + 30 * math.sin(t * 2), s=0.95, ang=0.4, c=SAFFRON)
        text(ctx, "ANDAMAN ADVANTAGE", 540, 310, 60, SAFFRON, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=14)


class Block(Cued):
    def beats(self, d):
        return {"rok": d * 0.6}

    def events(self, d):
        return [(0.15, "whoosh", 0.5), (d * 0.6, "boom", 0.65)]

    def draw(self, ctx, t, d):
        draw_map(ctx, MID, t)
        ax, ay = proj(MID, *GN)
        # Indian warships patrolling & blocking
        for k, dy in enumerate((-80, 0, 80)):
            warship(ctx, ax + 60 + k * 25, ay + dy, s=0.95, ang=0.2)
        # Red blockade line
        line(ctx, [(ax - 40, ay - 160), (ax + 140, ay + 160)], RED, 14)
        text(ctx, "BLOCKADE!", 540, 330, 82, RED, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=16)


class Dilemma(Cued):
    def beats(self, d):
        return {"ask": d * 0.6}

    def events(self, d):
        return [(0.15, "ghanti", 0.45)]

    def draw(self, ctx, t, d):
        draw_map(ctx, WIDE, t)
        ax, ay = proj(WIDE, *GN)
        glow(ctx, ax, ay, 220, SAFFRON, 0.4)
        text(ctx, "MALACCA DILEMMA", 540, 310, 72, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=16)
        text(ctx, "MORE POWER HERE?", 540, 410, 52, WHITE, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=12)
        if t > d - 0.45 and d > 0.6:
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENE_CLASSES = {"hook": Hook, "strait": Strait, "andaman": Andaman, "block": Block, "dilemma": Dilemma}

UPLOAD = {
    "titles": [
        "China Ki Sabse Badi Kamzori Jo Bharat Ke Haath Mein Hai! #shorts",
        "2.5 KM Ka Wo Rasta Jahan Bharat China Ko Rok Sakta Hai! #shorts",
        "Malacca Dilemma: China Ki Navy Bharat Ke Saamne Bebas Kyun Hai? #shorts",
    ],
    "thumb_text": "80% OIL BLOCKED!",
    "queries": [
        "malacca strait china india",
        "andaman nicobar malacca dilemma",
        "indian navy malacca blockade",
    ],
    "description": (
        "China ke paas duniya ki sabse badi navy hai, par Malacca Strait ke samne wo bilkul bebas ho jaata hai — "
        "kyunki is sakre samundari raste ke bilkul munh par Bharat ke Andaman aur Nicobar islands maujood hain, "
        "jahan se China ka lagbhag 80% oil aur trade guzarta hai.\n\n"
        "Sources:\n"
        "- US DoD China Military Power Report\n"
        "- CSIS / ORF Malacca Dilemma & Andaman-Nicobar Command\n\n"
        "#Shorts #MalaccaStrait #IndianNavy #China #RealityShift"
    ),
    "tags": [
        "malacca strait", "malacca dilemma", "indian navy china", "andaman nicobar naval base",
        "china oil supply", "reality shift", "geopolitics hindi shorts",
    ],
    "hashtags": ["#Shorts", "#MalaccaStrait", "#RealityShift"],
    "pinned_comment": (
        "Sach batana — kya Bharat ko Andaman & Nicobar mein apni naval taqat aur double karni chahiye? "
        "HAAN ya NAA, apni rai comments mein likho!"
    ),
}


def thumbnail(ctx):
    draw_map(ctx, WIDE, 0.5)
    ax, ay = proj(WIDE, *GN)
    glow(ctx, ax, ay, 240, RED, 0.55)
    warship(ctx, ax + 40, ay, s=1.25, ang=0.1)
    text(ctx, "80% OIL BLOCKED?", 540, 200, 86, RED, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "CHINA KI KAMZORI!", 540, 310, 72, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "REALITY SHIFT", 540, 1800, 40, CYAN, a=0.85)


def write_alignment(final: Path) -> None:
    out = [
        {"scene": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
         "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]}
        for spec, s in zip(SPEC, engine.SCENES)
    ]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.malacca_dilemma")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    total = sum(s["dur"] for s in engine.SCENES)
    write_alignment(final)
    upload_kit.build(story, final, total)


if __name__ == "__main__":
    main()
