"""Reality Shift Short - "S-400 ne 300 km door gira diya... ab desi Kusha" (~22s, 5 scenes, ego-roast format).

Also holds the shared December rigs (scroller in a quilt, jawan, S-400 launcher) that the 12-13 Dec Shorts import.

Usage:
  python make.py kusha_sudarshan_chakra --kiki-export
  python make.py kusha_sudarshan_chakra --check
  python make.py kusha_sudarshan_chakra --preview
  python make.py kusha_sudarshan_chakra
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
from shorts.kusha_range import draw_cruise_missile, draw_kusha_launcher

TOPIC = "PROJECT KUSHA AFTER S-400 OPERATION SINDOOR 300 KM"
OUTPUTS = {"edge": "kusha_sudarshan_chakra_short.mp4", "files": "kusha_sudarshan_chakra_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "scan", "palette": "khaki", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 110
MUSIC_STYLE = "march"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["khaki"]
HI = PAL["hi"]
RED = PAL["alert"]
SAFFRON = hexc("#FF9933")
GREEN = hexc("#3DDC84")
INDIA_GREEN = hexc("#138808")
SKY = hexc("#3FD1FF")
GOLD = hexc("#FFD700")
FIRE = hexc("#FF7A1A")
WHITE = (1.0, 1.0, 1.0)
SKIN = hexc("#C98B5E")
OLIVE = hexc("#55623A")

SOURCES = [
    "IAF Chief Air Chief Marshal A.P. Singh (9 Aug 2025): S-400 shot down Pakistani aircraft in Operation Sindoor, "
    "longest kill at about 300 km.",
    "DRDO Project Kusha (long-range surface-to-air missile, approved 2022): planned M1/M2/M3 interceptors for about "
    "150/250/350 km; induction targeted around 2028-29 (plan, not yet in service).",
    "S-400 Triumf: Russian system, India ordered 5 squadrons in 2018; longest-range 40N6 missile ~400 km.",
]

SPEC = [
    {
        "key": "sindoor",
        "accent": RED,
        "text": "300 KM",
        "visual": "Night desert: S-400 launcher fires, missile arcs to a far enemy plane that bursts on GIRAYA",
        "vo": [("hook", [
            ("ऑपरेशन सिंदूर में,", "OPERATION SINDOOR MEIN,"),
            ("एस चार सौ ने", "S-400 NE"),
            ("तीन सौ किलोमीटर दूर", "300 KILOMETER DOOR"),
            ("विमान गिराया।", "VIMAAN GIRAYA."),
        ])],
    },
    {
        "key": "razai",
        "accent": SAFFRON,
        "text": "RAZAI VS KUSHA",
        "visual": "Split: scroller in a quilt (left) vs DRDO bay where the Kusha launcher rises (right)",
        "vo": [("build", [
            ("तुम रजाई में बैठे रहो,", "TUM RAZAI MEIN BAITHE RAHO,"),
            ("पर भारत अपना कवच", "PAR BHARAT APNA KAVACH"),
            ("कुशा बना रहा है।", "KUSHA BANA RAHA HAI."),
        ])],
    },
    {
        "key": "range",
        "accent": SKY,
        "text": "350 KM",
        "visual": "Radar map: three shield rings grow, Kusha interceptor kills an incoming cruise missile on VAAR",
        "vo": [("tell", [
            ("इसकी मिसाइलें,", "ISKI MISSILEIN,"),
            ("साढ़े तीन सौ किलोमीटर", "350 KILOMETER"),
            ("दूर तक वार करेंगी।", "DOOR TAK VAAR KARENGI."),
        ])],
    },
    {
        "key": "desi",
        "accent": GOLD,
        "text": "S-400 VS KUSHA",
        "visual": "Side by side: grey S-400 launcher and saffron-lit Kusha launcher, jawan salutes Kusha on DESI",
        "vo": [("punch", [
            ("रेंज लगभग", "RANGE LAGBHAG"),
            ("एस चार सौ जैसी होगी,", "S-400 JAISI HOGI,"),
            ("और ये पूरी तरह", "AUR YE POORI TARAH"),
            ("देसी होगा।", "DESI HOGA."),
        ])],
    },
    {
        "key": "debate",
        "accent": GREEN,
        "text": "RUSSI YA DESI",
        "visual": "Close-up: scroller sits up in shock, phone shows S-400 vs Kusha, comment bubbles pop",
        "vo": [("cta", [
            ("अब शर्म बची है", "AB SHARAM BACHI HAI"),
            ("तो बताओ,", "TO BATAO,"),
            ("रूसी या देसी।", "RUSSI YA DESI."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "SINDOOR": RED, "S-400": SKY, "300": GOLD, "GIRAYA": RED, "RAZAI": SAFFRON, "KAVACH": GOLD,
    "KUSHA": SAFFRON, "350": GOLD, "VAAR": RED, "DESI": GREEN, "SHARAM": RED, "RUSSI": SKY,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ shared rigs (imported by other Dec Shorts)

def night_sky(ctx, t, top="#070B18", mid="#16243F", low="#3A2A3A", horizon=860, stars=60):
    g = cairo.LinearGradient(0, 0, 0, horizon)
    for at, c in ((0.0, top), (0.6, mid), (1.0, low)):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, horizon + 160)
    ctx.fill()
    for i in range(stars):
        x, y = rnd(i, 1.3) * W, 150 + rnd(i, 2.7) * (horizon - 260)
        circle(ctx, x, y, 1.5 + 1.5 * rnd(i, 4.1), WHITE, 0.35 + 0.4 * abs(math.sin(t * 1.5 + i)))


def desert_ground(ctx, t, horizon=860):
    for col, y0, amp in (("#3B2A22", horizon, 28), ("#4E3627", horizon + 110, 22), ("#2A1D17", horizon + 230, 16)):
        ctx.set_source_rgb(*hexc(col))
        ctx.move_to(-80, y0)
        for x in range(-80, W + 181, 60):
            ctx.line_to(x, y0 + amp * math.sin(x * 0.006 + y0))
        ctx.line_to(W + 160, H + 80)
        ctx.line_to(-80, H + 80)
        ctx.close_path()
        ctx.fill()


def scroller(ctx, x, y, s, t, pose="scroll", glow_a=1.0):
    """Young guy wrapped in a quilt with a glowing phone. pose: scroll | shock | think | sleep."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # quilt body (seated lump)
    ctx.move_to(-170, 0)
    ctx.curve_to(-190, -170, -120, -300, 0, -300)
    ctx.curve_to(120, -300, 190, -170, 170, 0)
    ctx.close_path()
    g = cairo.LinearGradient(0, -300, 0, 0)
    g.add_color_stop_rgb(0, *hexc("#B23A48"))
    g.add_color_stop_rgb(1, *hexc("#6D1F2B"))
    ctx.set_source(g)
    ctx.fill()
    for k in range(4):  # quilt stitching
        yy = -60 - k * 60
        line(ctx, [(-150 + k * 12, yy), (150 - k * 12, yy)], hexc("#E0A458"), 3, 0.5)
    bob = 3 * math.sin(t * 2.2)
    hy = -330 + bob
    # head
    circle(ctx, 0, hy, 62, SKIN)
    ctx.move_to(-66, hy - 6)
    ctx.curve_to(-70, hy - 90, 70, hy - 95, 66, hy - 10)
    ctx.curve_to(40, hy - 40, -30, hy - 50, -66, hy - 6)
    rgba(ctx, hexc("#1B1210"))
    ctx.fill()
    for k in range(5):  # messy hair spikes
        ax = -50 + k * 25
        ctx.move_to(ax - 10, hy - 55)
        ctx.line_to(ax + 4, hy - 88 - 8 * rnd(k, 3.3))
        ctx.line_to(ax + 14, hy - 55)
        ctx.close_path()
        ctx.fill()
    # quilt hood around the head
    ctx.set_line_width(26)
    rgba(ctx, hexc("#8E2C3A"))
    ctx.arc(0, hy + 8, 78, math.pi * 0.05, math.pi * 0.95)
    ctx.stroke()
    eye_y = hy + 2
    if pose == "shock":
        for ex in (-24, 24):
            circle(ctx, ex, eye_y, 15, WHITE)
            circle(ctx, ex, eye_y, 7, hexc("#111111"))
        line(ctx, [(-40, eye_y - 30), (-12, eye_y - 36)], hexc("#1B1210"), 6)
        line(ctx, [(12, eye_y - 36), (40, eye_y - 30)], hexc("#1B1210"), 6)
        ctx.save()
        ctx.translate(0, hy + 36)
        ctx.scale(1.0, 1.3)
        circle(ctx, 0, 0, 12, hexc("#4A1418"))
        ctx.restore()
    elif pose == "sleep":
        for ex in (-24, 24):
            line(ctx, [(ex - 12, eye_y), (ex + 12, eye_y)], hexc("#111111"), 4)
        for k in range(3):
            zz = (t * 0.8 + k / 3) % 1
            text(ctx, "Z", 80 + 40 * zz, hy - 60 - 90 * zz, 30 + 14 * k, WHITE, a=1 - zz)
    else:  # scroll / think: half-lidded eyes looking down at the phone
        for ex in (-24, 24):
            circle(ctx, ex, eye_y + 4, 10, WHITE)
            circle(ctx, ex, eye_y + 8, 5, hexc("#111111"))
            ctx.rectangle(ex - 12, eye_y - 9, 24, 10)
            rgba(ctx, SKIN)
            ctx.fill()
        line(ctx, [(-14, hy + 34), (14, hy + 32)], hexc("#5A2A22"), 4)
    # phone + hands
    if pose != "sleep":
        px, py = (0, -180) if pose != "think" else (30, -170)
        glow(ctx, px, py - 60, 190, SKY, 0.30 * glow_a)
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(-0.12 if pose != "shock" else 0.25 * math.sin(t * 20))
        rrect(ctx, -38, -66, 76, 128, 12)
        rgba(ctx, hexc("#0D0F14"))
        ctx.fill()
        rrect(ctx, -32, -58, 64, 110, 8)
        rgba(ctx, SKY, 0.85 * glow_a)
        ctx.fill()
        sc = (t * 90) % 40
        for k in range(4):  # feed scrolling on the screen
            rrect(ctx, -26, -52 + ((k * 28 - sc) % 100), 52, 20, 4)
            rgba(ctx, WHITE, 0.55)
            ctx.fill()
        ctx.restore()
        for hx in (-48, 48):
            circle(ctx, px + hx, py + 20, 20, SKIN)
    if pose == "think":
        circle(ctx, -70, hy + 60, 22, SKIN)
    ctx.restore()


