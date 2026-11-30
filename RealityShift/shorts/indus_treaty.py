"""Reality Shift Short: Indus Waters Treaty — India Rejects Hague Court Order (~22s, 5 scenes).

Verified facts (2025-2026):
- April 2025: Following the Pahalgam terror attack, India placed the 1960 Indus Waters Treaty in abeyance.
- 31 Aug 2026: The Permanent Court of Arbitration (PCA) in The Hague ruled India cannot unilaterally suspend the
  treaty and ordered restrictions on construction at India's Ratle hydroelectric project on the Chenab River.
- India rejected the Hague ruling as "illegally constituted" and kept the treaty suspended.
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
from shorts.thiruparankundram import draw_face, leader_modi, crpf_guard, justice_scales

TOPIC = "INDUS WATERS TREATY INDIA REJECTS HAGUE COURT RATLE DAM"
OUTPUTS = {"edge": "indus_treaty_short.mp4", "files": "indus_treaty_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "shutter", "palette": "khaki", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 94
MUSIC_STYLE = "march"
KIKI_PAUSE_MS = 150
MAX_SECONDS = 30.0

PAL = lego.PALETTES["khaki"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
WATER = hexc("#38BDF8")
WATER_DARK = hexc("#0369A1")
CONCRETE = hexc("#64748B")
SKIN_M = hexc("#C68B59")
SKIN_L = hexc("#D8AC8A")
WOOD = hexc("#4A2C18")
WHITE = (1.0, 1.0, 1.0)
GROUND_Y = 1080

SOURCES = [
    "The Hindu / Al Jazeera (Aug-Sep 2026): Hague Court of Arbitration rules India cannot unilaterally suspend the 1960 Indus Waters Treaty and restricts Ratle dam works.",
    "The Bar Bulletin / IndiaTimes (Sep 2026): India rejects the Hague tribunal verdict as illegally constituted and keeps the treaty in abeyance.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "",
        "visual": "PM Modi stands firm in front of the locked Chenab dam while a Pakistani official reacts in shock",
        "vo": [("hook", [("भारत ने विदेशी अदालत का फैसला ठुकराकर", "BHARAT NE VIDESHI ADALAT KA FAISLA THUKRAKAR"),
                         ("पाकिस्तान का पानी रोके रखा।", "PAKISTAN KA PAANI ROKE RAKHA.")])],
    },
    {
        "key": "hague",
        "accent": GOLD,
        "text": "",
        "visual": "The Hague Courtroom: 3 international judges at wooden bench with gavel & CANNOT SUSPEND order",
        "vo": [("build", [("हेग कोर्ट ने कहा कि", "HAGUE COURT NE KAHA KI"),
                          ("भारत सिंधु समझौता", "BHARAT SINDHU SAMJHAUTA"),
                          ("नहीं रोक सकता।", "NAHI ROK SAKTA.")])],
    },
    {
        "key": "ratle",
        "accent": WATER,
        "text": "",
        "visual": "Ratle hydroelectric dam with Indian engineers in safety helmets & vests under HALT DAM WORK alert",
        "vo": [("tell", [("अदालत ने चिनाब नदी पर", "ADALAT NE CHINAB NADI PAR"),
                         ("रातले डैम का काम रोकने का", "RATLE DAM KA KAAM ROKNE KA"),
                         ("आदेश दिया।", "AADESH DIYA.")])],
    },
    {
        "key": "reject",
        "accent": SAFFRON,
        "text": "",
        "visual": "Indian diplomat at podium stamps INDIA REJECTED & ILLEGAL over the Hague Court order",
        "vo": [("punch", [("भारत ने इस कोर्ट को ही अवैध बताकर", "BHARAT NE IS COURT KO HI AVAIDH BATAKAR"),
                          ("आदेश मानने से मना किया।", "AADESH MAANNE SE MANA KIYA.")])],
    },
    {
        "key": "closed",
        "accent": RED,
        "text": "",
        "visual": "Locked dam gates with security guard & glowing TREATY SUSPENDED beacon",
        "vo": [("punch", [("आज भी सिंधु जल समझौता", "AAJ BHI SINDHU JAL SAMJHAUTA"),
                         ("पूरी तरह बंद पड़ा है।", "POORI TARAH BAND PADA HAI.")])],
    },
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]

HOT = {
    "BHARAT": SAFFRON, "THUKRAKAR": RED, "PAKISTAN": RED, "PAANI": WATER,
    "HAGUE": GOLD, "SINDHU": WATER, "NAHI": RED, "RATLE": GOLD, "DAM": GOLD,
    "ROKNE": RED, "AVAIDH": RED, "MANA": RED, "BAND": RED,
}


# ============================================================ environments & characters

def dam_scene(ctx, t, gates_closed=True, halt=False):
    g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
    g.add_color_stop_rgba(0.0, *hexc("#091118"), 1.0)
    g.add_color_stop_rgba(0.6, *hexc("#13232F"), 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#1B3238"), 1.0)
    ctx.rectangle(-80, 0, W + 160, GROUND_Y)
    ctx.set_source(g)
    ctx.fill()

    pts = [(-80, GROUND_Y), (180, 500), (480, 720), (790, 480), (W + 80, GROUND_Y)]
    ctx.move_to(*pts[0])
    for px, py in pts[1:]:
        ctx.line_to(px, py)
    ctx.close_path()
    rgba(ctx, hexc("#1B2822"), 1.0)
    ctx.fill()

    # Concrete Dam Wall
    rrect(ctx, 180, 560, 720, 420, 16)
    rgba(ctx, CONCRETE, 1.0)
    ctx.fill()
    for gx in (270, 415, 560, 705):
        rrect(ctx, gx, 610, 82, 260, 8)
        rgba(ctx, hexc("#334155") if gates_closed else WATER, 0.95)
        ctx.fill()
        if gates_closed:
            line(ctx, [(gx + 10, 630), (gx + 72, 850)], RED, 5, a=0.75)

    # River water
    ctx.rectangle(-80, 910, W + 160, 170)
    rgba(ctx, WATER_DARK, 0.92)
    ctx.fill()
    for w in range(4):
        wy = 940 + w * 28
        line(ctx, [(80 + math.sin(t * 3 + w) * 20, wy), (1000 + math.sin(t * 3 + w) * 20, wy)], WATER, 3, a=0.45)

    if halt:
        rrect(ctx, 310, 405, 460, 100, 16)
        rgba(ctx, hexc("#1A0810"), 0.92)
        ctx.fill()
        rrect(ctx, 310, 405, 460, 100, 16)
        rgba(ctx, RED, 1.0)
        ctx.set_line_width(7)
        ctx.stroke()
        text(ctx, "HALT DAM WORK", 540, 472, 52, RED, font=CAPTION_FONT, bold=False)

    ctx.rectangle(-80, GROUND_Y, W + 160, H - GROUND_Y)
    rgba(ctx, PAL["panel"], 1.0)
    ctx.fill()


def pak_official(ctx, x, y, s, t, flip=True):
    """Shocked Pakistani official in dark suit & Jinnah cap."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    rrect(ctx, -46, -150, 92, 145, 8)
    rgba(ctx, hexc("#1E293B"), 1.0)
    ctx.fill()
    rrect(ctx, -54, -290, 108, 150, 14)
    rgba(ctx, hexc("#0F172A"), 1.0)
    ctx.fill()
    # White collar + green tie
    ctx.move_to(-22, -290)
    ctx.line_to(0, -240)
    ctx.line_to(22, -290)
    rgba(ctx, WHITE, 0.95)
    ctx.fill()
    line(ctx, [(0, -280), (0, -180)], hexc("#15803D"), 10)
    # Arms raised slightly in shock
    rrect(ctx, -72, -280, 20, 105, 8)
    rgba(ctx, hexc("#0F172A"), 1.0)
    ctx.fill()
    rrect(ctx, 52, -280, 20, 105, 8)
    rgba(ctx, hexc("#0F172A"), 1.0)
    ctx.fill()
    draw_face(ctx, 0, -340, 42, SKIN_M, t, mood="speak", look=(-0.3, 0.0), moustache=True)
    # Dark cap
    rrect(ctx, -40, -398, 80, 34, 10)
    rgba(ctx, hexc("#111827"), 1.0)
    ctx.fill()
    ctx.restore()


