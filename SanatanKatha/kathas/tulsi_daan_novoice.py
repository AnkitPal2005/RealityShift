"""Divya Rahasya Non-Voiceover Short (6:00 PM): Tulsi Patta — Sone Se Bada Bhakti Ka Daan (16.0s, 5 scenes, loop).

Usage:
  python kathas/tulsi_daan_novoice.py --preview   # sheet + thumbnail
  python kathas/tulsi_daan_novoice.py             # full 16.0s 1080x1920@30fps render
"""

import math
from pathlib import Path
import subprocess
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo
import numpy as np

from core.engine import (
    CAPTION_FONT,
    SR,
    clamp,
    divine_music,
    ease_out_back,
    ease_out_cubic,
    glow,
    hexc,
    lerp,
    rgba,
    rrect,
    sfx_bank,
    text,
    text_width,
    write_wav,
)
import core.devta as dv
from kathas.daadi_morpankh import FEET, home_altar, kanha_light, room_bg
from kathas.eklavya_krishna import sparkle_burst
from kathas.geeta_niyam_01_phone import GOLD_A, MAN_S, MAN_Y, SAFF, dawn_wash
from kathas.geeta_niyam_02_chinta import ankit_day2
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from longform.mahabharat_3_shrap import adult_krishna

W, H, FPS, DUR = 1080, 1920, 30, 16.0
OUT_MP4 = _ROOT / "output" / "shorts" / "tulsi_daan_novoice_short.mp4"
OUT_WAV = _ROOT / "output" / "work" / "tulsi_daan_novoice" / "files" / "mix.wav"
OUT_SHEET = _ROOT / "output" / "preview" / "tulsi_daan_novoice_sheet.png"
OUT_THUMB = _ROOT / "output" / "preview" / "tulsi_daan_novoice_thumb.png"

WHITE = (0.97, 0.97, 0.99)
CYAN = hexc("#82C4FF")
GREEN = hexc("#69F0AE")
RED = hexc("#FF8A80")

SCENES = [
    (0.0, 3.2, "99% LOG YE BAAT BHUL JAATE HAIN...", {"99%": GOLD_A, "BHUL": RED}),
    (3.2, 6.4, "SONA CHANDI SAB RAKHA, PAR PALDA NAHI JHUKA!", {"SONA": GOLD_A, "NAHI": RED}),
    (6.4, 9.6, "TAB EK BHAKT NE PREM SE SIRF EK TULSI PATTA RAKHA...", {"PREM": GREEN, "TULSI": GREEN}),
    (9.6, 13.0, "AUR POORA PALDA EK PAL MEIN JHUK GAYA!", {"JHUK": GOLD_A, "GAYA!": GOLD_A}),
    (13.0, 16.0, "BHAGWAN KO DAULAT NAHI, SIRF PREM CHAHIYE! - RADHE RADHE", {"PREM": GREEN, "RADHE": GOLD_A}),
]


