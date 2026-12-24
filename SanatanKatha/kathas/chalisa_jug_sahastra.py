"""Hanuman Chalisa: "Jug sahastra jojan par bhanu, leelyo taahi madhur phal jaanu" - a bhajan Short with NO voice-over.

The bhajan is added in the YouTube app from its music library, so this file carries only soft SFX (no music, no voice).
Every scene lasts one sung half-line (LINE seconds). Match it to the chosen song and render again:

  python kathas/chalisa_jug_sahastra.py --preview          # contact sheet + thumbnail
  python kathas/chalisa_jug_sahastra.py                    # render, LINE = 3.2 s (25.6 s)
  python kathas/chalisa_jug_sahastra.py --line 3.6         # a slower song

Song start point in the app: the word "Jug". Then "Leelyo" falls on scene 2, where the sun is swallowed.
Story: Hanuman Chalisa 18; Valmiki Ramayana, Kishkindha Kanda 66 (leap at the sun, Indra's vajra, the broken jaw = hanu).
"""

import math
import os
import random
import subprocess
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo
import numpy as np

from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.engine import (H, SR, W, circle, clamp, ease_in_out, ease_out_cubic, glow, hexc, lerp, line, rgba, sfx_bank,
                         write_wav)
from core.hastinapur import NAMASTE
from core.murti import GOLD, GOLD_L, form, mix, stroke
from kathas import hanuman_sindoor as hs
from kathas.kumbhakarna_neend import indra

NAME = "chalisa_jug_sahastra"
TOPIC = "JUG SAHASTRA JOJAN PAR BHANU BAL HANUMAN AUR SURAJ"
FPS = 30
LINE = float(sys.argv[sys.argv.index("--line") + 1]) if "--line" in sys.argv else 3.2
FG = 1660
OUT = _ROOT / "output"


def E(u):
    return ease_out_cubic(clamp(u))


# ============================================================ Bal Hanuman (shaded murti style, child proportions)
SKIN = (hexc("#FFD9A0"), hexc("#F0A458"), hexc("#A85A24"))
RED = (hexc("#FF8A5A"), hexc("#D8401E"), hexc("#6A1408"))
HAIR = (hexc("#6A3A22"), hexc("#2A120A"))