def dam_engineer(ctx, x, y, s, t, flip=False):
    """Indian dam engineer in yellow safety helmet & high-vis vest."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    rrect(ctx, -42, -145, 84, 140, 8)
    rgba(ctx, hexc("#1E3A5F"), 1.0)
    ctx.fill()
    rrect(ctx, -50, -285, 100, 145, 14)
    rgba(ctx, SAFFRON, 0.95)
    ctx.fill()
    # Reflective stripes
    line(ctx, [(-50, -230), (50, -230)], GOLD, 8)
    line(ctx, [(-50, -185), (50, -185)], GOLD, 8)
    rrect(ctx, -68, -275, 20, 105, 8)
    rgba(ctx, hexc("#1E3A5F"), 1.0)
    ctx.fill()
    rrect(ctx, 48, -275, 20, 105, 8)
    rgba(ctx, hexc("#1E3A5F"), 1.0)
    ctx.fill()
    draw_face(ctx, 0, -335, 40, SKIN_M, t, mood="stern", look=(0.2, 0.0), moustache=True)
    # Yellow hard hat
    ctx.arc(0, -354, 44, math.pi, 0)
    rgba(ctx, GOLD, 1.0)
    ctx.fill()
    rrect(ctx, -50, -358, 100, 12, 5)
    rgba(ctx, GOLD, 1.0)
    ctx.fill()
    ctx.restore()


def diplomat_india(ctx, x, y, s, t):
    """Indian diplomat in dark bandhgala suit with tricolour pin."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -48, -145, 96, 140, 8)
    rgba(ctx, hexc("#1E293B"), 1.0)
    ctx.fill()
    rrect(ctx, -56, -295, 112, 160, 14)
    rgba(ctx, hexc("#111827"), 1.0)
    ctx.fill()
    # Bandhgala collar + tricolour pin
    rrect(ctx, -20, -302, 40, 18, 4)
    rgba(ctx, hexc("#1F2937"), 1.0)
    ctx.fill()
    rrect(ctx, 18, -255, 24, 6, 2)
    rgba(ctx, SAFFRON, 1.0)
    ctx.fill()
    rrect(ctx, 18, -249, 24, 6, 2)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    rrect(ctx, 18, -243, 24, 6, 2)
    rgba(ctx, INDIA_GREEN, 1.0)
    ctx.fill()
    rrect(ctx, -74, -285, 22, 115, 9)
    rgba(ctx, hexc("#111827"), 1.0)
    ctx.fill()
    rrect(ctx, 52, -285, 22, 115, 9)
    rgba(ctx, hexc("#111827"), 1.0)
    ctx.fill()
    draw_face(ctx, 0, -345, 44, SKIN_M, t, mood="stern", glasses=True, moustache=True)
    ctx.arc(0, -360, 42, math.pi, 0)
    rgba(ctx, hexc("#1F2937"), 1.0)
    ctx.fill()
    ctx.restore()