def _draw_tula(ctx, cx, cy, tilt, gold_coins=0, tulsi=False, t=0.0):
    """Golden balance scale at (cx, cy). tilt > 0 tips RIGHT (Tulsi side) down."""
    ctx.save()
    ctx.translate(cx, cy)

    # Stand
    rrect(ctx, -65, 165, 130, 24, 8)
    rgba(ctx, hexc("#8D6E63"))
    ctx.fill()
    rrect(ctx, -10, -20, 20, 190, 6)
    rgba(ctx, GOLD_A)
    ctx.fill()
    dv.circle(ctx, 0, -24, 16, GOLD_A)

    # Beam
    ctx.save()
    ctx.translate(0, -24)
    ctx.rotate(tilt)
    rrect(ctx, -150, -7, 300, 14, 7)
    rgba(ctx, GOLD_A)
    ctx.fill()

    # Left pan (Gold)
    lx, ly = -135, 0
    for dx in (-26, 26):
        ctx.move_to(lx, ly)
        ctx.line_to(lx + dx, ly + 85)
    rgba(ctx, GOLD_A, 0.85)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.arc(lx, ly + 88, 42, 0, math.tau * 0.5)
    rgba(ctx, hexc("#D4AF37"))
    ctx.fill()
    for ci in range(gold_coins):
        gx = lx - 18 + (ci % 3) * 18
        gy = ly + 78 - (ci // 3) * 14
        dv.circle(ctx, gx, gy, 11, GOLD_A)

    # Right pan (Tulsi)
    rx, ry = 135, 0
    for dx in (-26, 26):
        ctx.move_to(rx, ry)
        ctx.line_to(rx + dx, ry + 85)
    rgba(ctx, GOLD_A, 0.85)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.arc(rx, ry + 88, 42, 0, math.tau * 0.5)
    rgba(ctx, hexc("#D4AF37"))
    ctx.fill()
    if tulsi:
        glow(ctx, rx, ry + 72, 65, GREEN, 0.55 + 0.15 * math.sin(t * 5.0))
        ctx.save()
        ctx.translate(rx, ry + 74)
        ctx.rotate(-0.3)
        dv.ell(ctx, 0, 0, 22, 11)
        rgba(ctx, hexc("#2E7D32"))
        ctx.fill()
        dv.ell(ctx, 4, -2, 16, 7)
        rgba(ctx, GREEN)
        ctx.fill()
        ctx.restore()

    ctx.restore()
    ctx.restore()


def _draw_caption(ctx, T):
    txt, hot = "", {}
    for s, e, line_txt, h in SCENES:
        if s <= T < e:
            txt, hot = line_txt, h
            break
    if not txt:
        return
    words = txt.split()
    fsize = 44
    sw = fsize * 0.30
    ws = [text_width(ctx, w, fsize, font=CAPTION_FONT, bold=False) for w in words]
    tot = sum(ws) + sw * max(0, len(words) - 1)
    if tot > 940:
        sc = 940 / tot
        fsize = int(fsize * sc)
        sw = fsize * 0.30
        ws = [text_width(ctx, w, fsize, font=CAPTION_FONT, bold=False) for w in words]
        tot = sum(ws) + sw * max(0, len(words) - 1)

    bx = (W - (tot + 56)) / 2
    by = 1235
    rrect(ctx, bx, by, tot + 56, 74, 18)
    rgba(ctx, (0.05, 0.03, 0.04), 0.82)
    ctx.fill()
    rrect(ctx, bx, by, tot + 56, 74, 18)
    rgba(ctx, GOLD_A, 0.65)
    ctx.set_line_width(3)
    ctx.stroke()

    cx = (W - tot) / 2
    for w, ww in zip(words, ws):
        col = hot.get(w, WHITE)
        text(ctx, w, cx + ww / 2, 1288, fsize, col, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=5)
        cx += ww + sw


def draw_scene(ctx, T):
    # Scene 1 & 2 (0..6.4s): Proud rich man adds gold, scale stays tilted left/level
    if T < 6.4:
        room_bg(ctx, T, night=0.18)
        home_altar(ctx, 135, FEET - 120, T, lit=0.92)
        kanha_light(ctx, 290, 520, T, a=0.72)
        _rim_edge(ctx, 285, 740, 270, GOLD_A, 0.28)
        _contact_shadow(ctx, 285, FEET, rx=95, a=0.38)
        _contact_shadow(ctx, 835, FEET, rx=90, a=0.40)
        adult_krishna(ctx, 285, MAN_Y - 80, 0.78, T, pose="stand", face="sundar")
        dv.raja(ctx, 835, FEET - 10, 0.74, T, pose="stand", flip=True)
        coins = 2 if T < 3.2 else min(6, 2 + int((T - 3.2) * 1.6))
        tilt = -0.14 + 0.03 * math.sin(T * 5.0)
        _draw_tula(ctx, 560, 940, tilt, gold_coins=coins, tulsi=False, t=T)
    # Scene 3 (6.4..9.6s): Humble devotee places 1 Tulsi leaf
    elif T < 9.6:
        u = clamp((T - 6.4) / 3.2)
        room_bg(ctx, T, night=0.10)
        home_altar(ctx, 135, FEET - 120, T, lit=0.95)
        kanha_light(ctx, 285, 520, T, a=0.80)
        _contact_shadow(ctx, 285, FEET, rx=95, a=0.38)
        _contact_shadow(ctx, 835, FEET, rx=90, a=0.40)
        adult_krishna(ctx, 285, MAN_Y - 80, 0.78, T, pose="bless", face="sundar")
        ankit_day2(ctx, 835, MAN_Y - 80, MAN_S, T, pose="namaste", mood="calm", flip=True)
        _draw_tula(ctx, 560, 940, lerp(-0.14, 0.04, u), gold_coins=6, tulsi=(u > 0.35), t=T)
    # Scene 4 (9.6..13.0s): Scale tips dramatically to Tulsi side!
    elif T < 13.0:
        u = ease_out_back(clamp((T - 9.6) / 0.9))
        room_bg(ctx, T, night=0.0)
        home_altar(ctx, 135, FEET - 120, T, lit=0.98)
        kanha_light(ctx, 285, 520, T, a=0.92)
        _contact_shadow(ctx, 285, FEET, rx=95, a=0.40)
        _contact_shadow(ctx, 835, FEET, rx=90, a=0.42)
        adult_krishna(ctx, 285, MAN_Y - 80, 0.80, T, pose="bless", face="sundar")
        ankit_day2(ctx, 835, MAN_Y - 80, MAN_S, T, pose="namaste", mood="calm", flip=True)
        _draw_tula(ctx, 560, 940, lerp(0.04, 0.34, u), gold_coins=6, tulsi=True, t=T)
        sparkle_burst(ctx, 680, 980, clamp((T - 9.8) / 0.8), n=16, r=240)
        dawn_wash(ctx, 1.0 - clamp((T - 9.6) / 0.7), GOLD_A, 0.22)
    # Scene 5 (13.0..16.0s): Radiant Darshan + Loop
    else:
        room_bg(ctx, T, night=0.0)
        home_altar(ctx, 145, FEET - 120, T, lit=0.98)
        kanha_light(ctx, 420, 500, T, a=0.95)
        _rim_edge(ctx, 410, 740, 320, GOLD_A, 0.36)
        _contact_shadow(ctx, 410, FEET, rx=105, a=0.40)
        _contact_shadow(ctx, 800, FEET, rx=90, a=0.42)
        adult_krishna(ctx, 410, MAN_Y - 80, 0.82, T, pose="bless", face="sundar")
        ankit_day2(ctx, 800, MAN_Y - 80, MAN_S, T, pose="namaste", mood="calm", flip=True)
        sparkle_burst(ctx, 410, 560, clamp((T - 13.1) / 0.8), n=14, r=260)

    _film_grain(ctx, T)
    _draw_caption(ctx, T)


def draw_frame(ctx, T):
    draw_scene(ctx, T)
    if T >= DUR - 0.45:
        u = clamp((T - (DUR - 0.45)) / 0.45)
        ctx.push_group()
        draw_scene(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(u)


def make_preview():
    OUT_SHEET.parent.mkdir(parents=True, exist_ok=True)
    times = [0.5, 4.5, 8.0, 11.2, 14.2]
    tw, th = 270, 480
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw * 5, th)
    sctx = cairo.Context(sheet)
    frame = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fctx = cairo.Context(frame)
    for idx, T in enumerate(times):
        fctx.save()
        draw_frame(fctx, T)
        fctx.restore()
        sctx.save()
        sctx.translate(idx * tw, 0)
        sctx.scale(tw / W, th / H)
        sctx.set_source_surface(frame, 0, 0)
        sctx.paint()
        sctx.restore()
    sheet.write_to_png(str(OUT_SHEET))
    print(f"preview sheet: {OUT_SHEET}")

    # Thumbnail
    t_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    tctx = cairo.Context(t_surf)
    draw_scene(tctx, 11.2)
    g = cairo.LinearGradient(0, 0, 0, 520)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.78)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    tctx.set_source(g)
    tctx.rectangle(0, 0, W, 520)
    tctx.fill()
    text(tctx, "SONE SE BADA", 540, 200, 108, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(tctx, "EK TULSI PATTA?", 540, 335, 118, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    t_surf.write_to_png(str(OUT_THUMB))
    print(f"thumbnail: {OUT_THUMB}")


def render_video():
    OUT_MP4.parent.mkdir(parents=True, exist_ok=True)
    OUT_WAV.parent.mkdir(parents=True, exist_ok=True)

    bed = divine_music(DUR, bpm=88, seed=108) * 0.22
    bank = sfx_bank()
    n = len(bed)
    for at, name, vol in [
        (0.1, "shimmer", 0.35),
        (3.4, "soft_thud", 0.45),
        (6.6, "shimmer", 0.40),
        (9.7, "ghanti", 0.55),
        (13.2, "ghanti", 0.50),
    ]:
        sig = bank[name]
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            bed[i:j] += sig[:j - i] * vol
    peak = np.max(np.abs(bed))
    if peak > 0.92:
        bed = bed * (0.92 / peak)
    write_wav(OUT_WAV, bed)

    total = int(round(DUR * FPS))
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(OUT_WAV),
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        str(OUT_MP4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for fi in range(total):
        ctx.save()
        draw_frame(ctx, fi / FPS)
        ctx.restore()
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg exited {ret}")
    print(f"DONE: {OUT_MP4}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        make_preview()
    else:
        make_preview()
        render_video()