def child_face(ctx, t, mood="joy", mouth=0.0, look=(0, 0), belly=0.0):
    """Round child's face about 60 units wide: big bright eyes, small ears, a soft light muzzle, a small gold mukut."""
    li, ba, da = SKIN
    for d in (-1, 1):                                          # curls, then small round ears with kundal
        form(ctx, [(d * 34, -50), (d * 62, -34), (d * 68, 4), (d * 62, 40), (d * 44, 46)], *HAIR, (0, -50), (0, 46), w=1.2)
        form(ctx, [(d * 50, -16), (d * 70, -22), (d * 78, -4), (d * 70, 14), (d * 50, 14)], li, da, (0, -22), (0, 22), k=0.2, w=1.4)
        m.soft(ctx, d * 64, -4, 8, 11, hexc("#FF9A8A"), 0.6)
        circle(ctx, d * 66, 21, 7, GOLD)
        circle(ctx, d * 65, 19, 3, GOLD_L)
    drop = 8 * mouth
    form(ctx, [(-56, -28), (-60, 4), (-52, 32), (-28, 52 + drop), (0, 58 + drop), (28, 52 + drop), (52, 32), (60, 4), (56, -28), (32, -60), (-32, -60)],
         mix(li, (1, 1, 1), 0.12), ba, (-40, -50), (46, 60), w=1.7,
         blobs=[(48, 22, 24, 42, da, 0.4), (0, 60, 40, 12, da, 0.3)])
    m.soft(ctx, 0, 30 + drop / 2, 36, 25, hexc("#FFF0D4"), 0.95)          # the light muzzle, only a hint
    for d in (-1, 1):
        m.soft(ctx, d * 38, 21, 15, 11, hexc("#FF7A6A"), 0.55)
    wide = {"shock": 1.15, "sad": 0.45, "calm": 0.35, "smile": 0.62}.get(mood, 0.95)
    blink = (t * 0.31) % 1 > 0.965 and mood != "shock"
    for d in (-1, 1):
        ex, ey = d * 25, -2
        if blink or mood == "calm":
            ctx.move_to(ex - 14, ey)
            ctx.curve_to(ex - 6, ey + 8, ex + 6, ey + 8, ex + 14, ey)
            stroke(ctx, hexc("#2A120A"), 3.4)
        else:
            rx, ry = 14.5, 9 + 8 * wide
            ctx.save()
            ctx.translate(ex, ey)
            ctx.scale(rx, ry)
            ctx.new_path()
            ctx.arc(0, 0, 1, 0, math.tau)
            ctx.restore()
            rgba(ctx, (1, 1, 0.98))
            ctx.fill_preserve()
            ctx.save()
            ctx.clip()
            px, py = ex + 4 * look[0], ey + 5 * look[1]
            circle(ctx, px, py, 11.5, hexc("#7A3E14"))
            circle(ctx, px, py, 7, hexc("#160804"))
            circle(ctx, px - 4, py - 5, 4, (1, 1, 1))
            circle(ctx, px + 4, py + 5, 2, (1, 1, 1), 0.8)
            ctx.restore()
            ctx.move_to(ex - 16, ey - ry * 0.35)
            ctx.curve_to(ex - 9, ey - ry * 1.3, ex + 9, ey - ry * 1.3, ex + 16, ey - ry * 0.35)
            stroke(ctx, hexc("#2A120A"), 3.6)
        up = 6 if mood in ("shock", "bhav") else 0
        tilt = -7 if mood in ("sad", "shock") else 0
        ctx.move_to(ex - d * 13, -26 - up + tilt)
        ctx.curve_to(ex - d * 4, -33 - up + tilt * 0.5, ex + d * 6, -33 - up, ex + d * 15, -25 - up)
        stroke(ctx, HAIR[1], 4.2)
    ctx.move_to(-6, 16)                                        # button nose
    ctx.curve_to(-3, 20, 3, 20, 6, 16)
    stroke(ctx, da, 2.6)
    if mouth > 0.05:
        ctx.save()
        ctx.translate(0, 33 + drop * 0.6)
        ctx.scale(9 + 12 * mouth, 3 + 15 * mouth)
        ctx.new_path()
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        rgba(ctx, hexc("#7A1A1E"))
        ctx.fill_preserve()
        stroke(ctx, mix(da, (0.4, 0, 0), 0.3), 2)
        m.soft(ctx, 0, 35 + drop * 0.6 + 8 * mouth, 13 * mouth + 2, 7 * mouth + 1, hexc("#FF8A8A"), 1)
    else:
        b = -5 if mood in ("sad", "shock") else 8
        ctx.move_to(-14, 32 - b * 0.2)
        ctx.curve_to(-7, 32 + b, 7, 32 + b, 14, 32 - b * 0.2)
        stroke(ctx, hexc("#8A2A1A"), 3.2)
    if belly > 0:
        for d in (-1, 1):
            m.soft(ctx, d * 34, 24, 24, 20, hexc("#FFF08A"), belly * 0.8)
    m.fringe(ctx, *HAIR)
    for d, c, w in ((-6, "#FFF6DE", 2.8), (6, "#FFF6DE", 2.8), (0, "#E8323E", 3)):
        line(ctx, [(d, -46), (d * 0.7, -24)], hexc(c), w)
    ctx.save()
    ctx.translate(0, -8)
    ctx.scale(1.0, 0.9)
    hs.mukut(ctx, h=58, stone="#FF5E1A")
    ctx.restore()


# pose: left elbow, left wrist, right elbow, right wrist, left knee, left foot, right knee, right foot
FLY = ((-128, -178), (-152, -318), (128, -178), (152, -318), (-52, 66), (-34, 160), (50, 58), (74, 146))
SITP = ((-92, -120), (-58, -52), (92, -120), (58, -52), (-104, 34), (-26, 62), (104, 34), (26, 62))
LIMP = ((-116, -110), (-160, -30), (116, -120), (168, -60), (-50, 60), (-86, 146), (56, 56), (104, 128))
CHEER = ((-134, -176), (-168, -306), (134, -176), (168, -306), (-54, 58), (-66, 148), (54, 58), (66, 148))


HY, HS = -246, 1.42                                          # head centre and scale inside the rig


