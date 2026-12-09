"""Reality Shift NVO Fight Short: M1A2 Abrams vs Leopard 2A7 (15.0s, Non-Voiceover).

Pure visual + music + SFX armored tank showdown (4 rounds, 2-2 tie -> viewer decides in comments):
  Round 1 (2.6 - 5.4s): Firepower     -> Abrams (120mm L/44) vs Leopard 2A7 (120mm L/55) [Leopard +1]
  Round 2 (5.4 - 8.2s): Armor         -> Abrams (DU Composite) vs Leopard 2A7 (Steel-Ceramic) [Abrams +1]
  Round 3 (8.2 - 11.0s): Range & Fuel -> Abrams (425 km Turbine) vs Leopard 2A7 (630 km Diesel) [Leopard +1]
  Round 4 (11.0 - 13.6s): Combat      -> Abrams (Battle Proven) vs Leopard 2A7 (Limited) [Abrams +1]
  Climax  (13.6 - 15.0s): 2-2 Tie Clash -> "WHO WINS? ABRAMS OR LEOPARD 2A7?" + loop fade to 0.0
"""
import math
import subprocess
import sys
from pathlib import Path

import cairo
import numpy as np

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from core import engine  # noqa: E402
from core.engine import (  # noqa: E402
    FPS,
    H,
    SR,
    W,
    clamp,
    ease_out_back,
    hexc,
    lerp,
    pulse_music,
    rgba,
    rrect,
    sfx_bank,
    text,
)

NAME = "abrams_vs_leopard2_nvo"
DUR = 15.0
BPM = 124

BLUE = hexc("#38BDF8")
RED = hexc("#FB7185")
GOLD = hexc("#FFD166")
GREEN = hexc("#34D399")
WHITE = (1.0, 1.0, 1.0)


