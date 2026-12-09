"""Reality Shift NVO Fight Short: BrahMos vs HQ-9 Air Defense (15.0s, Non-Voiceover).

Pure visual + music + SFX tactical showdown (4 rounds, 2-2 tie -> viewer decides in comments):
  Round 1 (2.6 - 5.4s): Speed           -> BrahMos (Mach 3.0) vs HQ-9 (Reaction Lag) [BrahMos +1]
  Round 2 (5.4 - 8.2s): Low-Alt Flight  -> BrahMos (10m Skim) vs HQ-9 (Horizon Blind) [BrahMos +1]
  Round 3 (8.2 - 11.0s): Salvo & Cost   -> BrahMos (High Cost) vs HQ-9 (4-Tube Salvo) [HQ-9 +1]
  Round 4 (11.0 - 13.6s): Area Shield   -> BrahMos (Single Strike) vs HQ-9 (260km Umbrella) [HQ-9 +1]
  Climax  (13.6 - 15.0s): 2-2 Tie Clash -> "CAN HQ-9 STOP BRAHMOS?" + loop fade to 0.0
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

NAME = "brahmos_vs_hq9_nvo"
DUR = 15.0
BPM = 132

BLUE = hexc("#38BDF8")
RED = hexc("#FB7185")
GOLD = hexc("#FFD166")
GREEN = hexc("#34D399")
WHITE = (1.0, 1.0, 1.0)


def draw_brahmos(ctx, x, y, s=1.0, angle=0.0, flame=0.9):
    """Procedural BrahMos supersonic ramjet cruise missile."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(angle)
    ctx.scale(s, s)

    if flame > 0:
        fl = 58 + 26 * flame
        ctx.new_path()
        ctx.move_to(-11, 86)
        ctx.line_to(0, 86 + fl)
        ctx.line_to(11, 86)
        ctx.close_path()
        rgba(ctx, hexc("#FB923C"), 0.90)
        ctx.fill()
        ctx.new_path()
        ctx.move_to(-5, 86)
        ctx.line_to(0, 86 + fl * 0.6)
        ctx.line_to(5, 86)
        ctx.close_path()
        rgba(ctx, WHITE, 0.95)
        ctx.fill()

    # Mach shockwave cone
    rgba(ctx, BLUE, 0.25)
    ctx.set_line_width(3)
    ctx.move_to(-56, -24)
    ctx.line_to(0, -138)
    ctx.line_to(56, -24)
    ctx.stroke()

    # Missile body + intake cone + fins
    pts = [
        (0, -132), (10, -96), (14, -60), (14, 52), (34, 72), (34, 84),
        (14, 78), (12, 86), (-12, 86), (-14, 78), (-34, 84), (-34, 72),
        (-14, 52), (-14, -60), (-10, -96),
    ]
    ctx.new_path()
    ctx.move_to(*pts[0])
    for px, py in pts[1:]:
        ctx.line_to(px, py)
    ctx.close_path()
    rgba(ctx, hexc("#E2E8F0"))
    ctx.fill_preserve()
    rgba(ctx, BLUE, 0.9)
    ctx.set_line_width(3.5)
    ctx.stroke()

    # Nose accent & tri-color stripe
    ctx.rectangle(-13, -72, 26, 12)
    rgba(ctx, hexc("#FF9933"))
    ctx.fill()
    ctx.rectangle(-13, -52, 26, 10)
    rgba(ctx, hexc("#138808"))
    ctx.fill()
    ctx.restore()