def jawan(ctx, x, y, s, t, pose="stand", kit="army", flip=False):
    """Soldier/sailor/engineer, 7-head body. pose: stand | salute | point | cheer | work | binocs | panic.
    kit: army (olive, beret) | navy (whites, cap) | hal (blue overalls, hard hat) | enemy (grey, steel helmet)."""
    cloth = {"army": OLIVE, "navy": hexc("#F2F4F7"), "hal": hexc("#2F5D8C"), "enemy": hexc("#5E6A78")}[kit]
    trim = {"army": hexc("#3C4628"), "navy": hexc("#1F3A68"), "hal": hexc("#1D3B5C"), "enemy": hexc("#39424D")}[kit]
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    breathe = 2 * math.sin(t * 2.4)
    # legs + boots
    for side in (-1, 1):
        rrect(ctx, side * 16 - 13, -175, 26, 165, 9)
        rgba(ctx, shade(cloth, 0.85))
        ctx.fill()
        rrect(ctx, side * 16 - 16, -16, 36, 18, 6)
        rgba(ctx, hexc("#15120F"))
        ctx.fill()
    # torso
    rrect(ctx, -46, -338 + breathe, 92, 175, 22)
    rgba(ctx, cloth)
    ctx.fill()
    rrect(ctx, -46, -190 + breathe, 92, 14, 4)  # belt
    rgba(ctx, trim)
    ctx.fill()
    if kit == "navy":
        ctx.move_to(-30, -338 + breathe)
        ctx.line_to(0, -290 + breathe)
        ctx.line_to(30, -338 + breathe)
        ctx.close_path()
        rgba(ctx, trim)
        ctx.fill()
    else:
        for px in (-24, 24):
            rrect(ctx, px - 13, -300 + breathe, 26, 22, 4)
            rgba(ctx, trim)
            ctx.fill()
    # head
    hy = -380 + breathe
    rrect(ctx, -12, -350 + breathe, 24, 20, 6)
    rgba(ctx, SKIN)
    ctx.fill()
    circle(ctx, 0, hy, 36, SKIN)
    for ex in (-13, 13):
        circle(ctx, ex, hy - 2, 4.5, hexc("#141414"))
    line(ctx, [(-14, hy + 15), (14, hy + 15)], hexc("#3A2216"), 4)  # moustache
    if kit == "army":
        ctx.save()
        ctx.translate(4, hy - 26)
        ctx.scale(1.25, 0.6)
        circle(ctx, 0, 0, 36, hexc("#7A1F2B"))
        ctx.restore()
    elif kit == "navy":
        rrect(ctx, -38, hy - 44, 76, 20, 8)
        rgba(ctx, WHITE)
        ctx.fill()
        rrect(ctx, -38, hy - 28, 76, 6, 2)
        rgba(ctx, hexc("#111111"))
        ctx.fill()
    else:
        ctx.arc(0, hy - 14, 40, math.pi, 0)
        ctx.close_path()
        rgba(ctx, hexc("#F2C230") if kit == "hal" else hexc("#3A4450"))
        ctx.fill()
    # arms by pose
    sh_y = -318 + breathe
    def arm(side, ex, ey, hx, hy_):
        line(ctx, [(side * 44, sh_y), (ex, ey), (hx, hy_)], cloth, 22)
        circle(ctx, hx, hy_, 12, SKIN)
    if pose == "salute":
        arm(-1, -60, -230, -58, -150)
        arm(1, 72, -350, 26, hy - 18)
    elif pose == "point":
        arm(-1, -60, -230, -58, -150)
        arm(1, 110, -335, 175, -355 + 6 * math.sin(t * 3))
    elif pose == "cheer":
        up = 10 * math.sin(t * 8)
        arm(-1, -80, -390, -70, -470 + up)
        arm(1, 80, -390, 70, -470 - up)
    elif pose == "work":
        sw = 14 * math.sin(t * 9)
        arm(-1, -40, -250, 30, -230 + sw)
        arm(1, 60, -250, 70, -215 - sw)
        line(ctx, [(70, -215 - sw), (110, -250 - sw)], hexc("#9AA5B1"), 8)
    elif pose == "panic":
        sh = 6 * math.sin(t * 30)
        arm(-1, -80, -380, -40 + sh, hy - 10)
        arm(1, 80, -380, 40 - sh, hy - 10)
    elif pose == "binocs":
        arm(-1, -50, -330, -14, hy + 4)
        arm(1, 50, -330, 14, hy + 4)
        rrect(ctx, -30, hy - 12, 60, 24, 8)
        rgba(ctx, hexc("#151A20"))
        ctx.fill()
    else:
        arm(-1, -58, -230, -56, -150)
        arm(1, 58, -230, 56, -150)
    ctx.restore()