def draw_tank(ctx, x, y, s=1.0, col=BLUE, flip=False, barrel_len=115, t=0.0):
    """Procedural Main Battle Tank silhouette."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)

    # Tracks
    rrect(ctx, -95, 16, 190, 42, 18)
    rgba(ctx, hexc("#1E293B"))
    ctx.fill_preserve()
    rgba(ctx, col, 0.85)
    ctx.set_line_width(3.5)
    ctx.stroke()

    for wx in (-70, -35, 0, 35, 70):
        ctx.arc(wx, 37, 13, 0, math.tau)
        rgba(ctx, hexc("#0F172A"))
        ctx.fill_preserve()
        rgba(ctx, col, 0.65)
        ctx.set_line_width(2.5)
        ctx.stroke()

    # Hull
    ctx.new_path()
    ctx.move_to(-100, 16)
    ctx.line_to(-82, -16)
    ctx.line_to(84, -16)
    ctx.line_to(102, 16)
    ctx.close_path()
    rgba(ctx, hexc("#334155"))
    ctx.fill_preserve()
    rgba(ctx, col, 0.9)
    ctx.set_line_width(3.5)
    ctx.stroke()

    # Turret
    ctx.new_path()
    ctx.move_to(-56, -16)
    ctx.line_to(-40, -54)
    ctx.line_to(36, -54)
    ctx.line_to(62, -26)
    ctx.line_to(48, -16)
    ctx.close_path()
    rgba(ctx, hexc("#475569"))
    ctx.fill_preserve()
    rgba(ctx, col, 0.95)
    ctx.set_line_width(3.5)
    ctx.stroke()

    # Main 120mm Gun Barrel + muzzle flash shimmer
    recoil = math.sin(t * 6.0) * 3.0
    rrect(ctx, 42 + recoil, -44, barrel_len, 12, 4)
    rgba(ctx, hexc("#CBD5E1"))
    ctx.fill_preserve()
    rgba(ctx, col, 0.9)
    ctx.set_line_width(2.5)
    ctx.stroke()

    ctx.restore()


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#040812"))
    g.add_color_stop_rgb(0.5, *hexc("#0E1320"))
    g.add_color_stop_rgb(1, *hexc("#18100C"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    rgba(ctx, GOLD, 0.06)
    ctx.set_line_width(2)
    off = (t * 85) % 100
    for y in range(0, H + 100, 100):
        ctx.move_to(0, y + off)
        ctx.line_to(W, y + off)
    for x in range(0, W + 100, 100):
        ctx.move_to(x, 0)
        ctx.line_to(x, H)
    ctx.stroke()


def score_bar(ctx, a_pts, l_pts):
    rrect(ctx, 110, 88, 860, 92, 22)
    rgba(ctx, hexc("#0F172A"), 0.88)
    ctx.fill_preserve()
    rgba(ctx, GOLD, 0.75)
    ctx.set_line_width(3)
    ctx.stroke()

    text(ctx, "ABRAMS", 255, 146, 40, BLUE, bold=True, stroke=(0, 0, 0), stroke_w=6)
    text(ctx, f"{a_pts}  :  {l_pts}", 540, 148, 52, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=7)
    text(ctx, "LEOPARD", 825, 146, 40, RED, bold=True, stroke=(0, 0, 0), stroke_w=6)


def stat_card(ctx, x, y, w, h, title, val, sub, col, win=False, u=1.0):
    sc = 1.0 + (0.04 * math.sin(u * math.pi) if win else 0.0)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    rrect(ctx, -w / 2, -h / 2, w, h, 24)
    rgba(ctx, hexc("#0F172A"), 0.90)
    ctx.fill_preserve()
    rgba(ctx, GREEN if win else col, 0.95 if win else 0.55)
    ctx.set_line_width(6 if win else 3)
    ctx.stroke()

    text(ctx, title, 0, -h / 2 + 46, 30, col, bold=True)
    text(ctx, val, 0, 12, 48, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=7)
    text(ctx, sub, 0, h / 2 - 30, 26, GREEN if win else hexc("#94A3B8"), bold=True)
    ctx.restore()


def draw_frame(ctx, t):
    draw_bg(ctx, t)
    if t < 2.6:
        rnd, a_pts, l_pts = 0, 0, 0
    elif t < 5.4:
        rnd = 1
        u = clamp((t - 2.6) / 2.8)
        a_pts, l_pts = 0, (1 if u > 0.65 else 0)
    elif t < 8.2:
        rnd = 2
        u = clamp((t - 5.4) / 2.8)
        a_pts, l_pts = (1 if u > 0.65 else 0), 1
    elif t < 11.0:
        rnd = 3
        u = clamp((t - 8.2) / 2.8)
        a_pts, l_pts = 1, (2 if u > 0.65 else 1)
    elif t < 13.6:
        rnd = 4
        u = clamp((t - 11.0) / 2.6)
        a_pts, l_pts = (2 if u > 0.65 else 1), 2
    else:
        rnd, a_pts, l_pts = 5, 2, 2

    score_bar(ctx, a_pts, l_pts)

    if rnd == 0:
        u = ease_out_back(clamp(t / 0.6))
        draw_tank(ctx, lerp(-180, 310, u), 560, s=1.25, col=BLUE, flip=False, barrel_len=110, t=t)
        draw_tank(ctx, lerp(W + 180, 770, u), 1080, s=1.25, col=RED, flip=True, barrel_len=135, t=t)
        text(ctx, "HEAVY TANK WAR", 540, 770, 54, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=10)
        text(ctx, "ABRAMS VS LEOPARD 2A7", 540, 860, 62, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=12)
        text(ctx, "NO BIAS • PURE SPECS", 540, 1400, 36, BLUE, bold=True, stroke=(0, 0, 0), stroke_w=6)
    elif rnd in (1, 2, 3, 4):
        t0 = [0, 2.6, 5.4, 8.2, 11.0][rnd]
        u = clamp((t - t0) / 2.6)
        win_show = u > 0.62
        titles = {
            1: "ROUND 1: MAIN CANNON",
            2: "ROUND 2: HULL ARMOR",
            3: "ROUND 3: RANGE & ENGINE",
            4: "ROUND 4: COMBAT RECORD",
        }
        cards = {
            1: (("M1A2 ABRAMS", "120MM L/44", "SHORTER BARREL", False),
                ("LEOPARD 2A7", "120MM L/55", "HIGHER VELOCITY", True)),
            2: (("M1A2 ABRAMS", "DU COMPOSITE", "DEPLETED URANIUM", True),
                ("LEOPARD 2A7", "MODULAR STEEL", "CERAMIC ARMOR", False)),
            3: (("M1A2 ABRAMS", "425 KM RANGE", "GAS TURBINE BURN", False),
                ("LEOPARD 2A7", "630 KM RANGE", "1500HP DIESEL", True)),
            4: (("M1A2 ABRAMS", "BATTLE PROVEN", "DESERT STORM ACE", True),
                ("LEOPARD 2A7", "LIMITED COMBAT", "MODERN UPGRADE", False)),
        }
        c_a, c_l = cards[rnd]
        text(ctx, titles[rnd], 540, 285, 52, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=9)
        jx = 230 + math.sin(t * 2.5) * 18
        draw_tank(ctx, jx, 540, s=1.05, col=BLUE, flip=False, barrel_len=110, t=t)
        draw_tank(ctx, W - jx, 1040, s=1.05, col=RED, flip=True, barrel_len=135, t=t)
        stat_card(ctx, 640, 540, 540, 240, c_a[0], c_a[1], "+1 POINT" if (win_show and c_a[3]) else c_a[2],
                  BLUE, win=(win_show and c_a[3]), u=u)
        stat_card(ctx, 440, 1040, 540, 240, c_l[0], c_l[1], "+1 POINT" if (win_show and c_l[3]) else c_l[2],
                  RED, win=(win_show and c_l[3]), u=u)
        for i in range(1, 5):
            px = 420 + (i - 1) * 80
            ctx.arc(px, 1340, 14 if i == rnd else 9, 0, math.tau)
            rgba(ctx, GOLD if i <= rnd else hexc("#334155"))
            ctx.fill()
    else:
        u = clamp((t - 13.6) / 1.4)
        draw_tank(ctx, lerp(220, 420, u), 560, s=1.18, col=BLUE, flip=False, barrel_len=110, t=t)
        draw_tank(ctx, lerp(860, 660, u), 1060, s=1.18, col=RED, flip=True, barrel_len=135, t=t)
        text(ctx, "TIE:  2 - 2", 540, 770, 84, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=12)
        text(ctx, "ABRAMS OR LEOPARD 2A7?", 540, 1320, 50, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=8)
        text(ctx, "COMMENT YOUR PICK!", 540, 1400, 40, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=6)

    if t > DUR - 0.45:
        u = clamp((t - (DUR - 0.45)) / 0.45)
        ctx.push_group()
        draw_frame(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(u)


def build_audio(wav_path: Path):
    bed = pulse_music(DUR, bpm=BPM, seed=902) * 0.45
    bank = sfx_bank()
    n = len(bed)
    for at, name, vol in [
        (0.05, "whoosh", 0.55),
        (2.6, "whoosh", 0.45), (4.3, "pop", 0.50),
        (5.4, "whoosh", 0.45), (7.1, "pop", 0.50),
        (8.2, "whoosh", 0.45), (9.9, "pop", 0.50),
        (11.0, "whoosh", 0.45), (12.6, "pop", 0.50),
        (13.6, "boom", 0.70), (13.9, "shimmer", 0.45),
    ]:
        sig = bank[name]
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            bed[i:j] += sig[:j - i] * vol
    peak = np.max(np.abs(bed))
    if peak > 0.92:
        bed *= 0.92 / peak
    engine.write_wav(wav_path, bed)


def main():
    preview_dir = _ROOT / "output" / "preview"
    shorts_dir = _ROOT / "output" / "shorts"
    work_dir = _ROOT / "output" / "work" / NAME
    preview_dir.mkdir(parents=True, exist_ok=True)
    shorts_dir.mkdir(parents=True, exist_ok=True)
    work_dir.mkdir(parents=True, exist_ok=True)

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    times = [0.6, 4.4, 7.2, 10.0, 12.8, 14.1]
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * 3, H * 2)
    sctx = cairo.Context(sheet)
    for idx, tm in enumerate(times):
        draw_frame(ctx, tm)
        sctx.set_source_surface(surf, (idx % 3) * W, (idx // 3) * H)
        sctx.paint()
    sheet_path = preview_dir / f"{NAME}_sheet.png"
    sheet.write_to_png(str(sheet_path))
    print("preview:", sheet_path)

    draw_bg(ctx, 0.4)
    draw_tank(ctx, 320, 620, s=1.45, col=BLUE, flip=False, barrel_len=110, t=0.4)
    draw_tank(ctx, 760, 1180, s=1.45, col=RED, flip=True, barrel_len=135, t=0.4)
    text(ctx, "HEAVY TANK WAR", 540, 210, 82, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "ABRAMS VS LEOPARD", 540, 325, 86, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=16)
    rrect(ctx, 130, 1490, 820, 150, 30)
    rgba(ctx, hexc("#B91C1C"), 0.94)
    ctx.fill_preserve()
    rgba(ctx, GOLD)
    ctx.set_line_width(6)
    ctx.stroke()
    text(ctx, "KAUN JEETEGA?", 540, 1588, 76, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=12)
    thumb_path = preview_dir / f"{NAME}_thumb.png"
    surf.write_to_png(str(thumb_path))
    print("thumb:", thumb_path)

    if "--preview" in sys.argv:
        return

    wav = work_dir / "audio.wav"
    build_audio(wav)
    mp4 = shorts_dir / f"{NAME}_short.mp4"
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(wav),
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = int(DUR * FPS)
    for f in range(total):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