def draw_hq9(ctx, x, y, s=1.0, t=0.0):
    """Procedural HQ-9 4-tube SAM launcher truck + rotating radar dish."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    # Radar scan pulse
    r_p = 45 + ((t * 90) % 75)
    rgba(ctx, RED, 0.28 * (1.0 - (r_p - 45) / 75))
    ctx.set_line_width(3)
    ctx.arc(42, -58, r_p, 0, math.tau)
    ctx.stroke()

    # Truck chassis
    rrect(ctx, -92, 14, 184, 34, 8)
    rgba(ctx, hexc("#334155"))
    ctx.fill_preserve()
    rgba(ctx, RED, 0.85)
    ctx.set_line_width(3)
    ctx.stroke()

    # Cab
    rrect(ctx, -92, -24, 46, 40, 8)
    rgba(ctx, hexc("#1E293B"))
    ctx.fill_preserve()
    rgba(ctx, RED, 0.85)
    ctx.set_line_width(3)
    ctx.stroke()

    # 4 vertical/angled launch tubes
    for i in range(4):
        tx = -26 + i * 22
        rrect(ctx, tx, -68, 16, 82, 4)
        rgba(ctx, hexc("#475569"))
        ctx.fill_preserve()
        rgba(ctx, GOLD, 0.75)
        ctx.set_line_width(2.5)
        ctx.stroke()

    # Wheels
    for wx in (-70, -25, 25, 68):
        ctx.arc(wx, 54, 15, 0, math.tau)
        rgba(ctx, hexc("#0F172A"))
        ctx.fill_preserve()
        rgba(ctx, RED, 0.7)
        ctx.set_line_width(3)
        ctx.stroke()

    ctx.restore()


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#040812"))
    g.add_color_stop_rgb(0.5, *hexc("#0B1222"))
    g.add_color_stop_rgb(1, *hexc("#140914"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    rgba(ctx, BLUE, 0.07)
    ctx.set_line_width(2)
    off = (t * 95) % 100
    for y in range(0, H + 100, 100):
        ctx.move_to(0, y + off)
        ctx.line_to(W, y + off)
    for x in range(0, W + 100, 100):
        ctx.move_to(x, 0)
        ctx.line_to(x, H)
    ctx.stroke()


def score_bar(ctx, b_pts, h_pts):
    rrect(ctx, 110, 88, 860, 92, 22)
    rgba(ctx, hexc("#0F172A"), 0.88)
    ctx.fill_preserve()
    rgba(ctx, GOLD, 0.75)
    ctx.set_line_width(3)
    ctx.stroke()

    text(ctx, "BRAHMOS", 255, 146, 40, BLUE, bold=True, stroke=(0, 0, 0), stroke_w=6)
    text(ctx, f"{b_pts}  :  {h_pts}", 540, 148, 52, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=7)
    text(ctx, "HQ-9", 825, 146, 42, RED, bold=True, stroke=(0, 0, 0), stroke_w=6)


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
    text(ctx, val, 0, 12, 50, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=7)
    text(ctx, sub, 0, h / 2 - 30, 26, GREEN if win else hexc("#94A3B8"), bold=True)
    ctx.restore()


def draw_frame(ctx, t):
    draw_bg(ctx, t)
    if t < 2.6:
        rnd, b_pts, h_pts = 0, 0, 0
    elif t < 5.4:
        rnd = 1
        u = clamp((t - 2.6) / 2.8)
        b_pts, h_pts = (1 if u > 0.65 else 0), 0
    elif t < 8.2:
        rnd = 2
        u = clamp((t - 5.4) / 2.8)
        b_pts, h_pts = (2 if u > 0.65 else 1), 0
    elif t < 11.0:
        rnd = 3
        u = clamp((t - 8.2) / 2.8)
        b_pts, h_pts = 2, (1 if u > 0.65 else 0)
    elif t < 13.6:
        rnd = 4
        u = clamp((t - 11.0) / 2.6)
        b_pts, h_pts = 2, (2 if u > 0.65 else 1)
    else:
        rnd, b_pts, h_pts = 5, 2, 2

    score_bar(ctx, b_pts, h_pts)

    if rnd == 0:
        u = ease_out_back(clamp(t / 0.6))
        draw_brahmos(ctx, lerp(-160, 310, u), 560, s=1.35, angle=0.55, flame=1.0)
        draw_hq9(ctx, lerp(W + 180, 740, u), 1080, s=1.40, t=t)
        text(ctx, "SUPERSONIC VS SAM", 540, 770, 52, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=10)
        text(ctx, "BRAHMOS VS HQ-9", 540, 860, 72, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=12)
        text(ctx, "NO BIAS • PURE SPECS", 540, 1400, 36, BLUE, bold=True, stroke=(0, 0, 0), stroke_w=6)
    elif rnd in (1, 2, 3, 4):
        t0 = [0, 2.6, 5.4, 8.2, 11.0][rnd]
        u = clamp((t - t0) / 2.6)
        win_show = u > 0.62
        titles = {
            1: "ROUND 1: TOP SPEED",
            2: "ROUND 2: SEA-SKIMMING",
            3: "ROUND 3: SALVO & COST",
            4: "ROUND 4: AREA SHIELD",
        }
        cards = {
            1: (("BRAHMOS MISSILE", "MACH 3.0", "SUPERSONIC CRUISE", True),
                ("HQ-9 SAM", "REACTION LAG", "HIGH-SPEED TARGET", False)),
            2: (("BRAHMOS MISSILE", "10M ALTITUDE", "UNDER RADAR HORIZON", True),
                ("HQ-9 SAM", "HIGH-ALT LOCK", "TERRAIN BLIND SPOT", False)),
            3: (("BRAHMOS MISSILE", "HIGH COST", "SINGLE PRECISION HIT", False),
                ("HQ-9 SAM", "4-TUBE SALVO", "CHEAPER INTERCEPTORS", True)),
            4: (("BRAHMOS MISSILE", "POINT STRIKE", "OFFENSIVE WEAPON", False),
                ("HQ-9 SAM", "260 KM SHIELD", "MULTI-TARGET RADAR", True)),
        }
        c_b, c_h = cards[rnd]
        text(ctx, titles[rnd], 540, 285, 52, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=9)
        jx = 230 + math.sin(t * 2.5) * 24
        draw_brahmos(ctx, jx, 540, s=1.12, angle=0.35, flame=1.0)
        draw_hq9(ctx, W - jx, 1050, s=1.18, t=t)
        stat_card(ctx, 640, 540, 540, 240, c_b[0], c_b[1], "+1 POINT" if (win_show and c_b[3]) else c_b[2],
                  BLUE, win=(win_show and c_b[3]), u=u)
        stat_card(ctx, 440, 1040, 540, 240, c_h[0], c_h[1], "+1 POINT" if (win_show and c_h[3]) else c_h[2],
                  RED, win=(win_show and c_h[3]), u=u)
        for i in range(1, 5):
            px = 420 + (i - 1) * 80
            ctx.arc(px, 1340, 14 if i == rnd else 9, 0, math.tau)
            rgba(ctx, GOLD if i <= rnd else hexc("#334155"))
            ctx.fill()
    else:
        u = clamp((t - 13.6) / 1.4)
        draw_brahmos(ctx, lerp(200, 860, u), lerp(640, 500, u), s=1.15, angle=0.9, flame=1.2)
        draw_hq9(ctx, 540, 1080, s=1.35, t=t)
        text(ctx, "TIE:  2 - 2", 540, 740, 84, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=12)
        text(ctx, "CAN HQ-9 STOP BRAHMOS?", 540, 1320, 52, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=8)
        text(ctx, "COMMENT BELOW!", 540, 1400, 40, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=6)

    if t > DUR - 0.45:
        u = clamp((t - (DUR - 0.45)) / 0.45)
        ctx.push_group()
        draw_frame(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(u)


def build_audio(wav_path: Path):
    bed = pulse_music(DUR, bpm=BPM, seed=901) * 0.45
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
    draw_brahmos(ctx, 320, 620, s=1.6, angle=0.52, flame=1.2)
    draw_hq9(ctx, 740, 1180, s=1.6, t=0.4)
    text(ctx, "SUPERSONIC WAR", 540, 210, 82, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "BRAHMOS VS HQ-9", 540, 325, 96, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=16)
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
