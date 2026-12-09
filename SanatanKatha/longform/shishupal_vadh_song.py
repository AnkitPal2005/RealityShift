"""Shishupal Vadh (Rajsooya Yagya) — 1920x1080 Animated Music Video synced to uploaded song (192.80s).

Usage:
  python longform/shishupal_vadh_song.py --preview   # fast 4x4 sheet + 1280x720 thumbnail
  python longform/shishupal_vadh_song.py             # full 192.80s 1920x1080@30fps render
"""

import math
import subprocess
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

import core.devta as dv
from core.engine import clamp, ease_out_cubic, hexc, lerp, rgba, rrect, text, text_width
from longform.mahabharat_3_shrap import (
    _adult_head,
    _anat_arm,
    _anat_leg,
    _grad_poly,
    _poly_ink,
    adult_krishna,
    warrior_char,
)

W, H = 1920, 1080
FPS = 30
DURATION = 192.80

SONG_PATH = _ROOT / "output" / "work" / "shishupal_vadh_song" / "files" / "song.mp3"
OUT_DIR = _ROOT / "output" / "longform"
OUT_MP4 = OUT_DIR / "shishupal_vadh_song.mp4"
OUT_THUMB = OUT_DIR / "shishupal_vadh_song_thumb.png"
OUT_SHEET = _ROOT / "output" / "preview" / "shishupal_vadh_song_sheet.png"

GOLD = hexc("#FFC845")
CYAN = hexc("#5CE1E6")
RED = hexc("#FF6B6B")
WHITE = (0.97, 0.97, 0.99)

HOT = {
    "KRISHNA": CYAN, "SHRI": CYAN, "SUDARSHAN": GOLD, "CHAKRA": GOLD,
    "SHISHUPAL": RED, "CHEDI": RED, "AHANKAR": RED, "APMAAN": RED,
    "SHANKHNAAD": RED, "ANT": RED,
    "DHARM": GOLD, "VIJAY": GOLD, "JYOTI": GOLD, "JAI": GOLD,
    "RAJSOOYA": GOLD, "YAGYA": GOLD, "KSHAMA": CYAN, "SAU": GOLD,
}

