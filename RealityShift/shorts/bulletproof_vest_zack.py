"""Reality Shift Short (Zack D. Films Cutaway Style) - "Bulletproof Vest Goli Ko Kaise Rokta Hai?" (~21 s, 5 scenes / 10 shots).

Clean studio cross-section aesthetic:
  - Soft studio dark-slate gradient backdrop with crisp spotlight & subtle grid.
  - Extreme macro cross-section cutaway of a ceramic strike plate + multi-layer woven Kevlar aramid fibers.
  - Slow-motion spinning copper bullet mushrooming on impact, expanding concentric force rings,
    and a clean translucent ribcage X-ray showing safe blunt-force spread.

Facts (see SOURCES):
  - Modern ballistic vests layer a hard ceramic strike plate (blunts/shatters projectile tip) over tightly woven
    aramid (Kevlar) fibers.
  - The fibers catch the spinning slug like a high-tensile net and spread kinetic energy over a wider area,
    stopping penetration while leaving blunt impact energy absorbed across the chest.

Usage:
  python make.py bulletproof_vest_zack --check | --preview | --kiki-export
  python make.py bulletproof_vest_zack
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
from core.figures import camera, flash, form, mix, soft, vgrad
from shorts.chabahar import Cued

TOPIC = "BULLETPROOF VEST KEVLAR CERAMIC PLATE HOW IT STOPS A BULLET CUTAWAY"
OUTPUTS = {"edge": "bulletproof_vest_zack_short.mp4", "files": "bulletproof_vest_zack_short.mp4"}
LEGO = {"header": "clean", "caption": "chip", "transition": "scan", "palette": "glacier", "ending": "poll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 112
MUSIC_STYLE = "pulse"
MUSIC_VOLUME = 0.16
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 27.0

CYAN = hexc("#5CE8FF")
GOLD = hexc("#FFD24C")
KEVLAR = hexc("#E8B838")
KEVLAR_D = hexc("#8E6408")
COPPER = hexc("#E88648")
COPPER_L = hexc("#FFC488")
COPPER_D = hexc("#7A3210")
RED = hexc("#FF4A4A")
GREEN = hexc("#46F08A")
CERAMIC = hexc("#D8E2EC")
CERAMIC_D = hexc("#6E7E90")

SOURCES = [
    "Kevlar / Ballistic vest (Wikipedia): aramid fibers woven tightly to deform bullets and spread kinetic energy across a wide area - "
    "https://en.wikipedia.org/wiki/Bulletproof_vest",
    "Ceramic armor plate (Wikipedia): hard strike face blunts and shatters incoming projectile tips before backing layers catch fragments - "
    "https://en.wikipedia.org/wiki/Ceramic_plate",
]

SPEC = [
    {"key": "goli", "accent": COPPER_L, "text": "",
     "visual": "Frame 0: slow-mo spinning copper bullet rushing into a glossy 3D-feel cutaway of ceramic + Kevlar layers",
     "vo": [("hook", [("बुलेटप्रूफ जैकेट,", "BULLETPROOF JACKET,"), ("गोली को आखिर", "GOLI KO AAKHIR"),
                      ("कैसे रोक लेता है।", "KAISE ROK LETA HAI.")])]},
    {"key": "plate", "accent": CYAN, "text": "",
     "visual": "Extreme macro side cross-section: bullet strikes the hard ceramic strike plate, sparks fly, copper tip shatters flat",
     "vo": [("tell", [("गोली लगते ही,", "GOLI LAGTE HI,"), ("बाहर की सिरेमिक प्लेट", "BAAHAR KI CERAMIC PLATE"),
                      ("उसकी नोक तोड़ देती है।", "USKI NOK TOD DETI HAI.")])]},
    {"key": "taar", "accent": GOLD, "text": "",
     "visual": "Zoomed-in woven golden Kevlar fiber web stretches like a trampoline net, trapping the spinning flattened slug",
     "vo": [("build", [("फिर अंदर के केव्लर धागे,", "PHIR ANDAR KE KEVLAR DHAAGE,"),
                       ("मकड़ी के जाले की तरह", "MAKDI KE JAALE KI TARAH"),
                       ("फैल जाते हैं।", "FAIL JAATE HAIN.")])]},
    {"key": "taakat", "accent": RED, "text": "",
     "visual": "Glowing X-ray chest force map: red point impact explodes outward into concentric amber and cyan energy rings",
     "vo": [("punch", [("ये पूरी ताकत को", "YE POORI TAAKAT KO"), ("एक जगह से हटाकर,", "EK JAGAH SE HATAAKAR,"),
                       ("पूरे सीने में बांट देते हैं।", "POORE SEENE MEIN BAANT DETE HAIN.")])]},
    {"key": "jaan", "accent": GREEN, "text": "",
     "visual": "Safe glowing green ribcage X-ray behind the vest; flattened mushroomed bullet trapped inside layers; loop",
     "vo": [("punch", [("गोली चपटी होकर", "GOLI CHAPTI HOKAR"), ("रुक जाती है,", "RUK JAATI HAI,"),
                       ("और इंसान की जान", "AUR INSAAN KI JAAN"), ("बच जाती है।", "BACH JAATI HAI.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "BULLETPROOF": CYAN, "JACKET": CYAN, "GOLI": COPPER_L, "KAISE": GOLD, "CERAMIC": CYAN, "PLATE": CYAN,
    "NOK": RED, "TOD": RED, "KEVLAR": GOLD, "DHAAGE": GOLD, "JAALE": GOLD, "TAAKAT": RED,
    "SEENE": CYAN, "CHAPTI": GOLD, "RUK": GREEN, "JAAN": GREEN, "BACH": GREEN,
}


# ============================================================ Zack D. Films studio helpers

def line(ctx, pts, col, w, a=1.0):
    if len(pts) < 2:
        return
    ctx.new_path()
    ctx.move_to(*pts[0])
    for px, py in pts[1:]:
        ctx.line_to(px, py)
    ctx.set_source_rgba(col[0], col[1], col[2], a)
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


def studio_bg(ctx, t, accent=CYAN):
    """Clean, high-contrast Zack D. Films studio backdrop with subtle lab grid & spotlight."""
    vgrad(ctx, [(0, "#0A101A"), (0.45, "#152132"), (0.78, "#0F1724"), (1, "#06090F")], 0, H)
    soft(ctx, 540, 820, 490, 440, accent, 0.14 + 0.03 * math.sin(t * 2.5))
    ctx.set_source_rgba(0.65, 0.85, 1.0, 0.045)
    ctx.set_line_width(1.6)
    for x in range(60, W, 120):
        ctx.move_to(x, 0)
        ctx.line_to(x, H)
        ctx.stroke()
    for y in range(80, H, 120):
        ctx.move_to(0, y)
        ctx.line_to(W, y)
        ctx.stroke()


def bullet(ctx, x, y, s=1.0, flatten=0.0, t=0.0):
    """Side-view copper-jacketed bullet moving left->right; flatten=0..1 mushrooms the nose."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Soft motion blur streak behind tail
    for k in range(4):
        soft(ctx, -110 - k * 48, 0, 56 + k * 24, 18 * (1 - 0.14 * k), COPPER_L, 0.24 * (1 - k * 0.22))
    mush = 34 * flatten
    nose_x = lerp(92, 34, flatten)
    # Copper casing body
    body = [(-92, -32), (10, -32), (nose_x * 0.72, -30 - mush * 0.45), (nose_x, -12 - mush * 0.72),
            (nose_x + 4 * (1 - flatten), 0), (nose_x, 12 + mush * 0.72), (nose_x * 0.72, 30 + mush * 0.45),
            (10, 32), (-92, 32)]
    form(ctx, body, COPPER_L, COPPER_D, (-80, -34), (nose_x, 34),
         blobs=[(-20, -14, 58, 10, (1, 1, 0.92), 0.55)], k=0.14, w=2.2)
    # Subtle spinning rifling highlight lines
    off = (t * 80) % 24 - 12
    line(ctx, [(-78, off), (6, off)], COPPER_L, 3.0, 0.35)
    ctx.restore()