def s400_launcher(ctx, x, y, s, t, elevate=1.0):
    """Russian S-400 TEL: 4 big tubes on a grey truck, tubes stand up with elevate 0..1."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -260, -90, 440, 60, 10)
    rgba(ctx, hexc("#5B6560"))
    ctx.fill()
    rrect(ctx, 180, -150, 110, 120, 12)  # cab
    rgba(ctx, hexc("#4A5450"))
    ctx.fill()
    rrect(ctx, 200, -135, 70, 45, 6)
    rgba(ctx, SKY, 0.6)
    ctx.fill()
    for wx in (-210, -120, -30, 150, 240):
        circle(ctx, wx, -26, 34, hexc("#16181A"))
        circle(ctx, wx, -26, 14, hexc("#8C969C"))
    ctx.save()
    ctx.translate(-150, -96)
    ctx.rotate(-1.15 * elevate)
    for k in range(4):
        rrect(ctx, -30, -34 - k * 32, 300, 28, 10)
        rgba(ctx, hexc("#7C8782") if k % 2 else hexc("#6E7974"))
        ctx.fill()
    ctx.restore()
    ctx.restore()


def missile_trail(ctx, pts, u, c=FIRE, w=10):
    """Missile flying along a polyline; u 0..1. Head points along its flight path."""
    if u <= 0:
        return None
    n = len(pts) - 1
    f = clamp(u) * n
    i = min(int(f), n - 1)
    k = f - i
    hx = lerp(pts[i][0], pts[i + 1][0], k)
    hy = lerp(pts[i][1], pts[i + 1][1], k)
    trail = pts[:i + 1] + [(hx, hy)]
    line(ctx, trail, WHITE, w + 10, 0.18)
    line(ctx, trail, c, w * 0.5, 0.55)
    ang = math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0])
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(ang)
    glow(ctx, -30, 0, 50, FIRE, 0.7)
    rrect(ctx, -40, -8, 70, 16, 8)
    rgba(ctx, hexc("#E8EDF2"))
    ctx.fill()
    ctx.move_to(30, -8)
    ctx.line_to(52, 0)
    ctx.line_to(30, 8)
    ctx.close_path()
    rgba(ctx, RED)
    ctx.fill()
    ctx.restore()
    return hx, hy


def arc_pts(x0, y0, x1, y1, lift, n=24):
    return [(lerp(x0, x1, i / n), lerp(y0, y1, i / n) - lift * math.sin(math.pi * i / n)) for i in range(n + 1)]


def burst(ctx, x, y, u, r=160):
    """Explosion flash that grows then fades, u = seconds since impact."""
    if u < 0:
        return
    k = clamp(u / 0.35)
    fade = math.exp(-u * 2.2)
    glow(ctx, x, y, r * 2.2 * k + 20, FIRE, 0.8 * fade)
    circle(ctx, x, y, r * 0.6 * k + 6, GOLD, 0.9 * fade)
    for i in range(10):
        a = i * math.tau / 10 + rnd(i, 5.1)
        d = r * 1.4 * ease_out_cubic(clamp(u / 0.8))
        circle(ctx, x + d * math.cos(a), y + d * math.sin(a), 8, FIRE, fade)


def enemy_plane(ctx, x, y, s, ang=math.pi):
    """Small dark enemy jet silhouette (side view), nose along ang."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    ctx.move_to(90, 0)
    ctx.line_to(30, -14)
    ctx.line_to(-60, -14)
    ctx.line_to(-90, -50)
    ctx.line_to(-100, -12)
    ctx.line_to(-100, 12)
    ctx.line_to(-60, 14)
    ctx.line_to(30, 14)
    ctx.close_path()
    rgba(ctx, hexc("#2B2F36"))
    ctx.fill()
    ctx.move_to(10, 6)
    ctx.line_to(-40, 60)
    ctx.line_to(-55, 60)
    ctx.line_to(-30, 6)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