def bal(ctx, x, y, s, t, pose=FLY, mood="joy", mouth=0.0, rot=0.0, look=(0, 0), belly=0.0, kinds=("open", "open"), flip=False):
    """(x, y) = the middle of his body; mouth 0..1 opens wide; belly 0..1 = the sun glowing inside him."""
    le, lw, re, rw, lk, lf, rk, rf = pose
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(-s if flip else s, s)
    sw = 14 * math.sin(t * 3)
    m.tube(ctx, [(20, 0), (110, 30), (190 + sw, -30), (206 + sw, -130), (150 + sw, -168)], [13, 12, 11, 9, 7], SKIN, 10, 1.4)
    for k, f, d in ((lk, lf, -1), (rk, rf, 1)):
        m.tube(ctx, [(d * 34, 4), k, f], [31, 25, 17], SKIN, 14, 1.4)
        form(ctx, [(f[0] - 22, f[1] - 10), (f[0] + 22, f[1] - 10), (f[0] + 26 + 6 * d, f[1] + 18), (f[0] - 26 + 6 * d, f[1] + 18)],
             SKIN[0], SKIN[1], (f[0], f[1] - 12), (f[0], f[1] + 20), w=1.3)
        line(ctx, [(f[0] - 19, f[1] - 12), (f[0] + 19, f[1] - 12)], GOLD, 8)
    form(ctx, [(-60, -168), (0, -180), (60, -168), (82, -84), (70, 0), (0, 24), (-70, 0), (-82, -84)], SKIN[0], SKIN[2], (-70, -160), (90, 30),
         w=1.6, blobs=[(-20, -70, 56, 50, SKIN[0], 0.7)])
    if belly > 0:
        m.soft(ctx, 0, -66, 78, 78, hexc("#FFF0A0"), belly)
    circle(ctx, 0, -34, 4, mix(SKIN[2], SKIN[1], 0.3))
    form(ctx, [(-76, -22), (0, -4), (76, -22), (84, 26), (46, 58), (0, 40), (-46, 58), (-84, 26)], RED[0], RED[2], (-70, -20), (80, 60), k=0.12, w=1.5)
    ctx.move_to(-77, -22)
    ctx.curve_to(-30, -2, 30, -2, 77, -22)
    stroke(ctx, GOLD_L, 9)
    ctx.move_to(-46, -166)                                     # one gold necklace and the janeu
    ctx.curve_to(-30, -112, 30, -112, 46, -166)
    stroke(ctx, GOLD, 8)
    circle(ctx, 0, -124, 10, hexc("#E8323E"))
    ctx.save()
    ctx.translate(0, HY)
    ctx.scale(HS, HS)
    ctx.rotate(0.03 * math.sin(t * 2.4))
    child_face(ctx, t, mood, mouth, look, belly)
    ctx.restore()
    for sh, el, wr, kd, d in (((-62, -132), le, lw, kinds[0], -1), ((62, -132), re, rw, kinds[1], 1)):
        m.arm(ctx, sh, el, wr, SKIN, r=(24, 20, 14), kind=kd, side=d, hs=1.15)
    ctx.restore()


def kid(ctx, x, y, s, tq, seed=1, edge=7, **kw):
    r = 430 * s
    pc.piece(ctx, lambda: bal(ctx, x, y, s, tq, **kw), x, y, tq, seed=seed, sway=0.02, edge=edge, bbox=(x - r, y - 1.15 * r, 2 * r, 1.8 * r))


# ============================================================ paper worlds
DAY = ("#2E6AA8", "#4E90C4", "#8CC0DC", "#F6D9A0")
DAWN = ("#5A2A6A", "#B0486A", "#EE8050", "#FBC468")
DARK = ("#05060E", "#080A18", "#0C1022", "#12162C")


def sun(ctx, x, y, r, tq, a=1.0):
    glow(ctx, x, y, r * 2.6, hexc("#FFC040"), 0.55 * a)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tq * 0.25)
    for k in range(20):
        a0 = k * math.tau / 20
        ln = r * (1.42 if k % 2 else 1.24)
        ctx.move_to(r * math.cos(a0 - 0.13), r * math.sin(a0 - 0.13))
        ctx.line_to(ln * math.cos(a0), ln * math.sin(a0))
        ctx.line_to(r * math.cos(a0 + 0.13), r * math.sin(a0 + 0.13))
        ctx.close_path()
        rgba(ctx, hexc("#FFB52E" if k % 2 else "#FF8A2A"), a)
        ctx.fill()
    ctx.restore()
    pc.disc(ctx, x, y, r, "#FFCB3A", a=a, lift=max(1, r * 0.03))
    m.soft(ctx, x - r * 0.25, y - r * 0.3, r * 0.75, r * 0.7, hexc("#FFF6B8"), 0.9 * a)
    m.soft(ctx, x + r * 0.35, y + r * 0.4, r * 0.6, r * 0.55, hexc("#FF7A1E"), 0.45 * a)