def armor_cutaway(ctx, cx, cy, indent=0.0, shatter=0.0, t=0.0):
    """Cross-section vertical slab: ceramic strike plate (front left) + 4 woven Kevlar layers (right)."""
    h_half = 330
    # Outer ceramic strike plate (left face)
    c_x = cx - 96
    c_pts = [(c_x - 28, cy - h_half), (c_x + 28, cy - h_half), (c_x + 28 + indent * 0.55, cy),
             (c_x + 28, cy + h_half), (c_x - 28, cy + h_half), (c_x - 28 + indent * 0.35, cy)]
    form(ctx, c_pts, CERAMIC, CERAMIC_D, (c_x - 30, cy - h_half), (c_x + 30, cy + h_half), k=0.06, w=2.4)
    if shatter > 0:
        # Crisp fracture cracks + flying white ceramic chips
        for ang, ln in ((-0.7, 92), (0.55, 86), (-0.25, 110), (0.18, 95), (1.1, 70), (-1.15, 76)):
            line(ctx, [(c_x + 2, cy), (c_x + 2 + math.cos(ang) * ln * shatter, cy + math.sin(ang) * ln * shatter)],
                 hexc("#FFFFFF"), 3.2, 0.85 * shatter)
        for k in range(8):
            ang = k * 0.8 + 0.3
            dist = 40 + 180 * shatter
            sx = c_x - 30 - abs(math.cos(ang)) * dist
            sy = cy + math.sin(ang) * dist
            form(ctx, [(sx - 10, sy - 6), (sx + 10, sy - 10), (sx + 6, sy + 10), (sx - 8, sy + 8)],
                 CERAMIC, CERAMIC_D, (sx - 10, sy - 10), (sx + 10, sy + 10), k=0.05, w=1.0)
    # 4 golden Kevlar aramid layers stretching dynamically on impact
    for k in range(4):
        lx = cx - 22 + k * 46
        bend = indent * (1.0 - k * 0.16)
        pts = [(lx - 14, cy - h_half), (lx + 14, cy - h_half)]
        for j in range(1, 12):
            v = j / 12
            yy = lerp(cy - h_half, cy + h_half, v)
            pull = bend * math.exp(-((yy - cy) / 145) ** 2)
            pts.append((lx + 14 + pull, yy))
        pts.extend([(lx + 14, cy + h_half), (lx - 14, cy + h_half)])
        for j in range(11, 0, -1):
            v = j / 12
            yy = lerp(cy - h_half, cy + h_half, v)
            pull = bend * math.exp(-((yy - cy) / 145) ** 2)
            pts.append((lx - 14 + pull, yy))
        form(ctx, pts, GOLD if k % 2 == 0 else KEVLAR, KEVLAR_D, (lx - 16, cy), (lx + 16 + bend, cy), k=0.08, w=1.8)