# ============================================================ scenes

class Hook(Cued):
    def beats(self, d):
        return {"lock": self.cue("ROKE", d * 0.65)}

    def events(self, d):
        return [(0.05, "boom", 0.65)]

    def draw(self, ctx, t, d):
        dam_scene(ctx, t, gates_closed=True)
        leader_modi(ctx, 215, GROUND_Y, 1.06, t, mood="stern", flip=False)
        pak_official(ctx, 865, GROUND_Y, 1.02, t, flip=True)

        u = ease_out_back(clamp((t - 0.25) / 0.4))
        if u > 0.01:
            ctx.save()
            ctx.translate(540, 390)
            ctx.rotate(-0.08)
            ctx.scale(u, u)
            rrect(ctx, -210, -54, 420, 108, 14)
            rgba(ctx, RED, 0.94)
            ctx.fill()
            text(ctx, "WATER STOPPED", 0, 18, 52, WHITE, font=CAPTION_FONT, bold=False)
            ctx.restore()


class Hague(Cued):
    def beats(self, d):
        return {"gavel": self.cue("NAHI", d * 0.6)}

    def events(self, d):
        return [(self.beats(d)["gavel"], "thud", 0.6)]

    def draw(self, ctx, t, d):
        # Courtroom interior
        g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
        g.add_color_stop_rgba(0.0, *hexc("#111827"), 1.0)
        g.add_color_stop_rgba(1.0, *hexc("#1F2937"), 1.0)
        ctx.rectangle(-80, 0, W + 160, GROUND_Y)
        ctx.set_source(g)
        ctx.fill()
        # Wood wall paneling
        for wx in range(60, W, 180):
            rrect(ctx, wx, 180, 150, 560, 8)
            rgba(ctx, WOOD, 0.45)
            ctx.fill()

        # 3 International Court Judges behind bench
        for jx, skin, hair_c in ((260, SKIN_L, hexc("#E5E7EB")), (540, SKIN_L, hexc("#9CA3AF")), (820, SKIN_M, hexc("#D1D5DB"))):
            ctx.save()
            ctx.translate(jx, 760)
            ctx.move_to(-85, 0)
            ctx.line_to(-55, -260)
            ctx.line_to(55, -260)
            ctx.line_to(85, 0)
            ctx.close_path()
            rgba(ctx, hexc("#0F172A"), 0.98)
            ctx.fill()
            rrect(ctx, -18, -255, 36, 46, 4)
            rgba(ctx, WHITE, 0.95)
            ctx.fill()
            draw_face(ctx, 0, -310, 42, skin, t, mood="stern", glasses=(jx == 540))
            ctx.arc(0, -324, 42, math.pi, 0)
            rgba(ctx, hair_c, 0.96)
            ctx.fill()
            ctx.restore()

        # Grand wooden bench
        rrect(ctx, 90, 740, 900, 340, 14)
        rgba(ctx, WOOD, 0.98)
        ctx.fill()
        line(ctx, [(90, 748), (990, 748)], GOLD, 5, a=0.7)

        text(ctx, "HAGUE COURT", 540, 830, 58, GOLD, font=CAPTION_FONT, bold=False)
        rrect(ctx, 320, 875, 440, 88, 14)
        rgba(ctx, WATER_DARK, 0.95)
        ctx.fill()
        text(ctx, "CANNOT SUSPEND", 540, 935, 44, WHITE, font=CAPTION_FONT, bold=False)

        ctx.rectangle(-80, GROUND_Y, W + 160, H - GROUND_Y)
        rgba(ctx, PAL["panel"], 1.0)
        ctx.fill()


