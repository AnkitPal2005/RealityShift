"""Brain Blitz shadow_03 - "WHICH SHADOW MATCHES?" (Rocket Launch Countdown, English-only global).

An Astronaut standing next to a Rocket on a Launchpad with a 7-second launch countdown and 4 shadows:
  Shadow 1: missing helmet antenna             (NO ANTENNA)
  Shadow 2: extra buckle/strap on backpack     (EXTRA STRAP)  [subtle trap]
  Shadow 3: exact match                        -> ANSWER
  Shadow 4: tilted flag angle                  (TILTED FLAG)

Timeline (17.0 s):
  0.0 -  7.0 s: 7s rocket launch countdown + blinking warning bar + live pad steam
  7.0 - 11.8 s: rocket blasts off with smoke & camera shake; shadows 1..4 checked (X, X, check, X)
 11.8 - 13.8 s: answer reveal ("SHADOW 3 IS CORRECT!")
 13.8 - 15.8 s: comment prompt ("1, 2, 3 OR 4? COMMENT!")
 15.8 - 17.0 s: smooth loop fade to frame 0

Usage:  python games/shadow_03.py            -> output/shadow_03/shadow_03.mp4
        python games/shadow_03.py --preview  -> preview stills only
"""
import os
import sys
import math
import subprocess

import numpy as np
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling games (maze_01, cups_01...)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))  # shared engine
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, text, rrect, fill_outline, INK  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "shadow_03"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 17.0
BEAT_NO = 26
STYLE = "dnb"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.90, 0.18, 0.24)
GREEN = (0.18, 0.80, 0.42)
GOLD = (1.0, 0.84, 0.22)
ORANGE = (1.0, 0.52, 0.12)
SHADOW = (0.16, 0.18, 0.28)

LAUNCH_T = 7.0
ANS_T = 11.8
PROMPT_T = 13.8
LOOP_T = 15.8
CHECK_T = [7.4, 8.4, 9.4, 10.4]
CHECK_LEN = 0.92

FULL = dict(antenna=True, extra_strap=False, flag_tilt=0.0)
SHADOWS = [
    dict(FULL, antenna=False),
    dict(FULL, extra_strap=True),
    dict(FULL),
    dict(FULL, flag_tilt=-0.30),
]
ANSWER = 2
assert [s == FULL for s in SHADOWS].count(True) == 1 and SHADOWS[ANSWER] == FULL

# Local coordinates on the astronaut where each wrong shadow differs
DIFF = [
    ((48, -408), "NO ANTENNA"),
    ((102, -215), "EXTRA STRAP"),
    (None, ""),
    ((-185, -315), "TILTED FLAG"),
]

# Astronaut palette
SUIT_W = (0.96, 0.97, 1.00)
SUIT_SH = (0.82, 0.86, 0.94)
VISOR_C = (0.12, 0.20, 0.42)
VISOR_GL = (0.45, 0.82, 1.00)
PACK_C = (0.28, 0.54, 0.92)
ACCENT_O = (0.98, 0.46, 0.14)
FLAG_RED = (0.94, 0.22, 0.30)


def draw_star(ctx, cx, cy, r_out, r_in, col, lw=3.0):
    ctx.new_path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        px = cx + r * math.cos(ang)
        py = cy + r * math.sin(ang)
        if i == 0:
            ctx.move_to(px, py)
        else:
            ctx.line_to(px, py)
    ctx.close_path()
    fill_outline(ctx, col, lw)