# Exact synced lyrics mapped from Whisper timestamps (start, end, Roman Hindi line)
LYRICS = [
    (1.25, 3.25, "DHEEMI SHANKH DHWANI,"),
    (3.25, 6.20, "MANDIR KI GHANTIYAAN..."),
    (7.45, 9.60, "KURU SABHA MEIN SAJA THA,"),
    (9.60, 12.10, "EK MAHAAN AAYOJAN."),
    (13.90, 16.65, "RAJSOOYA YAGYA MEIN GOONJ RAHA THA,"),
    (16.65, 19.00, "SHRI KRISHNA KA NAAM."),
    (20.25, 22.95, "LEKIN USI SABHA MEIN KHADA THA,"),
    (22.95, 25.60, "EK AISA INSAAN..."),
    (27.15, 29.80, "JISKE HRIDAY MEIN BHARA THA,"),
    (30.90, 33.10, "AHANKAR AUR APMAAN."),
    (36.20, 38.60, "WO THA CHEDI NARESH..."),
    (39.70, 41.20, "SHISHUPAL!"),
    (44.20, 45.45, "ARE KRISHNA!"),
    (45.45, 47.80, "TU KHUD KO BHAGWAN BATATA HAI,"),
    (47.80, 50.30, "GWALON KE BEECH REHKAR JAG KO SIKHATA HAI!"),
    (50.30, 52.80, "NA KOI RAJA NA KOI SINGHASAN,"),
    (52.80, 55.30, "PHIR KYUN TUJHE MILA SABSE BADA AASAN?"),
    (55.30, 57.70, "NA TERI SENA, NA TERA RAAJ,"),
    (57.70, 60.20, "PHIR KYUN TERA HOTA HAI ITNA SAMMAN AAJ?"),
    (60.20, 62.45, "SABHA MEIN BAITHE HAIN BADE BADE VEER,"),
    (62.45, 65.10, "PHIR TUJHMEIN AISA KYA HAI BATA DE TASVEER!"),
    (65.10, 66.80, "MAIN CHEDI KA RAJA MERA OONCHA ABHIMAN,"),
    (66.80, 69.85, "MERE AAGE JHUKE YE DHARTI AUR AASMAN!"),
    (69.85, 72.15, "NA TERI CHETAVANI NA TERA SAMMAN,"),
    (72.15, 75.10, "AAJ ISI SABHA MEIN POOCHHUNGA TERA PRAMAAN!"),
    (84.50, 87.00, "SHISHUPAL TERE SHABDON MEIN AHANKAR HAI,"),
    (87.00, 89.70, "TERE MANN MEIN BHARA HUA ANDHKAR HAI."),
    (89.70, 91.60, "MAINE HAR BAAR TUJHE KSHAMA KIYA,"),
    (91.60, 94.05, "TERI MATA KO DIYA VACHAN POORA KIYA."),
    (94.05, 96.55, "SAU APRAADH TAK KSHAMA RAHEGI,"),
    (96.55, 98.95, "USKE BAAD TERI RAAH ALAG HOGI!"),
    (98.95, 101.95, "SAU APRAADH! YE KAISI BAAT? KAUN KAREGA MUJHSE HISAAB?"),
    (101.95, 104.60, "MAIN NAHI DARTA TERE NAAM SE NA TERE KISI BHI KAAM SE!"),
    (104.60, 106.40, "TU KYA SAMJHE KHUD KO MAHAAN?"),
    (106.40, 108.75, "MAIN HOON CHEDI KA RAJA, MERI PEHCHAAN!"),
    (108.75, 111.10, "TERI YE SHAKTI MUJHE DARATI NAHI,"),
    (111.10, 113.60, "TERI YE CHETAVANI MUJHE JHUKATI NAHI!"),
    (114.50, 116.20, "HEY SHISHUPAL!"),
    (117.15, 119.70, "KSHAMA KO MERI KAMZORI MAT SAMAJHNA."),
    (121.40, 123.50, "DHARM KI MARYADA MEIN REHKAR,"),
    (124.40, 127.00, "MAINE TERE HAR APRAADH KO SAHA HAI."),
    (127.85, 131.20, "LEKIN JAB AHANKAR SEEMA PAAR KAR JAATA HAI,"),
    (131.85, 135.65, "TAB USKA ANT NISHCHIT HO JAATA HAI."),
    (135.65, 138.20, "NA JHUKUNGA, NA RUKUNGA,"),
    (138.20, 140.65, "TERE SAAMNE KABHI NA JHUKUNGA!"),
    (140.65, 142.50, "TU CHAHE JITNA DIKHA LE BAL,"),
    (142.50, 145.25, "MAIN NAHI MAANUNGA TUJHE BHAGWAN AAJ KAL!"),
    (145.25, 146.90, "SHANKHNAAD!"),
    (147.60, 150.15, "AUR PHIR SHRI KRISHNA NE,"),
    (150.15, 153.00, "APNA SUDARSHAN CHAKRA UTHAYA."),
    (153.60, 156.35, "EK KSHAN MEIN SHISHUPAL KA ANT HUA,"),
    (156.35, 160.20, "AUR USKE SHAREER SE NIKLI DIVYA JYOTI,"),
    (161.00, 163.80, "SHRI KRISHNA MEIN SAMA GAYI."),
    (165.15, 169.60, "AHANKAR CHAHE KITNA BHI BADA KYUN NA HO,"),
    (170.85, 174.10, "ANT MEIN DHARM KI HI VIJAY HOTI HAI."),
    (175.00, 180.50, "JAI SHRI KRISHNA!"),
]