def split_divider(ctx, y, c=GOLD):
    line(ctx, [(-80, y), (W + 80, y)], c, 8, 0.9)
    glow(ctx, 540, y, 260, c, 0.25)


def room_bg(ctx, x0, y0, x1, y1):
    """Dark bedroom box: wall, window with moon, bed edge."""
    ctx.save()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.clip()
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *hexc("#1A1530"))
    g.add_color_stop_rgb(1, *hexc("#0C0A16"))
    ctx.set_source(g)
    ctx.paint()
    wx, wy = x0 + (x1 - x0) * 0.62, y0 + 70
    rrect(ctx, wx, wy, 160, 190, 8)
    rgba(ctx, hexc("#24345C"))
    ctx.fill()
    circle(ctx, wx + 110, wy + 55, 26, hexc("#F3E9C6"), 0.9)
    line(ctx, [(wx + 80, wy), (wx + 80, wy + 190)], hexc("#0C0A16"), 8)
    rrect(ctx, x0 - 20, y1 - 110, (x1 - x0) + 40, 130, 20)
    rgba(ctx, hexc("#3B2F5C"))
    ctx.fill()
    ctx.restore()


# ============================================================ scenes

class Sindoor(Cued):
    def beats(self, d):
        return {"fire": 0.25, "hit": self.cue("GIRAYA", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(b["fire"], "whoosh"), (b["hit"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u_hit = t - b["hit"]
        shake = math.sin(t * 50) * 10 * math.exp(-u_hit * 5) if u_hit > 0 else 0.0
        ctx.save()
        ctx.translate(shake, 0)
        night_sky(ctx, t)
        desert_ground(ctx, t)
        pts = arc_pts(330, 700, 900, 300, 300)
        fly = clamp((t - b["fire"]) / max(0.4, b["hit"] - b["fire"]))
        # far enemy plane cruising until the hit
        px = lerp(1000, 900, clamp(t / max(0.5, b["hit"])))
        if u_hit < 0:
            enemy_plane(ctx, px, 300, 0.55)
        else:
            enemy_plane(ctx, 900 + 30 * u_hit, 300 + 260 * u_hit ** 2, 0.55, math.pi + 0.9 * u_hit)
        if u_hit < 0:
            missile_trail(ctx, pts, fly)
        else:
            line(ctx, pts, WHITE, 18, 0.12 * math.exp(-u_hit))
        burst(ctx, 900, 300, u_hit, 140)
        s400_launcher(ctx, 360, 1000, 0.9, t, 1.0)
        glow(ctx, 330, 700, 160, FIRE, 0.6 * math.exp(-max(0, t - b["fire"]) * 2))
        jawan(ctx, 820, 1130, 0.85, t, "point" if u_hit < 0 else "cheer")
        jawan(ctx, 650, 1140, 0.8, t, "binocs" if u_hit < 0 else "salute", flip=True)
        ctx.restore()


class Razai(Cued):
    def beats(self, d):
        return {"kusha": self.cue("KUSHA", d * 0.75)}

    def events(self, d):
        return [(0.1, "pop"), (self.beats(d)["kusha"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.set_source_rgb(*hexc("#0C0A16"))
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        # left: the bedroom
        room_bg(ctx, -80, 150, 540, 1160)
        scroller(ctx, 270, 1140, 0.95, t, "scroll")
        # right: DRDO assembly bay
        ctx.save()
        ctx.rectangle(540, 150, W - 540 + 80, 1010)
        ctx.clip()
        g = cairo.LinearGradient(0, 150, 0, 1160)
        g.add_color_stop_rgb(0, *hexc("#2E3A2A"))
        g.add_color_stop_rgb(1, *hexc("#141A12"))
        ctx.set_source(g)
        ctx.paint()
        for k in range(5):  # roof lights
            lx = 600 + k * 110
            glow(ctx, lx, 210, 90, hexc("#FFF2C0"), 0.35)
            rrect(ctx, lx - 30, 196, 60, 10, 4)
            rgba(ctx, hexc("#FFF2C0"))
            ctx.fill()
        el = ease_out_back(clamp((t - b["kusha"]) / 0.9))
        draw_kusha_launcher(ctx, 820, 1010, 0.62, elevate=el)
        jawan(ctx, 640, 1140, 0.7, t, "work", kit="hal")
        jawan(ctx, 1000, 1140, 0.7, t, "point" if t > b["kusha"] else "work", kit="hal", flip=True)
        ctx.restore()
        split_divider(ctx, 0, SAFFRON)
        line(ctx, [(540, 150), (540, 1160)], SAFFRON, 8, 0.9)


class Range(Cued):
    def beats(self, d):
        return {"r350": self.cue("350", d * 0.4), "vaar": self.cue("VAAR", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "beep"), (b["r350"], "shimmer"), (b["vaar"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.set_source_rgb(*hexc("#06120C"))
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        for gx in range(-80, W + 80, 60):
            line(ctx, [(gx, 150), (gx, 1160)], HI, 1, 0.08)
        for gy in range(150, 1160, 60):
            line(ctx, [(-80, gy), (W + 80, gy)], HI, 1, 0.08)
        cx, cy = 540, 1000
        for k, (r, start) in enumerate(((180, 0.2), (330, b["r350"] - 0.6), (480, b["r350"]))):
            u = ease_out_cubic(clamp((t - start) / 0.6))
            if u <= 0:
                continue
            ctx.arc(cx, cy, r * u, math.pi, 0)
            rgba(ctx, GREEN if k < 2 else GOLD, 0.10 + 0.05 * k)
            ctx.fill()
            ctx.arc(cx, cy, r * u, math.pi, 0)
            rgba(ctx, GREEN if k < 2 else GOLD, 0.9)
            ctx.set_line_width(5)
            ctx.stroke()
        ang = t * 1.6
        line(ctx, [(cx, cy), (cx + 480 * math.cos(math.pi + (ang % math.pi)), cy - 480 * math.sin(ang % math.pi))],
             GREEN, 4, 0.5)
        draw_kusha_launcher(ctx, cx, cy + 90, 0.42, elevate=1.0)
        # incoming cruise missile from the top right, intercepted on VAAR
        u_hit = t - b["vaar"]
        k_in = clamp(t / max(0.5, b["vaar"]))
        mx, my = lerp(1060, 760, k_in), lerp(260, 560, k_in)
        if u_hit < 0:
            draw_cruise_missile(ctx, mx, my, 0.9, angle=math.atan2(300, -300))
            launch = b["vaar"] - 1.2
            pts = arc_pts(cx, cy - 40, 760, 560, 160)
            missile_trail(ctx, pts, clamp((t - launch) / 1.2), SKY, 8)
        burst(ctx, 760, 560, u_hit, 150)


class Desi(Cued):
    def beats(self, d):
        return {"desi": self.cue("DESI", d * 0.8)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["desi"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        night_sky(ctx, t, top="#0A0F1E", mid="#22304A", low="#7A4A2A", horizon=900, stars=30)
        desert_ground(ctx, t, 900)
        u = clamp((t - b["desi"]) / 0.6)
        glow(ctx, 800, 700, 330, SAFFRON, 0.25 + 0.4 * u)
        # range beams of similar length
        for bx, c in ((280, SKY), (800, SAFFRON)):
            ctx.move_to(bx - 20, 760)
            ctx.line_to(bx - 90, 200)
            ctx.line_to(bx + 90, 200)
            ctx.line_to(bx + 20, 760)
            ctx.close_path()
            g = cairo.LinearGradient(0, 760, 0, 200)
            g.add_color_stop_rgba(0, *c, 0.45)
            g.add_color_stop_rgba(1, *c, 0.0)
            ctx.set_source(g)
            ctx.fill()
        s400_launcher(ctx, 300, 1000, 0.58, t, 1.0)
        draw_kusha_launcher(ctx, 800, 1000, 0.55, elevate=1.0)
        # tricolor sweep under Kusha on DESI
        for k, c in enumerate((SAFFRON, WHITE, INDIA_GREEN)):
            rrect(ctx, 640, 1030 + k * 16, 320 * u, 14, 6)
            rgba(ctx, c, 0.9)
            ctx.fill()
        jawan(ctx, 560, 1140, 0.72, t, "salute" if u > 0 else "stand", flip=True)


class Debate(Cued):
    def beats(self, d):
        return {"sharam": self.cue("SHARAM", 0.2), "kusha": self.cue("DESI", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(b["sharam"], "pop"), (b["kusha"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.set_source_rgb(*hexc("#0C0A16"))
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        room_bg(ctx, -80, -80, W + 80, 1200)
        scroller(ctx, 540, 1180, 1.35, t, "shock")
        # phone face-out card above his head: S-400 vs Kusha mini icons
        k = max(ease_out_back(clamp((t - 0.15) / 0.5)), 0.001)   # never scale(0): cairo rejects it
        ctx.save()
        ctx.translate(540, 400)
        ctx.scale(k, k)
        rrect(ctx, -300, -170, 600, 340, 36)
        rgba(ctx, hexc("#0D0F14"), 0.95)
        ctx.fill()
        rrect(ctx, -284, -154, 568, 308, 26)
        rgba(ctx, hexc("#1B2433"))
        ctx.fill()
        s400_launcher(ctx, -150, 90, 0.32, t, 1.0)
        draw_kusha_launcher(ctx, 150, 90, 0.30, elevate=1.0)
        text(ctx, "VS", 0, -40, 80, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
        ctx.restore()
        for i in range(4):  # comment bubbles rising
            uu = ((t - b["kusha"] + i * 0.35) % 1.4) / 1.4 if t > b["kusha"] else 0
            if uu <= 0:
                continue
            bx = 160 + i * 250
            by = 900 - 300 * uu
            rrect(ctx, bx - 55, by - 32, 110, 64, 22)
            rgba(ctx, (GREEN, SKY, SAFFRON, GOLD)[i], 0.85 * (1 - uu))
            ctx.fill()
            for j in range(3):
                circle(ctx, bx - 25 + j * 25, by, 7, WHITE, 0.9 * (1 - uu))


SCENES = [Sindoor, Razai, Range, Desi, Debate]
SCENE_CLASSES = {"sindoor": Sindoor, "razai": Razai, "range": Range, "desi": Desi, "debate": Debate}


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
        "S-400 Ne 300 KM Door Gira Diya... Ab Desi Kusha Aa Raha Hai #shorts",
        "Russi S-400 Ya Desi Project Kusha? 350 KM Ka Kavach #shorts",
        "Operation Sindoor Ke Baad Bharat Ka Agla Kavach: Project Kusha #shorts",
    ],
    "title": "S-400 Ne 300 KM Door Gira Diya... Ab Desi Kusha Aa Raha Hai #shorts",
    "thumb_text": "S-400 VS KUSHA",
    "queries": ["project kusha vs s400", "s400 operation sindoor 300 km", "drdo project kusha range"],
    "description": (
        "Operation Sindoor mein S-400 ne lagbhag 300 km door dushman ka vimaan giraya (IAF Chief, Aug 2025). "
        "Ab DRDO ka Project Kusha aa raha hai - planned interceptors 150, 250 aur 350 km range ke, "
        "induction ka target 2028-29 ke aas paas. Range lagbhag S-400 jaisi, aur poora desi.\n\n"
        "Note: Kusha abhi development mein hai, numbers DRDO ke planned figures hain.\n\n"
        "Aapka vote: Russi S-400 ya desi Kusha? Comment mein likho.\n\n"
        "#Shorts #ProjectKusha #S400 #DRDO #RealityShift"
    ),
    "tags": [
        "project kusha", "s400 vs kusha", "drdo kusha", "s400 operation sindoor", "indian air defence",
        "mission sudarshan chakra", "reality shift", "indian defence shorts",
    ],
    "hashtags": ["#Shorts", "#ProjectKusha", "#S400"],
    "pinned_comment": "Sach batao: jung ke din bharosa kispe - Russi S-400 (tested in Sindoor) ya desi Kusha "
                      "(350 km, 2028-29 target)? Ek shabd mein jawab do: S-400 ya KUSHA 👇",
}


def thumbnail(ctx):
    night_sky(ctx, 0.5, horizon=1000)
    desert_ground(ctx, 0.5, 1000)
    glow(ctx, 760, 900, 380, SAFFRON, 0.45)
    s400_launcher(ctx, 330, 1420, 0.85, 0.5, 1.0)
    draw_kusha_launcher(ctx, 780, 1420, 0.85, elevate=1.0)
    burst(ctx, 800, 640, 0.12, 170)
    enemy_plane(ctx, 860, 620, 0.8, math.pi + 0.6)
    text(ctx, "S-400", 270, 260, 130, SKY, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "VS", 540, 270, 80, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "KUSHA", 810, 260, 130, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "300 KM DOOR GIRAYA... AB DESI?", 540, 420, 64, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=12)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, WHITE, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.kusha_sudarshan_chakra")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