def kevlar_web(ctx, cx, cy, stretch=0.0, t=0.0):
    """Macro front-view tightly woven Kevlar net stretching under central bullet impact."""
    size = 330
    step = 48
    for i in range(-6, 7):
        off = i * step
        # Horizontal woven strands
        pts_h = []
        for j in range(-10, 11):
            x = cx + j * (size / 10)
            y = cy + off
            d = math.hypot(x - cx, y - cy)
            push = stretch * 44 * math.exp(-(d / 160) ** 2)
            y_def = y + (y - cy) * 0.22 * stretch * math.exp(-(d / 190) ** 2)
            pts_h.append((x, y_def + 4 * math.sin(j * 0.9 + i)))
        line(ctx, pts_h, GOLD if i % 2 == 0 else KEVLAR, 14, 0.92)
        # Vertical woven strands
        pts_v = []
        for j in range(-10, 11):
            x = cx + off
            y = cy + j * (size / 10)
            d = math.hypot(x - cx, y - cy)
            x_def = x + (x - cx) * 0.22 * stretch * math.exp(-(d / 190) ** 2)
            pts_v.append((x_def + 4 * math.sin(j * 0.9 + i), y))
        line(ctx, pts_v, KEVLAR if i % 2 == 0 else GOLD, 14, 0.88)
    # Impact glowing center
    soft(ctx, cx, cy, 70 + 130 * stretch, 70 + 130 * stretch, RED, 0.45 * stretch)
    soft(ctx, cx, cy, 42 + 60 * stretch, 42 + 60 * stretch, GOLD, 0.65 * stretch)


