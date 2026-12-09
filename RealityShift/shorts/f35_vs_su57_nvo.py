"""Reality Shift NVO Fight Short: F-35 Lightning II vs Su-57 Felon (15.0s, Non-Voiceover).

Pure visual + music + SFX tactical showdown (4 rounds, 2-2 tie -> viewer decides in comments):
  Round 1 (2.6 - 5.4s): Stealth RCS      -> F-35 (0.005 m2) vs Su-57 (0.1-0.5 m2)  [F-35 +1]
  Round 2 (5.4 - 8.2s): Speed & Agility  -> F-35 (Mach 1.6) vs Su-57 (Mach 2.0 + 3D TVC) [Su-57 +1]
  Round 3 (8.2 - 11.0s): BVR Missile     -> AIM-120D (160 km) vs R-37M (300+ km)  [Su-57 +1]
  Round 4 (11.0 - 13.6s): Combat & Fleet -> F-35 (1000+ Combat Proven) vs Su-57 (~30) [F-35 +1]
  Climax  (13.6 - 15.0s): 2-2 Tie Clash  -> "WHO WINS? F-35 OR SU-57?" + loop fade to 0.0

Usage:
  python shorts/f35_vs_su57_nvo.py            -> output/shorts/f35_vs_su57_nvo_short.mp4
  python shorts/f35_vs_su57_nvo.py --preview  -> output/preview/f35_vs_su57_nvo_sheet.png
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
    ease_in_out,
    ease_out_back,
    hexc,
    lerp,
    pulse_music,
    rgba,
    rrect,
    sfx_bank,
    text,
)

NAME = "f35_vs_su57_nvo"
DUR = 15.0
BPM = 128

BLUE = hexc("#38BDF8")
BLUE_DARK = hexc("#0C2D48")
RED = hexc("#FB7185")
RED_DARK = hexc("#3B0D16")
GOLD = hexc("#FFD166")
GREEN = hexc("#34D399")
WHITE = (1.0, 1.0, 1.0)
BG = hexc("#070B14")


def draw_f35(ctx, x, y, s=1.0, angle=0.0, afterburner=0.8):
    """Top-down / 3/4 procedural F-35 Lightning II silhouette."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(angle)
    ctx.scale(s, s)
    # Single afterburner plume
    if afterburner > 0:
        fl = 55 + 25 * afterburner
        ctx.new_path()
        ctx.move_to(-12, 72)
        ctx.line_to(0, 72 + fl)
        ctx.line_to(12, 72)
        ctx.close_path()
        rgba(ctx, hexc("#38BDF8"), 0.85)
        ctx.fill()
        ctx.new_path()
        ctx.move_to(-6, 72)
        ctx.line_to(0, 72 + fl * 0.65)
        ctx.line_to(6, 72)
        ctx.close_path()
        rgba(ctx, WHITE, 0.95)
        ctx.fill()

    # Main fuselage + trapezoidal wings + twin canted tails
    pts = [
        (0, -110), (16, -68), (24, -26), (95, 16), (95, 38), (32, 34),
        (46, 68), (22, 72), (12, 62), (10, 76), (-10, 76), (-12, 62),
        (-22, 72), (-46, 68), (-32, 34), (-95, 38), (-95, 16), (-24, -26), (-16, -68),
    ]
    ctx.new_path()
    ctx.move_to(*pts[0])
    for px, py in pts[1:]:
        ctx.line_to(px, py)
    ctx.close_path()
    rgba(ctx, hexc("#64748B"))
    ctx.fill_preserve()
    rgba(ctx, BLUE, 0.9)
    ctx.set_line_width(3.0)
    ctx.stroke()

    # Canopy
    ctx.save()
    ctx.translate(0, -52)
    ctx.scale(0.55, 1.45)
    ctx.arc(0, 0, 14, 0, math.tau)
    rgba(ctx, hexc("#E0F2FE"), 0.9)
    ctx.fill()
    ctx.restore()
    ctx.restore()