def cloud(ctx, x, y, s, col="#FFF8EA"):
    def puff():
        for dx, dy, r in ((-120, 0, 62), (-50, -44, 82), (44, -34, 76), (118, 4, 58), (0, 16, 84)):
            ctx.new_sub_path()
            ctx.arc(x + dx * s, y + dy * s, r * s, 0, math.tau)
        rgba(ctx, hexc(col))
        ctx.fill()
    pc.cutout(ctx, puff, edge=5, bbox=(x - 200 * s, y - 140 * s, 400 * s, 260 * s))


def clouds(ctx, tq, speed=0, seed=1, col="#FFF8EA", n=5, y0=150, y1=1800):
    r = random.Random(seed)
    for i in range(n):
        x, y, s = r.uniform(-60, W + 60), r.uniform(y0, y1), r.uniform(0.6, 1.15)
        yy = y0 - 200 + (y - y0 + tq * speed * s) % (y1 - y0 + 400)
        cloud(ctx, x, yy, s, col)


def hills(ctx, y=1420, dark=0.0):
    for k, c in enumerate(("#5E8A5A", "#3E6E48", "#28503A")):
        pc.torn_layer(ctx, y + 120 * k, mix(hexc(c), hexc("#06080E"), dark), seed=60 + k, amp=60 - 14 * k, wave=0.005, jag=6)


def bolt(ctx, pts, u):
    n = max(2, int(len(pts) * clamp(u)) + 1)
    for w, c in ((58, "#FFFFFF"), (36, "#8CD8FF"), (14, "#FFFFFF")):
        line(ctx, pts[:n], hexc(c), w, 0.35 if w == 58 else 1)


def words(ctx, t, top, red, y=300, size=92, bg="#FFD93B", seed=1):
    ws = top.split(" ")
    pc.label(ctx, 540, y, ws, t, red=red, size=min(size, 1900 / max(len(top), 1)), bg=bg, seed=seed)


# ============================================================ scenes: draw(ctx, t, L), L = one sung half-line
def s_leap(ctx, t, L):
    """Chalisa line 1: he flies up at the rising sun, which fills more and more of the frame."""
    tq = pc.step(t)
    u = clamp(t / L)
    pc.paper_sky(ctx, DAWN, seed=3, top=300, span=1300)
    ctx.save()
    pc.cam(ctx, 540, 900, 1.12 - 0.08 * u, k=0)
    clouds(ctx, tq, speed=620, seed=5, n=5)
    sun(ctx, 700, lerp(760, 800, u), lerp(200, 330, ease_in_out(u)), tq)
    for k in range(9):                                         # speed streaks
        x = 60 + 120 * k
        y = (k * 377 + tq * 1900) % (H + 500) - 250
        line(ctx, [(x, y), (x - 20, y + 150)], (1, 1, 1), 5, 0.4)
    kid(ctx, lerp(300, 390, u), lerp(1330, 1210, u) + 16 * math.sin(tq * 5), lerp(1.35, 1.2, u), tq, rot=0.32, mood="joy", look=(0.8, -0.8),
        mouth=0.25)
    ctx.restore()
    words(ctx, t + 0.4, "JUG SAHASTRA JOJAN", ("SAHASTRA",), seed=1)
    words(ctx, t - L * 0.5, "PAR BHAANU", ("BHAANU",), y=440, size=84, bg="#FFF2D0", seed=2)