def astronaut(ctx, x, y, s, f, shadow=False, alpha=1.0):
    """Draw Astronaut at (x, y) = boots bottom centre, scale s."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if shadow:
        ctx.push_group()

    def paint(col, lw=4.5):
        if shadow:
            ctx.set_source_rgb(*SHADOW)
            ctx.fill_preserve()
            ctx.set_line_width(lw)
            ctx.stroke()
        else:
            fill_outline(ctx, col, lw)

    # 1. Life-support backpack (behind torso)
    ctx.new_path()
    rrect(ctx, -74, -270, 152, 125, 22)
    paint(PACK_C, 4.5)

    # Subtle trap: extra protruding buckle/strap on right edge of backpack
    if f["extra_strap"]:
        ctx.new_path()
        rrect(ctx, 74, -238, 36, 26, 7)
        paint(ACCENT_O, 4.0)
        ctx.new_path()
        ctx.move_to(98, -212)
        ctx.curve_to(118, -195, 114, -170, 96, -162)
        ctx.line_to(84, -174)
        ctx.curve_to(96, -180, 96, -194, 84, -206)
        ctx.close_path()
        paint(GOLD, 3.5)

    # 2. Flag held in left hand (can be tilted on decoy 4)
    ctx.save()
    ctx.translate(-92, -165)
    ctx.rotate(f["flag_tilt"])
    # pole
    ctx.new_path()
    rrect(ctx, -38, -225, 12, 235, 6)
    paint((0.80, 0.84, 0.90), 3.5)
    # finial ball
    ctx.new_path()
    ctx.arc(-32, -230, 10, 0, 2 * math.pi)
    paint(GOLD, 3.0)
    # flag banner
    ctx.new_path()
    ctx.move_to(-26, -220)
    ctx.line_to(-126, -208)
    ctx.line_to(-114, -172)
    ctx.line_to(-126, -138)
    ctx.line_to(-26, -148)
    ctx.close_path()
    paint(FLAG_RED, 4.0)
    if not shadow:
        draw_star(ctx, -76, -179, 20, 9, GOLD, 2.5)
    ctx.restore()

    # 3. Boots & Legs
    for lx in (-42, 12):
        ctx.new_path()
        rrect(ctx, lx, -110, 34, 72, 12)
        paint(SUIT_W, 4.5)
        ctx.new_path()
        rrect(ctx, lx - 6, -42, 46, 36, 14)
        paint(ACCENT_O, 4.5)
        if not shadow:
            ctx.new_path()
            ctx.rectangle(lx - 2, -16, 38, 10)
            ctx.set_source_rgb(0.35, 0.38, 0.46)
            ctx.fill()

    # 4. Torso
    ctx.new_path()
    rrect(ctx, -56, -250, 112, 148, 28)
    paint(SUIT_W, 4.5)
    if not shadow:
        # Chest control unit
        ctx.new_path()
        rrect(ctx, -32, -220, 64, 46, 10)
        fill_outline(ctx, SUIT_SH, 3.5)
        for bx, bc in [(-16, RED), (0, GOLD), (16, GREEN)]:
            ctx.new_path()
            ctx.arc(bx, -197, 6, 0, 2 * math.pi)
            fill_outline(ctx, bc, 2.0)
        # Belt
        ctx.new_path()
        rrect(ctx, -56, -130, 112, 18, 6)
        fill_outline(ctx, ACCENT_O, 3.5)

    # 5. Arms (Left holding flag, Right waving/saluting)
    # Left arm
    ctx.new_path()
    ctx.move_to(-52, -226)
    ctx.curve_to(-92, -212, -116, -182, -116, -162)
    ctx.line_to(-94, -152)
    ctx.curve_to(-92, -170, -72, -192, -48, -202)
    ctx.close_path()
    paint(SUIT_W, 4.5)
    ctx.new_path()
    ctx.arc(-110, -158, 17, 0, 2 * math.pi)
    paint(ACCENT_O, 4.0)

    # Right arm (raised wave)
    ctx.new_path()
    ctx.move_to(52, -226)
    ctx.curve_to(94, -242, 114, -276, 110, -304)
    ctx.line_to(86, -302)
    ctx.curve_to(88, -280, 74, -254, 48, -244)
    ctx.close_path()
    paint(SUIT_W, 4.5)
    ctx.new_path()
    ctx.arc(100, -308, 17, 0, 2 * math.pi)
    paint(ACCENT_O, 4.0)

    # 6. Helmet & Antenna
    # Neck ring
    ctx.new_path()
    rrect(ctx, -44, -264, 88, 22, 10)
    paint(ACCENT_O, 4.0)

    # Helmet antenna (missing on decoy 1)
    if f["antenna"]:
        ctx.new_path()
        rrect(ctx, 42, -412, 10, 62, 5)
        paint((0.75, 0.80, 0.88), 3.5)
        ctx.new_path()
        ctx.arc(47, -418, 12, 0, 2 * math.pi)
        paint(GOLD, 3.5)

    # Helmet dome
    ctx.new_path()
    ctx.arc(0, -322, 68, 0, 2 * math.pi)
    paint(SUIT_W, 5.0)

    # Visor
    ctx.new_path()
    rrect(ctx, -46, -356, 92, 64, 28)
    paint(VISOR_C, 4.5)
    if not shadow:
        # Visor reflection
        ctx.new_path()
        ctx.move_to(-30, -344)
        ctx.curve_to(-12, -350, 12, -350, 24, -342)
        ctx.curve_to(12, -332, -10, -332, -30, -344)
        ctx.close_path()
        ctx.set_source_rgba(*VISOR_GL, 0.65)
        ctx.fill()

    if shadow:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)
    ctx.restore()


def draw_rocket(ctx, rx, ry, s, t):
    """Draw Rocket on launchpad with live pre-ignition steam & blast-off plume."""
    ctx.save()
    ctx.translate(rx, ry)
    ctx.scale(s, s)

    # Blast-off flame & smoke
    if t >= LAUNCH_T:
        fl = 1.0 + 0.18 * math.sin(t * 45)
        ctx.new_path()
        ctx.move_to(-32, 0)
        ctx.line_to(0, 175 * fl)
        ctx.line_to(32, 0)
        ctx.close_path()
        fill_outline(ctx, ORANGE, 3.5)
        ctx.new_path()
        ctx.move_to(-16, 0)
        ctx.line_to(0, 110 * fl)
        ctx.line_to(16, 0)
        ctx.close_path()
        ctx.set_source_rgb(*GOLD)
        ctx.fill()
    else:
        # Pre-ignition sparks / flicker at nozzle from t=0.0
        flick = 0.6 + 0.4 * math.sin(t * 28)
        ctx.new_path()
        ctx.move_to(-18, 0)
        ctx.line_to(0, 32 * flick)
        ctx.line_to(18, 0)
        ctx.close_path()
        ctx.set_source_rgba(*GOLD, 0.85)
        ctx.fill()

    # Side fins
    for sx in (-1, 1):
        ctx.new_path()
        ctx.move_to(sx * 44, -85)
        ctx.line_to(sx * 88, -10)
        ctx.line_to(sx * 44, -20)
        ctx.close_path()
        fill_outline(ctx, FLAG_RED, 4.5)

    # Nozzle
    ctx.new_path()
    rrect(ctx, -26, -24, 52, 26, 6)
    fill_outline(ctx, (0.35, 0.38, 0.46), 4.0)

    # Main body
    ctx.new_path()
    ctx.move_to(-46, -24)
    ctx.line_to(-46, -240)
    ctx.curve_to(-46, -320, -18, -368, 0, -390)
    ctx.curve_to(18, -368, 46, -320, 46, -240)
    ctx.line_to(46, -24)
    ctx.close_path()
    fill_outline(ctx, SUIT_W, 5.0)

    # Nose cone
    ctx.new_path()
    ctx.move_to(-34, -312)
    ctx.curve_to(-22, -356, -8, -378, 0, -390)
    ctx.curve_to(8, -378, 22, -356, 34, -312)
    ctx.close_path()
    fill_outline(ctx, FLAG_RED, 4.5)

    # Porthole window
    ctx.new_path()
    ctx.arc(0, -230, 26, 0, 2 * math.pi)
    fill_outline(ctx, VISOR_C, 4.5)
    ctx.new_path()
    ctx.arc(-7, -237, 8, 0, 2 * math.pi)
    ctx.set_source_rgba(*VISOR_GL, 0.75)
    ctx.fill()

    # Stripe
    ctx.new_path()
    rrect(ctx, -46, -120, 92, 24, 4)
    fill_outline(ctx, PACK_C, 4.0)
    ctx.restore()


# ----------------------------------------------------------------- layout
TOP_CARD = (60, 290, 960, 560)
CARDS = [(40, 885, 490, 385), (550, 885, 490, 385), (40, 1295, 490, 385), (550, 1295, 490, 385)]
CARD_COL = [(1.00, 0.58, 0.15), (0.62, 0.38, 0.92), (0.20, 0.58, 0.96), (0.95, 0.28, 0.45)]
SHS = 0.72


def card_astro_pos(i):
    x, y, w, h = CARDS[i]
    return x + w / 2 + 24, y + h - 14


def draw_cards(ctx, t):
    # Top card: Space launchpad scene
    x, y, w, h = TOP_CARD
    ctx.save()
    ctx.new_path()
    rrect(ctx, x, y, w, h, 28)
    ctx.clip()

    # Deep twilight space gradient
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgb(0.0, 0.06, 0.09, 0.22)
    g.add_color_stop_rgb(0.65, 0.14, 0.20, 0.42)
    g.add_color_stop_rgb(1.0, 0.26, 0.28, 0.46)
    ctx.set_source(g)
    ctx.paint()

    # Camera shake right at blast-off
    if LAUNCH_T <= t < LAUNCH_T + 1.2:
        amp = 10 * (1.0 - (t - LAUNCH_T) / 1.2)
        ctx.translate(amp * math.sin(t * 60), amp * math.cos(t * 53))

    # Twinkling stars
    for sx, sy, sr in [(130, 360, 4), (240, 430, 3), (500, 350, 4), (860, 370, 5), (930, 490, 4), (790, 430, 3)]:
        tw = 0.5 + 0.5 * math.sin(t * 4.5 + sx)
        ctx.new_path()
        ctx.arc(sx, sy, sr * (0.7 + 0.4 * tw), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 0.85, 0.45 + 0.5 * tw)
        ctx.fill()

    # Crescent moon
    ctx.new_path()
    ctx.arc(x + w - 120, y + 105, 48, 0, 2 * math.pi)
    ctx.set_source_rgb(1.0, 0.94, 0.72)
    ctx.fill()
    ctx.new_path()
    ctx.arc(x + w - 102, y + 95, 42, 0, 2 * math.pi)
    ctx.set_source_rgb(0.09, 0.13, 0.28)
    ctx.fill()

    # Launchpad gantry tower (left of rocket)
    ctx.new_path()
    rrect(ctx, x + 95, y + 120, 44, h - 170, 6)
    fill_outline(ctx, (0.45, 0.50, 0.60), 4.0)
    # Crossbars
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(3.5)
    for gy in range(y + 160, y + h - 70, 60):
        ctx.move_to(x + 95, gy)
        ctx.line_to(x + 139, gy + 45)
        ctx.move_to(x + 139, gy)
        ctx.line_to(x + 95, gy + 45)
    ctx.stroke()

    # Rocket position (vibrates before launch, shoots up at LAUNCH_T)
    if t < LAUNCH_T:
        vib = 2.5 * math.sin(t * 50) if t > 4.0 else 0.0
        ry = y + h - 55
    else:
        u = t - LAUNCH_T
        vib = 0.0
        ry = (y + h - 55) - 950 * (u ** 1.7)
    draw_rocket(ctx, x + 245 + vib, ry, 1.05, t)

    # Launchpad floor
    ctx.new_path()
    ctx.rectangle(x, y + h - 55, w, 60)
    fill_outline(ctx, (0.38, 0.42, 0.52), 4.0)

    # Live exhaust steam / smoke puffs on pad (from t=0.0, huge billowing cloud at launch)
    smoke_n = 14 if t >= LAUNCH_T else 6
    smoke_alpha = clamp(1.0 - max(0.0, t - (LAUNCH_T + 2.2)) / 1.5)
    for k in range(smoke_n):
        phase = (t * (1.8 if t >= LAUNCH_T else 0.9) + k * 0.37) % 1.0
        sx = x + 245 + math.sin(k * 2.1 + t * 2.0) * (180 if t >= LAUNCH_T else 65) * phase
        sy = y + h - 42 - phase * (95 if t >= LAUNCH_T else 28)
        sr = (24 + 56 * phase) if t >= LAUNCH_T else (14 + 22 * phase)
        ctx.new_path()
        ctx.arc(sx, sy, sr, 0, 2 * math.pi)
        ctx.set_source_rgba(0.95, 0.96, 1.0, (1.0 - phase) * 0.72 * smoke_alpha)
        ctx.fill()

    # Astronaut standing proudly on the right side of the launchpad
    bob = 4 * math.sin(t * 3.0)
    astronaut(ctx, x + 650, y + h - 48 + bob, 1.02, FULL)

    ctx.restore()

    # Top card crisp border
    ctx.new_path()
    rrect(ctx, x, y, w, h, 28)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(6)
    ctx.stroke()

    # 4 shadow cards
    for i, (cx, cy, cw, ch) in enumerate(CARDS):
        res = None
        if t >= CHECK_T[i] + 0.45:
            res = i == ANSWER
        ok_glow = res is True
        ctx.new_path()
        rrect(ctx, cx, cy, cw, ch, 24)
        fill_outline(ctx, (0.93, 0.94, 0.96) if not ok_glow else (0.78, 0.98, 0.80), 6)
        if ok_glow:
            ctx.new_path()
            rrect(ctx, cx - 6, cy - 6, cw + 12, ch + 12, 28)
            ctx.set_source_rgba(*GREEN, 0.65 + 0.3 * math.sin(t * 6))
            ctx.set_line_width(10)
            ctx.stroke()

        px, py = card_astro_pos(i)
        astronaut(ctx, px, py, SHS, SHADOWS[i], shadow=True, alpha=0.95)

        # Astronaut overlaid on shadow during check
        u = (t - CHECK_T[i]) / CHECK_LEN
        if 0 <= u < 1.0 or (i == ANSWER and CHECK_T[i] <= t < PROMPT_T):
            a = ease(u / 0.28) * (1 if i == ANSWER else ease((1 - u) / 0.22)) * 0.58
            ctx.push_group()
            astronaut(ctx, px, py - 45 * (1 - ease(u / 0.28)), SHS, FULL)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)

        # Number badge
        ctx.new_path()
        ctx.arc(cx + 48, cy + 48, 36, 0, 2 * math.pi)
        fill_outline(ctx, CARD_COL[i], 5)
        text(ctx, str(i + 1), cx + 48, cy + 50, 48, WHITE, stroke=INK, sw=6)

        # Verdict marks
        if res is not None:
            k = ease_out_back((t - CHECK_T[i] - 0.45) / 0.28)
            if res:
                ctx.save()
                ctx.translate(cx + cw - 56, cy + 54)
                ctx.scale(k, k)
                ctx.new_path()
                ctx.arc(0, 0, 38, 0, 2 * math.pi)
                fill_outline(ctx, GREEN, 5)
                ctx.move_to(-17, 2)
                ctx.line_to(-4, 15)
                ctx.line_to(19, -13)
                ctx.set_source_rgb(1, 1, 1)
                ctx.set_line_width(9)
                ctx.stroke()
                ctx.restore()
            else:
                (dx, dy), label = DIFF[i]
                ring_x, ring_y = px + dx * SHS, py + dy * SHS
                ctx.new_path()
                ctx.arc(ring_x, ring_y, 40 * k, 0, 2 * math.pi)
                ctx.set_source_rgb(*RED)
                ctx.set_line_width(8)
                ctx.stroke()

                ctx.save()
                ctx.translate(cx + cw - 56, cy + 54)
                ctx.scale(k, k)
                ctx.new_path()
                ctx.arc(0, 0, 38, 0, 2 * math.pi)
                fill_outline(ctx, RED, 5)
                ctx.set_source_rgb(1, 1, 1)
                ctx.set_line_width(9)
                for sx in (-1, 1):
                    ctx.move_to(-14 * sx, -14)
                    ctx.line_to(14 * sx, 14)
                ctx.stroke()
                ctx.restore()
                text(ctx, label, cx + cw / 2 + 6, cy + 48, 28 * k, RED, stroke=WHITE, sw=7)


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def header(ctx, t):
    if t < LAUNCH_T:
        # Blinking warning bar + title
        blink = 0.5 + 0.5 * math.sin(t * 10.0)
        bar_col = (0.95, 0.20 + 0.25 * blink, 0.24)
        hl(ctx, 540, 88, 920, 88, col=bar_col)
        left = LAUNCH_T - t
        secs = min(7, max(1, math.ceil(left)))
        text(ctx, f"LAUNCH IN {secs} SECONDS!", 540, 88, 62, WHITE, stroke=INK, sw=7)

        text(ctx, "WHICH SHADOW MATCHES?", 540, 194, 58, GOLD, stroke=INK, sw=7)

        # Countdown ring on right
        cx, cy, r = 985, 194, 52
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, WHITE, 5)
        ctx.new_path()
        ctx.arc(cx, cy, r - 9, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / LAUNCH_T)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(11)
        ctx.stroke()
        text(ctx, str(secs), cx, cy + 3, 52, INK)
    elif t < ANS_T:
        hl(ctx, 540, 88, 760, 92, col=ORANGE)
        text(ctx, "BLAST OFF! CHECKING...", 540, 88, 64, WHITE, stroke=INK, sw=7)
        text(ctx, "DID YOU SPOT THE MATCH?", 540, 194, 48, GOLD, stroke=INK, sw=6)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        hl(ctx, 540, 88, 840 * k, 96, col=(0.55, 0.95, 0.60))
        text(ctx, "SHADOW 3 IS CORRECT!", 540, 88, 70 * k, INK)
        text(ctx, "ONLY 1% CAUGHT THE STRAP!", 540, 194, 46, WHITE, stroke=INK, sw=6,
             alpha=clamp((t - ANS_T - 0.25) / 0.3))
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        hl(ctx, 540, 88, 840 * k * pulse, 96)
        text(ctx, "WHICH ONE DID YOU PICK?", 540, 88, 66 * k * pulse, INK)
        text(ctx, "1, 2, 3 OR 4? COMMENT!", 540, 194, 50, GOLD, stroke=INK, sw=6,
             alpha=clamp((t - PROMPT_T - 0.15) / 0.3))
    ln.brand_badge(ctx, x=24, y=150, d=82)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    draw_cards(ctx, t)
    header(ctx, t)


_FIRST = []


def draw_frame(ctx, t):
    draw_raw(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.12)))


# ----------------------------------------------------------------- audio
def build_audio(path):
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    win = CHECK_T[ANSWER] + 0.45
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=26,
                    breaks=[(win - 0.30, win + 0.20)], build=(5.0, LAUNCH_T))
    put(bed, 0, 0.5)

    # 7-second countdown ticks (pitch rises on last 3 seconds)
    for k in range(7):
        freq = 1000 if k < 4 else 1400
        put(tone([freq], 0.10, 30, 0.26), 0.05 + k)

    # Rocket blast-off rumble at t=7.0
    rumble = noise(1.6, 60, 99) * np.linspace(1.0, 0.1, int(SR * 1.6)) * 0.55
    put(rumble, LAUNCH_T)

    for i, ct in enumerate(CHECK_T):
        sw = noise(0.28, 30, i) * np.linspace(0, 1, int(SR * 0.28)) * 0.24
        put(sw, ct)
        if i == ANSWER:
            for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
                put(tone([f], 0.65, 5, 0.32), win + j * 0.07)
        else:
            put(tone([220, 233], 0.28, 8, 0.42), ct + 0.45)

    put(tone([784, 988, 1175], 1.0, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [
        ("p00_first", 0.0),
        ("p01_count", 3.5),
        ("p02_launch", 7.3),
        ("p03_check2", 9.0),
        ("p04_answer", 12.5),
        ("p05_prompt", 14.8),
        ("p06_loop", 16.9),
    ]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    if preview:
        print("previews in", OUT)
        return
    wav = os.path.join(OUT, "audio.wav")
    build_audio(wav)
    mp4 = os.path.join(OUT, NAME + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = int(DUR * FPS)
    for f in range(total):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
        if f % 150 == 0:
            print(f"frame {f}/{total}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