def ribcage_xray(ctx, cx, cy, s=1.0, safe_glow=0.0):
    """Clean glowing X-ray ribcage behind vest (Zack D. Films medical cutaway signature)."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    col = mix(CYAN, GREEN, safe_glow)
    soft(ctx, 0, 0, 260, 310, col, 0.16 + 0.14 * safe_glow)
    # Spine column
    line(ctx, [(0, -250), (0, 240)], col, 22, 0.72)
    # Symmetric rib pairs
    for k in range(6):
        ry = -170 + k * 66
        rw = 165 + 22 * math.sin(k * 0.55)
        for side in (-1, 1):
            ctx.new_path()
            ctx.move_to(0, ry)
            ctx.curve_to(side * rw * 0.85, ry - 26, side * rw, ry + 18, side * rw * 0.55, ry + 48)
            ctx.set_source_rgba(col[0], col[1], col[2], 0.78)
            ctx.set_line_width(18)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
    ctx.restore()


# ============================================================ 5 Scenes

class Goli(Cued):
    def beats(self, d):
        return {"hit": max(1.0, self.cue("ROK", d * 0.58) - 0.1)}

    def events(self, d):
        return [(0.08, "whoosh"), (self.beats(d)["hit"], "boom")]

    def draw(self, ctx, t, d):
        hit = self.beats(d)["hit"]
        u = clamp(t / max(0.5, d))
        ctx.save()
        camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 540, 820)
        studio_bg(ctx, t, accent=CYAN)
        ind = ease_out_back(clamp((t - hit) / 0.35)) if t >= hit else 0.0
        sh = clamp((t - hit) / 0.35) if t >= hit else 0.0
        armor_cutaway(ctx, 640, 820, indent=110 * ind, shatter=sh, t=t)
        bx = lerp(180, 505, ease_in_out(clamp(t / hit))) if t < hit else 505 + 32 * ind
        bullet(ctx, bx, 820, s=1.35, flatten=sh * 0.65, t=t)
        if t >= hit:
            soft(ctx, 520, 820, 140 * ind, 140 * ind, COPPER_L, 0.72 * (1 - sh * 0.4))
        ctx.restore()
        flash(ctx, t, hit, (1, 0.9, 0.65), 0.48, 0.22)


class Plate(Cued):
    def beats(self, d):
        return {"c": max(0.9, self.cue("TOD", d * 0.5) - 0.1)}

    def events(self, d):
        return [(0.08, "boom"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(0.5, d))
        ctx.save()
        camera(ctx, lerp(1.18, 1.32, ease_in_out(u)), 540, 820)
        studio_bg(ctx, t, accent=GOLD)
        sh = clamp(0.15 + u * 0.95)
        armor_cutaway(ctx, 620, 820, indent=95 * sh, shatter=sh, t=t)
        bullet(ctx, 495 + 38 * sh, 820, s=1.42, flatten=sh * 0.92, t=t)
        soft(ctx, 515, 820, 160 * sh, 160 * sh, GOLD, 0.55 * (1 - 0.4 * u))
        ctx.restore()


class Taar(Cued):
    def beats(self, d):
        return {"b": max(0.9, self.cue("FAIL", d * 0.5) - 0.1)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(0.5, d))
        ctx.save()
        camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 540, 820)
        studio_bg(ctx, t, accent=GOLD)
        kevlar_web(ctx, 540, 820, stretch=ease_in_out(u), t=t)
        # Flattened copper core pressed into web center
        circle(ctx, 540, 820, lerp(36, 62, u), COPPER)
        soft(ctx, 540, 820, 56, 56, COPPER_L, 0.55)
        ctx.restore()


class Taakat(Cued):
    def beats(self, d):
        return {"b": max(0.9, self.cue("BAANT", d * 0.5) - 0.1)}

    def events(self, d):
        return [(0.08, "whoosh"), (self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(0.5, d))
        ctx.save()
        camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 820)
        studio_bg(ctx, t, accent=CYAN)
        ribcage_xray(ctx, 540, 820, s=1.18, safe_glow=0.0)
        # Concentric expanding kinetic energy force rings spreading away from center
        for k in range(5):
            r = 40 + ((u * 420 + k * 90) % 440)
            a = max(0.0, 1.0 - r / 460)
            col = RED if r < 140 else (GOLD if r < 270 else CYAN)
            ctx.new_path()
            ctx.arc(540, 820, r, 0, math.tau)
            ctx.set_source_rgba(col[0], col[1], col[2], 0.78 * a)
            ctx.set_line_width(10 * a + 3)
            ctx.stroke()
        soft(ctx, 540, 820, 48, 48, RED, 0.85 * (1 - 0.5 * u))
        ctx.restore()


class Jaan(Cued):
    def beats(self, d):
        return {"b": max(0.8, self.cue("BACH", d * 0.45) - 0.1)}

    def events(self, d):
        return [(0.1, "shimmer"), (self.beats(d)["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        u = clamp(t / max(0.5, d))
        safe = clamp((t - b + 0.3) / 0.5) if t >= b - 0.3 else 0.25
        ctx.save()
        camera(ctx, lerp(1.08, 1.0, ease_in_out(u)), 540, 820)
        studio_bg(ctx, t, accent=GREEN)
        ribcage_xray(ctx, 640, 820, s=1.08, safe_glow=safe)
        armor_cutaway(ctx, 510, 820, indent=120, shatter=1.0, t=t)
        bullet(ctx, 415, 820, s=1.22, flatten=1.0, t=t)
        ctx.restore()
        if t > d - 0.28:
            ctx.push_group()
            Goli().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.28)) / 0.28))


SCENE_CLASSES = {"goli": Goli, "plate": Plate, "taar": Taar, "taakat": Taakat, "jaan": Jaan}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]}
           for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "Bulletproof Vest Goli Ko Kaise Rokta Hai? X-Ray Cutaway #shorts",
        "Kevlar Aur Ceramic Plate Ka Asli Jaadu! #shorts",
        "Goli Seene Tak Kyun Nahi Pahunchti? #shorts",
    ],
    "title": "Bulletproof Vest Goli Ko Kaise Rokta Hai? X-Ray Cutaway #shorts",
    "thumb_text": "GOLI KAISE RUKTI HAI?",
    "queries": ["bulletproof vest kaise kaam karta hai", "kevlar cutaway", "how bulletproof vest stops bullet"],
    "description": (
        "Bulletproof jacket goli ko kaise rokta hai? Is macro X-ray cutaway mein dekho:\n"
        "1) Bahar ki ceramic plate goli ki nok tod deti hai.\n"
        "2) Andar ke Kevlar dhaage makdi ke jaale ki tarah fail jaate hain.\n"
        "3) Kinetic energy ek point se poore seene mein baant di jaati hai — isliye goli chapti hokar ruk jaati hai!\n\n"
        "Sources: Wikipedia (Bulletproof vest, Ceramic plate).\n\n"
        "#Shorts #BulletproofVest #Science #RealityShift"
    ),
    "tags": ["bulletproof vest", "kevlar", "ceramic plate", "science cutaway", "zack d films style",
             "how it works", "reality shift", "shorts"],
    "hashtags": ["#Shorts", "#BulletproofVest", "#Science"],
    "pinned_comment": "Goli rokne mein zyada bada role kiska hai: CERAMIC PLATE (nok todne wali) ya KEVLAR JAAL (taakat baantne wala)? Ek chuno!",
}


def thumbnail(ctx):
    studio_bg(ctx, 0.4, accent=GOLD)
    armor_cutaway(ctx, 640, 960, indent=120, shatter=0.9, t=0.4)
    bullet(ctx, 410, 960, s=1.65, flatten=0.72, t=0.4)
    soft(ctx, 480, 960, 190, 190, COPPER_L, 0.65)
    g = cairo.LinearGradient(0, 0, 0, 520)
    g.add_color_stop_rgba(0, 0.03, 0.05, 0.10, 0.96)
    g.add_color_stop_rgba(0.7, 0.03, 0.05, 0.10, 0.72)
    g.add_color_stop_rgba(1, 0.03, 0.05, 0.10, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 520)
    ctx.fill()
    text(ctx, "GOLI KAISE", 540, 210, 146, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=22)
    text(ctx, "RUKTI HAI?", 540, 385, 152, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=24)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=0.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.bulletproof_vest_zack")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