def s_swallow(ctx, t, L):
    """Chalisa line 2: the sun shrinks into his mouth; his cheeks glow; the light goes out."""
    tq = pc.step(t)
    g = ease_in_out(clamp((tq - 0.10 * L) / (0.34 * L)))        # the sun goes in
    shut = clamp((tq - 0.46 * L) / 0.12)
    night = E((tq - 0.60 * L) / (0.28 * L))
    kx, ky = pc.shake(tq, 0.46 * L, amp=20)
    sky = tuple(mix(hexc(a), hexc(b), night) for a, b in zip(DAWN, DARK))
    ctx.save()
    ctx.translate(kx, ky)
    pc.paper_sky(ctx, sky, seed=3, top=300, span=1300)
    clouds(ctx, tq, speed=30, seed=8, n=4, col="#FFF0DC" if night < 0.5 else "#1A2038")
    S, X, Y = 2.15, 540, 1500
    mx, my = X, Y + (HY + 36 * HS) * S
    if shut >= 1:
        glow(ctx, X, Y - 150, 620, hexc("#FFB030"), 0.5 * (1 - 0.4 * night))
    chew = 0.10 * abs(math.sin(tq * 9)) if shut >= 1 else 0
    kid(ctx, X, Y, S, tq, pose=CHEER, mood="bhav" if shut < 1 else "smile", mouth=(1 - shut) * lerp(0.6, 1.0, g) + chew,
        look=(0, -0.7 * (1 - g)), belly=shut * (0.85 + 0.15 * math.sin(tq * 6)))
    if shut < 1:
        sun(ctx, lerp(640, mx, g), lerp(560, my, g), lerp(330, 24, g), tq * (1 + 3 * g), a=1 - 0.6 * shut)
    ctx.restore()
    pc.pulse(ctx, (tq - 0.46 * L) / 0.6, col=(1, 0.75, 0.2), a=0.7)
    words(ctx, t, "LEELYO TAAHI", ("LEELYO",), size=104, seed=3)
    words(ctx, t - L * 0.5, "MADHUR PHAL JAANU", ("PHAL",), y=440, size=80, bg="#FFF2D0", seed=4)


def s_dark(ctx, t, L):
    """The three worlds go dark: a village with small lamps, and one glowing child in a black sky."""
    tq = pc.step(t)
    u = clamp(t / L)
    pc.paper_sky(ctx, DARK, seed=3, top=300, span=1300)
    ctx.save()
    pc.cam(ctx, 540, 1100, 1.18 - 0.16 * E(u * 1.3), k=0)
    for i in range(50):
        r = random.Random(i)
        circle(ctx, r.uniform(0, W), r.uniform(100, 1200), r.uniform(1.5, 4), (1, 1, 1), 0.35 + 0.35 * math.sin(tq * 4 + i))
    glow(ctx, 540, 930, 440, hexc("#FFB030"), 0.6)
    kid(ctx, 540, 1000, 0.95, tq, pose=SITP, mood="smile", belly=0.9, kinds=("relaxed", "relaxed"))
    hills(ctx, 1240, dark=0.8)
    for k, x in enumerate((70, 330, 640, 900)):                # huts, each with one lit doorway
        y = 1530 + 70 * (k % 2)
        for pts, c in (([(x, y), (x, y - 110), (x + 170, y - 110), (x + 170, y)], "#241C24"),
                       ([(x - 34, y - 100), (x + 85, y - 210), (x + 204, y - 100)], "#3A2A26")):
            ctx.move_to(*pts[0])
            for q in pts[1:]:
                ctx.line_to(*q)
            ctx.close_path()
            rgba(ctx, hexc(c))
            ctx.fill()
        on = clamp((tq - 0.3 - 0.18 * k) / 0.15)
        glow(ctx, x + 85, y - 40, 110, hexc("#FF9A30"), 0.6 * on)
        ctx.rectangle(x + 64, y - 74, 42, 74)
        rgba(ctx, hexc("#FFC060"), 0.15 + 0.85 * on)
        ctx.fill()
    ctx.restore()
    words(ctx, t - 0.1, "TEENO LOK MEIN", (), size=84, bg="#FFF2D0", seed=5)
    words(ctx, t - L * 0.3, "ANDHERA!", ("ANDHERA!",), y=450, size=132, seed=6)


VAJ = [(700, 830), (600, 960), (690, 1010), (500, 1120), (560, 1180), (362, 1318)]