class Ratle(Cued):
    def beats(self, d):
        return {"halt": self.cue("ROKNE", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["halt"], "boom", 0.55)]

    def draw(self, ctx, t, d):
        dam_scene(ctx, t, gates_closed=False, halt=True)
        dam_engineer(ctx, 210, GROUND_Y, 1.06, t, flip=False)
        dam_engineer(ctx, 870, GROUND_Y, 1.06, t, flip=True)


class Reject(Cued):
    def beats(self, d):
        return {"stamp": self.cue("MANA", d * 0.6)}

    def events(self, d):
        return [(self.beats(d)["stamp"], "boom", 0.7)]

    def draw(self, ctx, t, d):
        ctx.rectangle(-80, 0, W + 160, GROUND_Y)
        rgba(ctx, hexc("#0D151C"), 1.0)
        ctx.fill()
        ctx.rectangle(-80, GROUND_Y, W + 160, H - GROUND_Y)
        rgba(ctx, PAL["panel"], 1.0)
        ctx.fill()

        # Indian diplomat on the left rejecting the Hague document on the right
        diplomat_india(ctx, 255, GROUND_Y, 1.12, t)

        rrect(ctx, 430, 320, 520, 520, 20)
        rgba(ctx, hexc("#1E293B"), 0.96)
        ctx.fill()
        rrect(ctx, 430, 320, 520, 520, 20)
        rgba(ctx, GOLD, 0.75)
        ctx.set_line_width(4)
        ctx.stroke()
        text(ctx, "HAGUE ORDER", 690, 410, 48, GOLD, font=CAPTION_FONT, bold=False)
        for ly in (480, 535, 590):
            line(ctx, [(485, ly), (895, ly)], WATER, 5, a=0.35)

        u = ease_out_back(clamp((t - 0.25) / 0.4))
        if u > 0.01:
            ctx.save()
            ctx.translate(690, 690)
            ctx.rotate(-0.14)
            ctx.scale(u, u)
            rrect(ctx, -210, -64, 420, 128, 16)
            rgba(ctx, RED, 0.96)
            ctx.fill()
            text(ctx, "INDIA REJECTED", 0, 20, 52, WHITE, font=CAPTION_FONT, bold=False)
            ctx.restore()