def draw_su57(ctx, x, y, s=1.0, angle=0.0, afterburner=0.8):
    """Top-down procedural Su-57 Felon twin-engine stealth silhouette."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(angle)
    ctx.scale(s, s)
    # Twin wide-spaced afterburners
    if afterburner > 0:
        fl = 58 + 26 * afterburner
        for ex in (-22, 22):
            ctx.new_path()
            ctx.move_to(ex - 9, 76)
            ctx.line_to(ex, 76 + fl)
            ctx.line_to(ex + 9, 76)
            ctx.close_path()
            rgba(ctx, hexc("#FB923C"), 0.88)
            ctx.fill()
            ctx.new_path()
            ctx.move_to(ex - 4, 76)
            ctx.line_to(ex, 76 + fl * 0.6)
            ctx.line_to(ex + 4, 76)
            ctx.close_path()
            rgba(ctx, WHITE, 0.95)
            ctx.fill()

    pts = [
        (0, -118), (15, -72), (32, -32), (104, 18), (104, 42), (40, 36),
        (56, 72), (32, 78), (24, 62), (12, 62), (0, 52), (-12, 62),
        (-24, 62), (-32, 78), (-56, 72), (-40, 36), (-104, 42), (-104, 18), (-32, -32), (-15, -72),
    ]
    ctx.new_path()
    ctx.move_to(*pts[0])
    for px, py in pts[1:]:
        ctx.line_to(px, py)
    ctx.close_path()
    rgba(ctx, hexc("#475569"))
    ctx.fill_preserve()
    rgba(ctx, RED, 0.9)
    ctx.set_line_width(3.0)
    ctx.stroke()

    ctx.save()
    ctx.translate(0, -56)
    ctx.scale(0.55, 1.55)
    ctx.arc(0, 0, 13, 0, math.tau)
    rgba(ctx, hexc("#FFE4E6"), 0.9)
    ctx.fill()
    ctx.restore()
    ctx.restore()


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#040812"))
    g.add_color_stop_rgb(0.5, *hexc("#0B1222"))
    g.add_color_stop_rgb(1, *hexc("#120912"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Scrolling tactical radar grid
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


def score_bar(ctx, f35_pts, su57_pts, t):
    rrect(ctx, 130, 88, 820, 92, 22)
    rgba(ctx, hexc("#0F172A"), 0.88)
    ctx.fill_preserve()
    rgba(ctx, GOLD, 0.75)
    ctx.set_line_width(3)
    ctx.stroke()

    text(ctx, "F-35", 260, 146, 44, BLUE, bold=True, stroke=(0, 0, 0), stroke_w=6)
    text(ctx, f"{f35_pts}  :  {su57_pts}", 540, 148, 52, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=7)
    text(ctx, "SU-57", 820, 146, 44, RED, bold=True, stroke=(0, 0, 0), stroke_w=6)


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
    text(ctx, val, 0, 12, 54, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=7)
    text(ctx, sub, 0, h / 2 - 30, 28, GREEN if win else hexc("#94A3B8"), bold=True)
    ctx.restore()


def draw_frame(ctx, t):
    draw_bg(ctx, t)

    # Determine round + score
    if t < 2.6:
        rnd = 0
        f_pts, s_pts = 0, 0
    elif t < 5.4:
        rnd = 1
        u = clamp((t - 2.6) / 2.8)
        f_pts, s_pts = (1 if u > 0.65 else 0), 0
    elif t < 8.2:
        rnd = 2
        u = clamp((t - 5.4) / 2.8)
        f_pts, s_pts = 1, (1 if u > 0.65 else 0)
    elif t < 11.0:
        rnd = 3
        u = clamp((t - 8.2) / 2.8)
        f_pts, s_pts = 1, (2 if u > 0.65 else 1)
    elif t < 13.6:
        rnd = 4
        u = clamp((t - 11.0) / 2.6)
        f_pts, s_pts = (2 if u > 0.65 else 1), 2
    else:
        rnd = 5
        f_pts, s_pts = 2, 2

    score_bar(ctx, f_pts, s_pts, t)

    if rnd == 0:
        # Intro clash
        u = ease_out_back(clamp(t / 0.6))
        draw_f35(ctx, lerp(-180, 320, u), 560, s=1.45, angle=0.35, afterburner=0.9 + 0.2 * math.sin(t * 20))
        draw_su57(ctx, lerp(W + 180, 760, u), 1080, s=1.45, angle=-0.35 - math.pi, afterburner=0.9 + 0.2 * math.cos(t * 20))

        # Diagonal clash flash
        rgba(ctx, GOLD, 0.22 + 0.1 * math.sin(t * 14))
        ctx.set_line_width(6)
        ctx.move_to(120, 960)
        ctx.line_to(960, 680)
        ctx.stroke()

        text(ctx, "5TH GEN SHOWDOWN", 540, 770, 56, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=10)
        text(ctx, "F-35  VS  SU-57", 540, 860, 78, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=12)
        text(ctx, "NO BIAS • PURE SPECS", 540, 1400, 36, BLUE, bold=True, stroke=(0, 0, 0), stroke_w=6)

    elif rnd in (1, 2, 3, 4):
        t0 = [0, 2.6, 5.4, 8.2, 11.0][rnd]
        u = clamp((t - t0) / 2.6)
        win_show = u > 0.62

        titles = {
            1: "ROUND 1: STEALTH (RCS)",
            2: "ROUND 2: SPEED & AGILITY",
            3: "ROUND 3: BVR MISSILE",
            4: "ROUND 4: COMBAT & FLEET",
        }
        cards = {
            1: (("F-35 LIGHTNING II", "0.005 m²", "GOLF-BALL STEALTH", True),
                ("SU-57 FELON", "0.1 - 0.5 m²", "LARGER RADAR RETURN", False)),
            2: (("F-35 LIGHTNING II", "MACH 1.6", "SINGLE ENGINE", False),
                ("SU-57 FELON", "MACH 2.0", "3D THRUST VECTORING", True)),
            3: (("F-35 LIGHTNING II", "160 KM", "AIM-120D AMRAAM", False),
                ("SU-57 FELON", "300+ KM", "R-37M HYPERSONIC", True)),
            4: (("F-35 LIGHTNING II", "1,000+ JETS", "COMBAT PROVEN", True),
                ("SU-57 FELON", "~30 JETS", "LIMITED FLEET", False)),
        }
        c_f35, c_su57 = cards[rnd]

        text(ctx, titles[rnd], 540, 285, 52, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=9)

        # Animated jets banking across their lanes
        jx = 230 + math.sin(t * 2.5) * 28
        draw_f35(ctx, jx, 540, s=1.18, angle=0.12 * math.sin(t * 3), afterburner=1.0)
        draw_su57(ctx, W - jx, 1040, s=1.18, angle=-math.pi + 0.12 * math.cos(t * 3), afterburner=1.0)

        # Stat cards
        stat_card(ctx, 640, 540, 540, 240, c_f35[0], c_f35[1], "+1 POINT" if (win_show and c_f35[3]) else c_f35[2],
                  BLUE, win=(win_show and c_f35[3]), u=u)
        stat_card(ctx, 440, 1040, 540, 240, c_su57[0], c_su57[1], "+1 POINT" if (win_show and c_su57[3]) else c_su57[2],
                  RED, win=(win_show and c_su57[3]), u=u)

        # Round progress pips
        for i in range(1, 5):
            px = 420 + (i - 1) * 80
            ctx.arc(px, 1340, 14 if i == rnd else 9, 0, math.tau)
            rgba(ctx, GOLD if i <= rnd else hexc("#334155"))
            ctx.fill()

    else:
        # Climax 2-2 tie + comment trigger
        u = clamp((t - 13.6) / 1.4)
        # Jets pass each other firing flares
        draw_f35(ctx, lerp(240, 840, u), lerp(680, 480, u), s=1.15, angle=0.9, afterburner=1.2)
        draw_su57(ctx, lerp(840, 240, u), lerp(1020, 820, u), s=1.15, angle=-2.2, afterburner=1.2)

        text(ctx, "TIE:  2 - 2", 540, 740, 84, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=12)
        text(ctx, "WHO WINS IN REAL WAR?", 540, 845, 50, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=9)
        text(ctx, "COMMENT: F-35 OR SU-57!", 540, 1290, 48, BLUE, bold=True, stroke=(0, 0, 0), stroke_w=9)

    # Loop crossfade
    if t > DUR - 0.35:
        lu = clamp((t - (DUR - 0.35)) / 0.35)
        ctx.push_group()
        draw_frame(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lu)


def build_audio(wav_path: Path):
    music = pulse_music(DUR, bpm=BPM, seed=42)
    mix = music * 0.42
    bank = sfx_bank()
    n = len(mix)

    def add_sfx(key, at, vol=0.65):
        sig = bank[key]
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    add_sfx("boom", 0.05, 0.8)
    for rt in (2.6, 5.4, 8.2, 11.0):
        add_sfx("whoosh", rt, 0.7)
        add_sfx("zap", rt + 1.6, 0.65)
    add_sfx("boom", 13.6, 0.9)
    add_sfx("shimmer", 13.8, 0.6)

    peak = np.max(np.abs(mix))
    if peak > 0.95:
        mix = mix / peak * 0.92
    pcm = (np.clip(mix, -1.0, 1.0) * 32767).astype(np.int16)
    import wave
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def main():
    preview_dir = _ROOT / "output" / "preview"
    preview_dir.mkdir(parents=True, exist_ok=True)
    shorts_dir = _ROOT / "output" / "shorts"
    shorts_dir.mkdir(parents=True, exist_ok=True)
    work_dir = _ROOT / "output" / "work" / NAME
    work_dir.mkdir(parents=True, exist_ok=True)

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)

    # Save 6-tile preview sheet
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

    # Dedicated high-contrast 1080x1920 thumbnail
    draw_bg(ctx, 0.4)
    # Split diagonal glow
    ctx.new_path()
    ctx.move_to(0, 0)
    ctx.line_to(W, 0)
    ctx.line_to(W, 820)
    ctx.line_to(0, 1100)
    ctx.close_path()
    rgba(ctx, BLUE, 0.14)
    ctx.fill()

    ctx.new_path()
    ctx.move_to(0, 1100)
    ctx.line_to(W, 820)
    ctx.line_to(W, H)
    ctx.line_to(0, H)
    ctx.close_path()
    rgba(ctx, RED, 0.14)
    ctx.fill()

    # Clash line
    ctx.move_to(0, 1100)
    ctx.line_to(W, 820)
    rgba(ctx, GOLD, 0.85)
    ctx.set_line_width(8)
    ctx.stroke()

    draw_f35(ctx, 320, 620, s=1.85, angle=0.52, afterburner=1.2)
    draw_su57(ctx, 760, 1240, s=1.85, angle=-2.62, afterburner=1.2)

    text(ctx, "5TH GEN WAR", 540, 210, 86, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "F-35 VS SU-57", 540, 325, 108, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=16)

    rrect(ctx, 130, 1490, 820, 150, 30)
    rgba(ctx, hexc("#B91C1C"), 0.94)
    ctx.fill_preserve()
    rgba(ctx, GOLD)
    ctx.set_line_width(6)
    ctx.stroke()
    text(ctx, "KAUN JEETEGA?", 540, 1588, 76, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=12)
    text(ctx, "REALITY SHIFT", 540, 1705, 38, GOLD, bold=True)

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