def s_vajra(ctx, t, L):
    """Indra Dev looses the vajra; it strikes the child on the jaw."""
    tq = pc.step(t)
    hit = 0.50 * L
    kx, ky = pc.shake(tq, hit, amp=34, decay=4)
    flash = 0 <= tq - hit < 0.5
    ctx.save()
    ctx.translate(kx, ky)
    pc.paper_sky(ctx, ("#10142E", "#1E2450", "#343C74", "#4E5A94") if flash else ("#080A1C", "#10142E", "#1A2044", "#262E58"), seed=9, top=300, span=1300)
    ctx.save()
    pc.cam(ctx, 640, 900, 1.04 + 0.05 * clamp(t / L), k=0)
    hold = ((-126, -570), (-110, -464), (150, -720), (120, -850)) if tq < hit - 0.1 else ((-126, -570), (-110, -464), (-150 + 300, -640), (230, -560))
    pc.piece(ctx, lambda: indra(ctx, 770, 0.92, tq, mood="anger", joints=hold, kinds=("fist", "open"), flip=True, feet=1300), 770, 1300, tq,
             seed=4, bbox=(400, 330, 740, 1000))
    for x, y, s in ((640, 1290, 1.1), (900, 1310, 1.25), (1060, 1240, 0.9)):
        cloud(ctx, x, y, s, "#6A749E")
    fall = E((tq - hit) / 0.9)
    kid(ctx, 300 + 40 * fall, 1500 + 90 * fall, 1.0, tq, pose=LIMP if tq > hit else CHEER, mood="shock" if tq > hit else "smile",
        rot=-0.7 * fall, mouth=0.7 if tq > hit else 0, belly=0.9 * (1 - fall))
    if -0.12 <= tq - hit < 0.55:
        bolt(ctx, [(a - 60, b) for a, b in VAJ], (tq - hit + 0.12) / 0.12)
        glow(ctx, 302, 1318, 330, hexc("#BFE8FF"), 0.9)
    ctx.restore()
    ctx.restore()
    if 0 <= t - hit < 0.12:
        rgba(ctx, (1, 1, 1), 0.7)
        ctx.paint()
    words(ctx, t - 0.1, "INDRA KA VAJRA", ("VAJRA",), size=104, seed=7)


def s_pawan(ctx, t, L):
    """The sun flies free; the wind itself, his father, catches the falling child."""
    tq = pc.step(t)
    u = clamp(t / L)
    lit = E((tq - 0.1) / (0.45 * L))
    sky = tuple(mix(hexc(a), hexc(b), lit) for a, b in zip(DARK, DAY))
    pc.paper_sky(ctx, sky, seed=3, top=300, span=1300)
    sun(ctx, lerp(540, 830, lit), lerp(1150, 700, lit), lerp(30, 150, lit), tq)
    hills(ctx, 1480, dark=0.7 * (1 - lit))
    y = lerp(760, 1190, E(u * 1.6)) + 14 * math.sin(tq * 3)

    def wind(front):
        for k in range(5):                                     # curling ribbons of air that cup him
            if (k % 2 == 0) != front:
                continue
            r = 250 + 40 * k
            yy = y + 60 + 26 * k
            pts = []
            for j in range(34):
                a = math.pi * (0.02 + 0.96 * j / 33) + 0.10 * math.sin(tq * 3 + k)
                pts.append((500 + r * math.cos(a) * 1.15, yy + r * 0.62 * math.sin(a)))
            for j in range(16):                                # the curl at the end
                a = math.pi + j * 0.33
                q = 62 * (1 - j / 20)
                pts.append((pts[33][0] + 62 + q * math.cos(a), pts[33][1] + q * math.sin(a)))
            ap = E((tq - 0.05 * k) / 0.6)
            n = max(2, int(len(pts) * ap))
            line(ctx, [(a + 5, b + 9) for a, b in pts[:n]], (0, 0.05, 0.1), 26, 0.25)
            line(ctx, pts[:n], hexc("#FFFFFF"), 26)
            line(ctx, pts[:n], hexc(("#BFE4F0", "#8CC8DE", "#E4F6FA")[k % 3]), 17)
    wind(False)
    kid(ctx, 500, y, 1.15, tq, pose=LIMP, mood="calm" if u > 0.5 else "sad", rot=lerp(-0.9, -0.25, E(u * 1.6)), kinds=("relaxed", "relaxed"))
    wind(True)
    pc.bits(ctx, tq, n=20, seed=4, cols=("#FFFFFF", "#BFE4F0"), fall=-60, drift=90, size=(5, 11), a=0.8)
    words(ctx, t - 0.1, "PITA PAWAN DEV NE", ("PAWAN", "DEV"), size=92, seed=8)
    words(ctx, t - L * 0.4, "THAAM LIYA", (), y=445, size=92, bg="#FFF2D0", seed=9)