class Closed(Cued):
    def beats(self, d):
        return {"end": self.cue("BAND", d * 0.5)}

    def events(self, d):
        return [(0.1, "thud", 0.6)]

    def draw(self, ctx, t, d):
        dam_scene(ctx, t, gates_closed=True)
        crpf_guard(ctx, 200, GROUND_Y, 1.04, t, flip=False)
        crpf_guard(ctx, 880, GROUND_Y, 1.04, t, flip=True)
        glow(ctx, 540, 440, 260, RED, 0.35 + 0.1 * math.sin(t * 4))
        rrect(ctx, 290, 380, 500, 115, 18)
        rgba(ctx, RED, 0.94)
        ctx.fill()
        text(ctx, "TREATY SUSPENDED", 540, 456, 52, WHITE, font=CAPTION_FONT, bold=False)


SCENE_CLASSES = {"hook": Hook, "hague": Hague, "ratle": Ratle, "reject": Reject, "closed": Closed}

UPLOAD = {
    "titles": [
        "Bharat Ne Videshi Court Ka Faisla Thukraya... Pakistan Ka Paani Band! #shorts",
        "Indus Waters Treaty: Hague Court Ke Aadesh Ko India Ne Kyun Reject Kiya? #shorts",
        "Ratle Dam Aur Sindhu Jal Samjhauta: Bharat Ka Bada Faisla #shorts",
    ],
    "thumb_text": "TREATY SUSPENDED",
    "queries": [
        "indus waters treaty suspended india",
        "hague court indus waters treaty ratle dam",
        "india rejects hague court verdict",
    ],
    "description": (
        "April 2025 mein Pahalgam aatanki hamle ke baad Bharat ne 1960 ka Indus Waters Treaty (Sindhu Jal Samjhauta) "
        "suspend kar diya. 31 Aug 2026 ko Hague Court of Arbitration ne kaha ki Bharat samjhauta nahi rok sakta aur "
        "Chenab nadi par Ratle dam ke kaam par rok lagayi - lekin Bharat ne is tribunal ko hi avaidh batakar faisla "
        "thukra diya.\n\n"
        "Sources:\n"
        "- The Hindu / Al Jazeera (Aug-Sep 2026)\n"
        "- The Bar Bulletin (Sep 2026)\n\n"
        "#Shorts #IndusWatersTreaty #India #Geopolitics #RealityShift"
    ),
    "tags": [
        "indus waters treaty", "sindhu jal samjhauta", "hague court india", "ratle dam chenab",
        "india pakistan water", "reality shift", "geopolitics shorts",
    ],
    "hashtags": ["#Shorts", "#IndusWatersTreaty", "#RealityShift"],
    "pinned_comment": (
        "Aapka kya manna hai — Bharat ko international court ka aadesh maanna chahiye tha, ya apni suraksha ke liye "
        "Sindhu Jal Samjhauta roke rakhna bilkul sahi hai? Comments mein likhein!"
    ),
}


def thumbnail(ctx):
    dam_scene(ctx, 0.5, gates_closed=True)
    leader_modi(ctx, 250, GROUND_Y, 1.15, 0.5, mood="stern", flip=False)
    pak_official(ctx, 830, GROUND_Y, 1.12, 0.5, flip=True)
    text(ctx, "PAANI BAND!", 540, 210, 124, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "HAGUE COURT REJECTED", 540, 340, 82, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "REALITY SHIFT", 540, 1800, 40, PAL["ui"], a=0.85)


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
    story = importlib.import_module("shorts.indus_treaty")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    total = sum(s["dur"] for s in engine.SCENES)
    write_alignment(final)
    upload_kit.build(story, final, total)
    if total > MAX_SECONDS:
        raise SystemExit(f"[length] {total:.1f}s is over the {MAX_SECONDS:.0f}s lock")


if __name__ == "__main__":
    main()