# =============================================================================
# Custom Shishupal 7-Head Royal Warrior Rig (feet at y=0, crown at y=-960)
# =============================================================================
def shishupal_char(ctx, x, y, s, t, pose="stand", mood="angry", flip=False, alpha=1.0):
    """Chedi Naresh Shishupal: crimson-black royal armor, golden mukut, mace."""
    if alpha <= 0.01:
        return

    def _draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)

        skin = hexc("#D89E72")
        hair_c = hexc("#1B1418")
        armor_top = hexc("#8E161E")
        armor_bot = hexc("#3B0A0E")
        dhoti_top = hexc("#2B1116")
        dhoti_bot = hexc("#14070A")
        gold = hexc("#E8B948")

        bob = math.sin(t * 3.2) * 4.0 if pose in ("stand", "taunt", "point") else math.sin(t * 7.0) * 6.0
        if pose == "hit":
            bob = 14.0

        # Legs (feet at y = -14)
        for sx in (-34, 34):
            _anat_leg(ctx, sx, -430, sx + (4 if sx > 0 else -4), -230, sx + (6 if sx > 0 else -6), -14, skin)

        # Royal Dhoti
        _grad_poly(
            ctx,
            [(-66, -445), (66, -445), (76, -135), (-76, -135)],
            dhoti_top, dhoti_bot, 0, -445, 0, -135, k=0.1,
        )
        dv.line(ctx, [(-72, -148), (72, -148)], gold, 8)

        # Torso armor
        _grad_poly(
            ctx,
            [(-92, -700 + bob), (-40, -726 + bob), (40, -726 + bob), (92, -700 + bob),
             (64, -445 + bob), (-64, -445 + bob)],
            armor_top, armor_bot, -50, -720 + bob, 60, -445 + bob, k=0.1,
        )
        # Golden chest kavach & ruby
        _poly_ink(ctx, [(-64, -695 + bob), (0, -610 + bob), (64, -695 + bob),
                        (48, -560 + bob), (-48, -560 + bob)], hexc("#C48F28"), w=2.5)
        dv.circle(ctx, 0, -625 + bob, 14, hexc("#FF4040"))
        dv.line(ctx, [(-64, -445 + bob), (64, -445 + bob)], gold, 14)

        # Arms & poses (shoulders at +-90, -688)
        Ls, Rs = (-90, -688 + bob), (90, -688 + bob)
        if pose == "point":
            _anat_arm(ctx, *Ls, -120, -565 + bob, -104, -455 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
            _anat_arm(ctx, *Rs, 178, -695 + bob, 265, -705 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
        elif pose == "shout":
            _anat_arm(ctx, *Ls, -155, -760 + bob, -190, -845 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
            _anat_arm(ctx, *Rs, 155, -760 + bob, 190, -845 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
        elif pose == "mace":
            _anat_arm(ctx, *Ls, -120, -565 + bob, -104, -455 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
            _anat_arm(ctx, *Rs, 148, -610 + bob, 185, -720 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
            ctx.save()
            ctx.translate(190, -720 + bob)
            ctx.rotate(-0.32 + math.sin(t * 5.0) * 0.08)
            _poly_ink(ctx, [(-6, 45), (6, 45), (9, -155), (-9, -155)], gold, w=2.0)
            dv.circle(ctx, 0, -175, 36, hexc("#9E7B2F"))
            dv.circle(ctx, 0, -175, 22, hexc("#FF5252"))
            ctx.restore()
        elif pose == "hit":
            _anat_arm(ctx, *Ls, -155, -620 + bob, -210, -520 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
            _anat_arm(ctx, *Rs, 155, -620 + bob, 210, -520 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
        else:  # stand / taunt
            _anat_arm(ctx, *Ls, -118, -565 + bob, -102, -455 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)
            _anat_arm(ctx, *Rs, 128, -590 + bob, 108, -485 + bob, skin, w_top=24, w_mid=18, w_wrist=12, sleeve_col=armor_top)

        # Head (7-head coordinate system: _adult_head draws around y=-750..-886)
        ctx.save()
        ctx.translate(0, bob)
        _adult_head(ctx, t, skin, hair_c, mood=mood, tilak=True, beard=True, iris=hexc("#3B1B12"))
        _grad_poly(ctx, [(-46, -858), (-36, -928), (0, -968), (36, -928), (46, -858)],
                   hexc("#FFE082"), gold, 0, -968, 0, -858, k=0.08)
        dv.circle(ctx, 0, -906, 10, hexc("#E53935"))
        ctx.restore()

        ctx.restore()

    dv.group(ctx, alpha, _draw)


# =============================================================================
# 1920x1080 Rajsooya Yagya Sabha & Cosmic Backgrounds
# =============================================================================
def _sabha_bg(ctx, t, mood="warm", beat=0.0):
    """Grand 1920x1080 Rajsooya Yagya Sabha hall with marble pillars, havan fire, and hanging bells."""
    g = cairo.LinearGradient(0, 0, 0, H)
    if mood == "warm":
        stops = ((0.0, "#1D110A"), (0.45, "#4E2A14"), (0.78, "#7D4822"), (1.0, "#321A0D"))
    elif mood == "tense":
        stops = ((0.0, "#0D0814"), (0.45, "#2C1018"), (0.78, "#4A181C"), (1.0, "#1C0B0E"))
    else:  # cosmic
        stops = ((0.0, "#05081A"), (0.48, "#161B48"), (0.82, "#2A1F4D"), (1.0, "#0E0C24"))
    for at, col in stops:
        g.add_color_stop_rgb(at, *hexc(col))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Distant golden archways
    arch_c = hexc("#8D5B2B") if mood == "warm" else (hexc("#5A2428") if mood == "tense" else hexc("#2E3A78"))
    for ax in (320, 640, 960, 1280, 1600):
        rgba(ctx, arch_c, 0.35)
        ctx.arc(ax, 380, 140, math.pi, 0)
        ctx.line_to(ax + 140, 790)
        ctx.line_to(ax - 140, 790)
        ctx.close_path()
        ctx.fill()

    # Marble pillars
    p_top = hexc("#D7A96B") if mood == "warm" else (hexc("#6D3B3E") if mood == "tense" else hexc("#3F4E8C"))
    p_bot = hexc("#5C3718") if mood == "warm" else (hexc("#261014") if mood == "tense" else hexc("#141936"))
    for px in (110, 480, 1440, 1810):
        _grad_poly(ctx, [(px - 42, 40), (px + 42, 40), (px + 48, 820), (px - 48, 820)],
                   p_top, p_bot, px, 40, px, 820, sw=2.0)
        # Pillar base & cap
        rrect(ctx, px - 58, 790, 116, 36, 6)
        rgba(ctx, GOLD, 0.45)
        ctx.fill()

    # Marble floor
    fg = cairo.LinearGradient(0, 810, 0, H)
    fg.add_color_stop_rgb(0, *hexc("#3A2012" if mood != "cosmic" else "#161B3E"))
    fg.add_color_stop_rgb(1, *hexc("#180C06" if mood != "cosmic" else "#070918"))
    ctx.set_source(fg)
    ctx.rectangle(-80, 810, W + 160, H - 810 + 80)
    ctx.fill()

    # Subtle floor perspective lines
    rgba(ctx, GOLD, 0.14)
    ctx.set_line_width(2)
    for lx in range(-400, W + 500, 240):
        ctx.move_to(960 + (lx - 960) * 0.45, 810)
        ctx.line_to(lx, H)
        ctx.stroke()

    # Hanging temple bells (swaying gently)
    for bx, blen in ((300, 140), (1620, 140), (960, 105)):
        sway = math.sin(t * 2.2 + bx) * 0.08
        ctx.save()
        ctx.translate(bx, 0)
        ctx.rotate(sway)
        dv.line(ctx, [(0, 0), (0, blen)], GOLD, 4)
        _poly_ink(ctx, [(-24, blen + 36), (24, blen + 36), (14, blen), (-14, blen)], GOLD, w=2.0)
        dv.circle(ctx, 0, blen + 40, 6, hexc("#FFE082"))
        ctx.restore()

    # Sacred Havan Kund in center background (unless cosmic)
    if mood != "cosmic":
        hx, hy = 960, 795
        dv.glow(ctx, hx, hy - 50, 220 + 25 * beat, hexc("#FF8F00"), 0.35 + 0.12 * beat)
        _poly_ink(ctx, [(hx - 90, hy + 20), (hx + 90, hy + 20), (hx + 68, hy - 12), (hx - 68, hy - 12)],
                  hexc("#7A3E1D"), w=2.0)
        # Animated flames
        for fi in range(-2, 3):
            fx = hx + fi * 22
            fh = 55 + 22 * math.sin(t * 9.0 + fi * 1.4) + 15 * beat
            _poly_ink(ctx, [(fx - 14, hy - 12), (fx, hy - 12 - fh), (fx + 14, hy - 12)],
                      hexc("#FF9800" if fi % 2 == 0 else "#FFD54F"), w=0.0)


def _particles(ctx, t, color, count=24, upward=True):
    """Floating golden embers / petals across 1920x1080."""
    for i in range(count):
        seed = (i * 137.5) % 1000
        px = ((seed * 3.7 + t * (28 + (i % 5) * 9)) % (W + 80)) - 40
        py = (H - ((seed * 2.3 + t * (45 + (i % 4) * 14)) % (H + 60))) if upward else (
            (seed * 2.3 + t * (55 + (i % 4) * 14)) % (H + 60)
        )
        r = 3.0 + (i % 4) * 1.5
        a = 0.25 + 0.35 * (0.5 + 0.5 * math.sin(t * 3.0 + i))
        dv.circle(ctx, px, py, r, color, a)


def _draw_caption(ctx, T):
    """Synced Roman Hindi caption at bottom safe zone with keyword highlighting."""
    line_txt = None
    for s, e, txt in LYRICS:
        if s <= T <= e:
            line_txt = txt
            break
    if not line_txt:
        return

    words = line_txt.split()
    fsize = 44
    space_w = fsize * 0.30
    widths = [text_width(ctx, w, fsize, font="Impact", bold=False) for w in words]
    total_w = sum(widths) + space_w * max(0, len(words) - 1)
    if total_w > 1680:
        scale = 1680 / total_w
        fsize = int(fsize * scale)
        space_w = fsize * 0.30
        widths = [text_width(ctx, w, fsize, font="Impact", bold=False) for w in words]
        total_w = sum(widths) + space_w * max(0, len(words) - 1)

    pad_x = 34
    box_w = total_w + pad_x * 2
    bx = (W - box_w) / 2
    by = 978
    rrect(ctx, bx, by, box_w, 68, 16)
    rgba(ctx, (0.04, 0.03, 0.06), 0.78)
    ctx.fill()
    rrect(ctx, bx, by, box_w, 68, 16)
    rgba(ctx, GOLD, 0.55)
    ctx.set_line_width(2.5)
    ctx.stroke()

    cx = (W - total_w) / 2
    cy = 1026
    for w, ww in zip(words, widths):
        clean = w.strip(",.!?:;")
        col = HOT.get(clean, WHITE)
        text(ctx, w, cx + ww / 2, cy, fsize, col, font="Impact", bold=False, stroke=(0, 0, 0), stroke_w=5)
        cx += ww + space_w


def _sudarshan(ctx, x, y, r, t, a=1.0):
    """Spinning 12-blade golden Sudarshan Chakra with divine radial glow."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    dv.glow(ctx, 0, 0, r * 1.9, GOLD, 0.55 * a)
    ctx.rotate(t * 4.0)
    # Outer serrated blades
    n = 12
    for i in range(n):
        ang = i * math.tau / n
        ctx.save()
        ctx.rotate(ang)
        _poly_ink(ctx, [(r * 0.65, -r * 0.10), (r * 1.05, 0), (r * 0.65, r * 0.14)], GOLD, w=1.6)
        ctx.restore()
    rgba(ctx, GOLD, 0.95 * a)
    ctx.set_line_width(max(3.0, r * 0.08))
    ctx.arc(0, 0, r * 0.72, 0, math.tau)
    ctx.stroke()
    rgba(ctx, hexc("#FFF59D"), 0.85 * a)
    ctx.set_line_width(max(2.0, r * 0.04))
    ctx.arc(0, 0, r * 0.44, 0, math.tau)
    ctx.stroke()
    for i in range(6):
        ang = i * math.tau / 6
        dv.line(ctx, [(0, 0), (math.cos(ang) * r * 0.70, math.sin(ang) * r * 0.70)], GOLD, max(2.0, r * 0.05))
    dv.circle(ctx, 0, 0, r * 0.16, WHITE, a)
    ctx.restore()


# =============================================================================
# Master Frame Renderer (0.00 -> 192.80s)
# =============================================================================
def draw_frame(ctx, T):
    # Subtle beat pulse for rap/climax sections
    beat = 0.0
    if (44.0 <= T <= 75.5) or (84.0 <= T <= 114.0) or (135.0 <= T <= 147.0) or (175.0 <= T <= 192.8):
        beat = max(0.0, math.sin(T * 10.5)) ** 4

    # Camera shake on heavy drops
    sx = sy = 0.0
    if (135.5 <= T <= 146.5) or (153.5 <= T <= 155.2):
        amp = 10.0 if T >= 153.5 else 4.5
        sx = math.sin(T * 43.0) * amp
        sy = math.cos(T * 37.0) * amp * 0.7

    ctx.save()
    ctx.translate(sx, sy)

    # 1. Opening Rajsooya Sabha (0 - 13.5s)
    if T < 13.5:
        u = clamp(T / 13.5)
        ctx.save()
        sc = lerp(1.0, 1.08, u)
        ctx.translate(W / 2, H / 2)
        ctx.scale(sc, sc)
        ctx.translate(-W / 2, -H / 2)
        _sabha_bg(ctx, T, mood="warm", beat=0.2)
        warrior_char(ctx, 440, 865, 0.70, T, who="yudhishthir", pose="namaste")
        warrior_char(ctx, 1480, 865, 0.70, T, who="arjun", pose="stand", flip=True)
        _particles(ctx, T, GOLD, 22, upward=True)
        ctx.restore()

    # 2. Krishna Honoured in Rajsooya Yagya (13.5 - 20.0s)
    elif T < 20.0:
        _sabha_bg(ctx, T, mood="warm", beat=0.3)
        dv.glow(ctx, 960, 520, 360, GOLD, 0.45)
        adult_krishna(ctx, 960, 855, 0.74, T, pose="bless", face="sundar")
        warrior_char(ctx, 480, 865, 0.70, T, who="yudhishthir", pose="namaste")
        warrior_char(ctx, 1440, 865, 0.70, T, who="bhishma", pose="namaste", flip=True)
        _particles(ctx, T, GOLD, 30, upward=False)

    # 3. Shishupal Enters with Arrogance (20.0 - 43.5s)
    elif T < 43.5:
        u = clamp((T - 20.0) / 23.5)
        _sabha_bg(ctx, T, mood="tense", beat=0.15)
        adult_krishna(ctx, 480, 860, 0.72, T, pose="stand", face="sundar")
        sx_pos = lerp(1650, 1380, ease_out_cubic(clamp(u * 2.2)))
        dv.glow(ctx, sx_pos, 520, 260, RED, 0.28)
        shishupal_char(ctx, sx_pos, 865, 0.72, T, pose="taunt" if T > 35 else "stand", mood="angry", flip=True)
        _particles(ctx, T, hexc("#FF7043"), 18, upward=True)

    # 4. Shishupal Rap Verse 1 (43.5 - 75.5s)
    elif T < 75.5:
        _sabha_bg(ctx, T, mood="tense", beat=beat)
        if int((T - 43.5) / 8.0) % 2 == 0:
            adult_krishna(ctx, 480, 860, 0.72, T, pose="stand", face="sundar")
            dv.glow(ctx, 1380, 520, 290 + 40 * beat, RED, 0.32)
            p = "point" if int(T * 0.5) % 2 == 0 else "shout"
            shishupal_char(ctx, 1380, 865, 0.72, T, pose=p, mood="angry", flip=True)
        else:
            dv.glow(ctx, 960, 500, 420 + 50 * beat, RED, 0.35)
            shishupal_char(ctx, 960, 920, 0.84, T, pose="mace" if T > 65 else "shout", mood="angry", flip=False)
        _particles(ctx, T, hexc("#FF5252"), 26, upward=True)

    # 5. Flute Interlude (75.5 - 84.2s)
    elif T < 84.2:
        _sabha_bg(ctx, T, mood="cosmic", beat=0.1)
        dv.glow(ctx, 960, 500, 440, CYAN, 0.38)
        adult_krishna(ctx, 960, 900, 0.80, T, pose="bless", face="sundar")
        _particles(ctx, T, GOLD, 28, upward=False)

    # 6. Krishna's 100-Crime Warning (84.2 - 99.0s)
    elif T < 99.0:
        _sabha_bg(ctx, T, mood="cosmic", beat=beat * 0.6)
        dv.glow(ctx, 500, 520, 340, CYAN, 0.40)
        adult_krishna(ctx, 500, 860, 0.73, T, pose="bless", face="sundar")
        shishupal_char(ctx, 1380, 865, 0.72, T, pose="taunt", mood="angry", flip=True)
        _particles(ctx, T, CYAN, 22, upward=True)

    # 7. Shishupal Defiance Rap 2 (99.0 - 114.0s)
    elif T < 114.0:
        _sabha_bg(ctx, T, mood="tense", beat=beat)
        dv.glow(ctx, 960, 500, 400 + 50 * beat, RED, 0.38)
        shishupal_char(ctx, 960, 920, 0.84, T, pose="mace" if T > 106 else "shout", mood="angry", flip=True)
        _particles(ctx, T, RED, 28, upward=True)

    # 8. Krishna Final Warning (114.0 - 135.5s)
    elif T < 135.5:
        u = clamp((T - 114.0) / 21.5)
        _sabha_bg(ctx, T, mood="cosmic", beat=0.25)
        dv.glow(ctx, 960, 500, 460 + 80 * u, GOLD, 0.42 + 0.18 * u)
        adult_krishna(ctx, 960, 900, 0.80, T, pose="bless", face="sundar")
        _particles(ctx, T, GOLD, 30, upward=True)

    # 9. Shishupal Shankhnaad (135.5 - 147.0s)
    elif T < 147.0:
        _sabha_bg(ctx, T, mood="tense", beat=beat)
        adult_krishna(ctx, 460, 860, 0.72, T, pose="stand", face="sundar")
        dv.glow(ctx, 1380, 520, 360 + 60 * beat, RED, 0.45)
        shishupal_char(ctx, 1380, 865, 0.74, T, pose="shout", mood="angry", flip=True)
        _particles(ctx, T, RED, 34, upward=True)

    # 10. Sudarshan Chakra Rises (147.0 - 153.5s)
    elif T < 153.5:
        u = clamp((T - 147.0) / 6.5)
        _sabha_bg(ctx, T, mood="cosmic", beat=0.7)
        dv.glow(ctx, 520, 500, 420, GOLD, 0.65)
        adult_krishna(ctx, 520, 860, 0.74, T, pose="bless", face="sundar")
        _sudarshan(ctx, 680, 390, 78 + 30 * u, T * 2.5, a=1.0)
        shishupal_char(ctx, 1400, 865, 0.72, T, pose="hit", mood="angry", flip=True)
        _particles(ctx, T, GOLD, 36, upward=True)

    # 11. Shishupal Vadh Impact (153.5 - 160.5s)
    elif T < 160.5:
        u = clamp((T - 153.5) / 7.0)
        _sabha_bg(ctx, T, mood="cosmic", beat=0.9)
        adult_krishna(ctx, 500, 860, 0.73, T, pose="bless", face="sundar")
        cx = lerp(640, 1400, clamp(u * 2.8))
        if u < 0.45:
            _sudarshan(ctx, cx, 420, 95, T * 3.5, a=1.0)
        fade = clamp(1.0 - max(0.0, (u - 0.25) / 0.55))
        shishupal_char(ctx, 1400, 865, 0.72, T, pose="hit", mood="angry", flip=True, alpha=fade)
        if 0.22 <= u <= 0.55:
            flash = math.sin(clamp((u - 0.22) / 0.33) * math.pi)
            dv.glow(ctx, 1400, 520, 520, GOLD, flash * 0.85)
        _particles(ctx, T, GOLD, 40, upward=True)

    # 12. Divya Jyoti Merges into Shri Krishna (160.5 - 165.0s)
    elif T < 165.0:
        u = ease_out_cubic(clamp((T - 160.5) / 4.5))
        _sabha_bg(ctx, T, mood="cosmic", beat=0.2)
        adult_krishna(ctx, 500, 860, 0.73, T, pose="bless", face="sundar")
        jx = lerp(1400, 500, u)
        jy = lerp(520, 460, u) - math.sin(u * math.pi) * 160
        dv.glow(ctx, jx, jy, 190, GOLD, 0.85)
        dv.circle(ctx, jx, jy, 28, WHITE, 0.95)
        _particles(ctx, T, GOLD, 32, upward=True)

    # 13. Dharm Ki Vijay (165.0 - 175.0s)
    elif T < 175.0:
        _sabha_bg(ctx, T, mood="warm", beat=0.2)
        dv.glow(ctx, 960, 500, 420, GOLD, 0.50)
        adult_krishna(ctx, 960, 855, 0.74, T, pose="bless", face="sundar")
        warrior_char(ctx, 440, 865, 0.70, T, who="yudhishthir", pose="namaste")
        warrior_char(ctx, 1480, 865, 0.70, T, who="arjun", pose="namaste", flip=True)
        _particles(ctx, T, GOLD, 34, upward=False)

    # 14. JAI SHRI KRISHNA Finale (175.0 - 192.80s)
    else:
        u = clamp((T - 175.0) / 17.80)
        _sabha_bg(ctx, T, mood="cosmic", beat=beat)
        dv.glow(ctx, 960, 480, 500 + 60 * beat, GOLD, 0.55)
        _sudarshan(ctx, 960, 420, 260, T * 0.9, a=0.32)
        adult_krishna(ctx, 960, 910, 0.70, T, pose="bless", face="sundar")
        _particles(ctx, T, GOLD, 38, upward=False)
        ta = clamp(u * 3.0)
        text(ctx, "JAI SHRI KRISHNA", 960, 118, 82, GOLD, font="Impact", bold=False,
             stroke=(0, 0, 0), stroke_w=10, a=ta)

    # Subtle vignette
    vg = cairo.RadialGradient(W / 2, H / 2, H * 0.42, W / 2, H / 2, W * 0.72)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0.0)
    vg.add_color_stop_rgba(1, 0, 0, 0, 0.42)
    ctx.set_source(vg)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    ctx.restore()
    _draw_caption(ctx, T)


# =============================================================================
# Preview Sheet + Thumbnail + Full Render
# =============================================================================
def make_preview():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_SHEET.parent.mkdir(parents=True, exist_ok=True)

    # 4x4 contact sheet across the 192.80s video
    times = [4.0, 16.5, 28.0, 40.0, 48.0, 67.0, 79.0, 92.0,
             106.0, 122.0, 140.0, 150.0, 154.5, 162.5, 170.0, 178.0]
    tw, th = 480, 270
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw * 4, th * 4)
    sctx = cairo.Context(sheet)
    frame = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fctx = cairo.Context(frame)

    for idx, T in enumerate(times):
        fctx.save()
        draw_frame(fctx, T)
        fctx.restore()
        c, r = idx % 4, idx // 4
        sctx.save()
        sctx.translate(c * tw, r * th)
        sctx.scale(tw / W, th / H)
        sctx.set_source_surface(frame, 0, 0)
        sctx.paint()
        sctx.restore()
        text(sctx, f"{int(T//60)}:{int(T%60):02d}", c * tw + 52, r * th + 28, 22, GOLD,
             font="Impact", bold=False, stroke=(0, 0, 0), stroke_w=3)
    sheet.write_to_png(str(OUT_SHEET))
    print(f"preview sheet: {OUT_SHEET}")

    # 1280x720 YouTube Thumbnail
    thumb = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1280, 720)
    tctx = cairo.Context(thumb)
    tctx.scale(1280 / W, 720 / H)
    _sabha_bg(tctx, 150.0, mood="cosmic", beat=0.8)
    dv.glow(tctx, 460, 490, 430, GOLD, 0.55)
    _sudarshan(tctx, 640, 390, 95, 1.0, a=1.0)
    adult_krishna(tctx, 460, 860, 0.75, 1.0, pose="bless", face="sundar")
    dv.glow(tctx, 1440, 520, 340, RED, 0.42)
    shishupal_char(tctx, 1440, 865, 0.74, 1.0, pose="shout", mood="angry", flip=True)
    text(tctx, "SHISHUPAL VADH", 960, 150, 118, GOLD, font="Impact", bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(tctx, "100 APRAADH POORE!", 960, 265, 72, WHITE, font="Impact", bold=False, stroke=(0, 0, 0), stroke_w=10)
    thumb.write_to_png(str(OUT_THUMB))
    print(f"thumbnail: {OUT_THUMB}")


def render_video():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    total_frames = int(round(DURATION * FPS))
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(SONG_PATH),
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest",
        str(OUT_MP4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for fi in range(total_frames):
        T = fi / FPS
        ctx.save()
        draw_frame(ctx, T)
        ctx.restore()
        surf.flush()
        proc.stdin.write(surf.get_data())
        if fi % (FPS * 30) == 0:
            print(f"rendered {T:.1f}s / {DURATION:.1f}s", flush=True)
    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg failed with exit code {ret}")
    print(f"DONE: {OUT_MP4}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        make_preview()
    else:
        make_preview()
        render_video()