def s_naam(ctx, t, L):
    """The jaw (hanu) that took the vajra gives him his name; blessings fall as petals."""
    tq = pc.step(t)
    zoom = E((tq - 0.05 * L) / (0.4 * L))
    pc.paper_sky(ctx, ("#7A1E2E", "#A83A2E", "#D8682E", "#F6A848"), seed=12, top=300, span=1300)
    pc.rays(ctx, 540, 900, 28, 1700, "#FFC85A", "#E8842E", rot=tq * 0.12, a=0.35)
    ctx.save()
    pc.cam(ctx, 540, 1060, 1.0 + 0.22 * zoom, k=0)
    glow(ctx, 540, 980, 600, GOLD_L, 0.6)
    kid(ctx, 540, 1370, 1.75, tq, pose=SITP, mood="smile", kinds=("relaxed", "relaxed"))
    jx, jy = 540, 1370 + (HY + 46 * HS) * 1.75
    k = E((tq - 0.38 * L) / 0.3)
    if k > 0:                                                  # a gold ring marks the jaw
        ctx.new_path()
        ctx.arc(jx, jy, lerp(190, 66, k), 0, math.tau)
        stroke(ctx, (1, 1, 1), 15, k)
        ctx.new_path()
        ctx.arc(jx, jy, lerp(190, 66, k), 0, math.tau)
        stroke(ctx, hexc("#E3261E"), 8, k)
    ctx.restore()
    pc.bits(ctx, tq, n=46, seed=11, cols=("#FFD86A", "#FF7A3A", "#FFF2D0", "#E8596A"), fall=260, drift=50, size=(9, 20))
    words(ctx, t - 0.1, "HANU = THODI", ("HANU",), size=100, bg="#FFF2D0", seed=10)
    words(ctx, t - L * 0.45, "NAAM PADA HANUMAN", ("HANUMAN",), y=445, size=96, seed=11)


def grown(ctx, x, s, tq, **kw):
    pc.piece(ctx, lambda: hs.hanuman(ctx, x, FG, s, tq, amt=0.35, **kw), x, FG, tq, seed=2,
             bbox=(x - 420 * s, FG - 1080 * s, 840 * s, 1110 * s))


HERO = ((-176, -580), (-84, -470), (150, -600), (134, -520))


def s_hero(ctx, t, L):
    """The same child, grown: Mahavir with his gada before the sun."""
    tq = pc.step(t)
    pop = E(tq / 0.4)
    kx, ky = pc.shake(tq, 0.05, amp=26, decay=5)
    ctx.save()
    ctx.translate(kx, ky)
    pc.paper_sky(ctx, DAWN, seed=3, top=300, span=1300)
    pc.cam(ctx, 540, 960, lerp(1.5, 1.05, pop) + 0.05 * clamp(t / L), k=0)
    pc.rays(ctx, 540, 900, 24, 1700, "#FFE08A", "#FF9A3A", rot=tq * 0.15, a=0.4)
    sun(ctx, 540, 900, 330, tq)
    hills(ctx, 1500)
    grown(ctx, 540, 1.12, tq, mood="firm", joints=HERO, kinds=("fist", "fist"), gada=True)
    pc.bits(ctx, tq, n=26, seed=7, cols=("#FFD86A", "#FF7A3A"), fall=-140, drift=40, size=(6, 13))
    ctx.restore()
    words(ctx, t - 0.1, "MAHAVIR BAJRANGI", ("BAJRANGI",), size=112, seed=12)


def s_loop(ctx, t, L):
    """Hands joined, a call to the viewer; the last half-second dissolves into frame 0 so the Short loops."""
    tq = pc.step(t)
    u = clamp(t / L)
    pc.paper_sky(ctx, DAWN, seed=3, top=300, span=1300)
    sun(ctx, lerp(540, 700, ease_in_out(u)), lerp(900, 760, ease_in_out(u)), lerp(330, 200, ease_in_out(u)), tq)
    hills(ctx, 1500)
    ctx.save()
    pc.cam(ctx, 540, 1000, 1.05 + 0.08 * u, k=0)
    glow(ctx, 540, 860, 420, GOLD_L, 0.35)
    grown(ctx, 540, 1.10, tq, mood="smile", joints=NAMASTE, kinds=(None, None))
    ctx.restore()
    pc.bits(ctx, tq, n=36, seed=11, cols=("#FFD86A", "#FF7A3A", "#FFF2D0"), fall=200, drift=50, size=(8, 17))
    words(ctx, t - 0.1, "JAI BAJRANGBALI", ("JAI",), size=112, seed=13)
    words(ctx, t - L * 0.3, "COMMENT MEIN LIKHIYE", (), y=445, size=74, bg="#FFF2D0", seed=14)


SCENES = [s_leap, s_swallow, s_dark, s_vajra, s_pawan, s_naam, s_hero, s_loop]
CUTS = {1, 3, 6}                                               # hard cuts; the rest open with a torn-paper wipe
# (scene, position in the line, sound, gain): soft effects only, the bhajan is the soundtrack
SFX = [(0, 0.0, "whoosh", .5), (1, 0.12, "whoosh", .7), (1, 0.46, "boom", .8), (2, 0.05, "soft_thud", .5), (3, 0.46, "boom", 1.0),
       (3, 0.50, "thud", .8), (4, 0.05, "whoosh", .8), (5, 0.45, "ghanti", .5), (6, 0.0, "boom", .8), (7, 0.05, "ghanti", .5)]
DUR = LINE * len(SCENES)


def draw(ctx, T):
    i = min(int(T / LINE), len(SCENES) - 1)
    t = T - i * LINE
    ctx.save()
    SCENES[i](ctx, t, LINE)
    ctx.restore()
    if i and i not in CUTS:
        pc.tear_in(ctx, t, col="#3A0E12")
    if i == len(SCENES) - 1 and t > LINE - 0.45:
        ctx.push_group()
        SCENES[0](ctx, 0.0, LINE)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(clamp((t - LINE + 0.45) / 0.45))
    pc.grain(ctx)


def thumbnail(ctx):
    pc.paper_sky(ctx, DAWN, seed=3, top=300, span=1300)
    pc.rays(ctx, 540, 900, 24, 1700, "#FFE08A", "#FF9A3A", a=0.3)
    S, X, Y = 2.15, 470, 1640
    kid(ctx, X, Y, S, 0.5, pose=CHEER, mood="bhav", mouth=1.0, look=(0, -0.7))
    sun(ctx, 910, 800, 130, 0.5)
    pc.label(ctx, 540, 300, ["SURAJ"], 1, red=("SURAJ",), size=210, seed=1)
    pc.label(ctx, 540, 530, ["NIGAL", "LIYA!"], 1, size=130, bg="#FFF2D0", rot=0.02, seed=2)
    pc.grain(ctx)


def surface(fn):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fn(cairo.Context(s))
    s.flush()
    return s


def frame(i):
    return bytes(surface(lambda c: draw(c, i / FPS)).get_data())


def preview():
    (OUT / "preview").mkdir(parents=True, exist_ok=True)
    fr = (0.12, 0.36, 0.52, 0.85)
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, len(SCENES) * 270, len(fr) * 480)
    c = cairo.Context(sheet)
    for i in range(len(SCENES)):
        for j, u in enumerate(fr):
            c.save()
            c.translate(i * 270, j * 480)
            c.scale(0.25, 0.25)
            c.set_source_surface(surface(lambda x: draw(x, (i + u) * LINE)))
            c.paint()
            c.restore()
    sheet.write_to_png(str(OUT / "preview" / f"{NAME}_sheet.png"))
    surface(thumbnail).write_to_png(str(OUT / "preview" / f"{NAME}_thumb.png"))


def render():
    import multiprocessing as mp
    from collections import deque
    from concurrent.futures import ProcessPoolExecutor
    work = OUT / "work" / NAME
    work.mkdir(parents=True, exist_ok=True)
    final = OUT / "shorts" / f"{NAME}_short.mp4"
    n = round(DUR * FPS)
    mix_, bank = np.zeros(int(DUR * SR)), sfx_bank()
    for sc, pos, snd, g in SFX:
        i = int((sc + pos) * LINE * SR)
        clip = bank[snd][:len(mix_) - i] * g * 0.35
        mix_[i:i + len(clip)] += clip
    fade = int(0.3 * SR)
    mix_[-fade:] *= np.linspace(1, 0, fade)
    write_wav(work / "sfx.wav", np.clip(mix_, -0.9, 0.9))
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-i", str(work / "sfx.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-threads", "4",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(final)],
                           stdin=subprocess.PIPE)
    workers = max(1, (os.cpu_count() or 2) * 3 // 8)
    with ProcessPoolExecutor(workers, mp.get_context("spawn")) as pool:   # bounded queue: a frame is 8 MB
        q, nxt = deque(), 0
        for i in range(n):
            while nxt < n and len(q) < workers * 3:
                q.append(pool.submit(frame, nxt))
                nxt += 1
            enc.stdin.write(q.popleft().result())
            if i % 150 == 0:
                print(f"frame {i}/{n}", flush=True)
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg failed")
    surface(thumbnail).write_to_png(str(final.with_name(final.stem + "_thumb.png")))
    print(f"DONE {final} ({DUR:.1f} s)")


if __name__ == "__main__":
    preview() if "--preview" in sys.argv else render()
