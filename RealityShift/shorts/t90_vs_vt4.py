"""Reality Shift No-VO Short: T-90 Bhishma (India) vs VT-4 (Pakistan) - Tank Battle (18.0s, Music + SFX only).

Action beats:
  0.0-2.5s : Both tanks roll in across desert dunes with India & Pakistan flags + laser lock
  2.5-6.0s : VT-4 fires APFSDS shell; T-90 Kontakt-5 ERA armor blocks it with sparks
  6.0-9.5s : T-90 Bhishma locks laser rangefinder & fires Invar ATGM missile
  9.5-13.0s: VT-4 pops smoke screen & reverses as Invar closes in
 13.0-15.5s: Direct hit explosion + screen shake + VT-4 knocked out smoking
 15.5-18.0s: T-90 Bhishma victory roll + debate hook + loop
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

from core.engine import (  # noqa: E402
    FPS,
    H,
    OUT_DIR,
    SR,
    W,
    circle,
    clamp,
    ease_in_out,
    ease_out_back,
    glow,
    hexc,
    lerp,
    pulse_music,
    rrect,
    sfx_bank,
    text,
    write_wav,
)
from shorts.tejas_mk2_vs_jf17 import draw_india_flag, draw_pak_flag  # noqa: E402

TOPIC = "T90 BHISHMA VS VT4 TANK BATTLE"
DUR = 18.0
BPM = 130

SKY_TOP = hexc("#141B29")
SKY_BOT = hexc("#3B281E")
SAND = hexc("#8B6843")
SAND_DARK = hexc("#5C4128")
SAFFRON = hexc("#FF9933")
INDIA_G = hexc("#138808")
PAK_G = hexc("#16A34A")
GOLD = hexc("#FFD166")
CYAN = hexc("#38BDF8")
GREEN = hexc("#22C55E")
RED = hexc("#EF4444")
WHITE = (1.0, 1.0, 1.0)
SILVER = hexc("#CBD5E1")

_FIRST = []


def draw_tank(ctx, x, y, s, t, body_col, trim_col, flip=False, barrel_ang=0.0, is_india=True, recoil=0.0):
    """Detailed procedural main battle tank with tracks, ERA hull, rotating turret, barrel, and flag."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)

    # Shadow
    ctx.save()
    ctx.scale(1.0, 0.22)
    ctx.arc(0, 60, 145, 0, math.tau)
    ctx.set_source_rgba(0, 0, 0, 0.45)
    ctx.fill()
    ctx.restore()

    # Track assembly
    rrect(ctx, -135, -22, 270, 52, 24)
    ctx.set_source_rgb(*hexc("#1E242B"))
    ctx.fill_preserve()
    ctx.set_line_width(3)
    ctx.set_source_rgb(*hexc("#475569"))
    ctx.stroke()

    for wx in range(-105, 110, 42):
        circle(ctx, wx, 4, 16, hexc("#334155"))
        circle(ctx, wx, 4, 7, hexc("#64748B"))

    # Hull + ERA blocks
    ctx.move_to(-125, -20)
    ctx.line_to(-105, -56)
    ctx.line_to(110, -56)
    ctx.line_to(136, -24)
    ctx.line_to(125, -20)
    ctx.close_path()
    ctx.set_source_rgb(*body_col)
    ctx.fill_preserve()
    ctx.set_line_width(3)
    ctx.set_source_rgb(*trim_col)
    ctx.stroke()

    # Turret + Gun Barrel (with recoil)
    ctx.save()
    ctx.translate(-8, -56)
    ctx.rotate(barrel_ang)
    # 125mm smoothbore barrel
    rx = -recoil * 18
    rrect(ctx, 40 + rx, -7, 130, 14, 3)
    ctx.set_source_rgb(*body_col)
    ctx.fill_preserve()
    ctx.set_line_width(2)
    ctx.set_source_rgb(*trim_col)
    ctx.stroke()
    # Bore evacuator
    rrect(ctx, 88 + rx, -10, 26, 20, 4)
    ctx.set_source_rgb(*trim_col)
    ctx.fill()
    ctx.restore()

    # Turret dome
    ctx.move_to(-74, -56)
    ctx.line_to(-52, -98)
    ctx.line_to(48, -98)
    ctx.line_to(78, -68)
    ctx.line_to(62, -56)
    ctx.close_path()
    ctx.set_source_rgb(*body_col)
    ctx.fill_preserve()
    ctx.set_line_width(3)
    ctx.set_source_rgb(*trim_col)
    ctx.stroke()

    # Flag pole
    ctx.move_to(-50, -98)
    ctx.line_to(-50, -150)
    ctx.set_source_rgb(*SILVER)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()

    # Upright country flag above turret
    fx = x + (50 if flip else -50) * s
    fy = y - 150 * s
    if is_india:
        draw_india_flag(ctx, fx, fy, w=int(56 * s), h=int(36 * s))
    else:
        draw_pak_flag(ctx, fx, fy, w=int(56 * s), h=int(36 * s))


def draw_shell(ctx, x, y, ang, col=GOLD):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    g = cairo.LinearGradient(-10, 0, -110, 0)
    g.add_color_stop_rgba(0.0, 1.0, 0.95, 0.7, 0.95)
    g.add_color_stop_rgba(0.5, 1.0, 0.55, 0.1, 0.65)
    g.add_color_stop_rgba(1.0, 1.0, 0.2, 0.0, 0.0)
    ctx.set_source(g)
    ctx.move_to(-10, -6)
    ctx.line_to(-110, -14)
    ctx.line_to(-110, 14)
    ctx.line_to(-10, 6)
    ctx.close_path()
    ctx.fill()
    rrect(ctx, -14, -4, 34, 8, 3)
    ctx.set_source_rgb(*WHITE)
    ctx.fill()
    ctx.move_to(20, -4)
    ctx.line_to(34, 0)
    ctx.line_to(20, 4)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill()
    ctx.restore()


def draw_smoke_puff(ctx, x, y, u, seed=0):
    if u <= 0 or u >= 1:
        return
    for i in range(7):
        ang = -0.3 - i * 0.22 + math.sin(seed + i) * 0.1
        dist = u * (70 + i * 22)
        px = x + math.cos(ang) * dist
        py = y + math.sin(ang) * dist
        r = 26 + u * 48
        circle(ctx, px, py, r, SILVER, a=(1.0 - u) * 0.55)


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 1180)
    g.add_color_stop_rgb(0.0, *SKY_TOP)
    g.add_color_stop_rgb(1.0, *SKY_BOT)
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, 1280)
    ctx.fill()

    # Desert hills
    ctx.move_to(-80, 1120)
    ctx.line_to(280, 980)
    ctx.line_to(620, 1060)
    ctx.line_to(960, 960)
    ctx.line_to(W + 80, 1090)
    ctx.line_to(W + 80, 1220)
    ctx.line_to(-80, 1220)
    ctx.close_path()
    ctx.set_source_rgb(*SAND_DARK)
    ctx.fill()

    # Ground
    g2 = cairo.LinearGradient(0, 1120, 0, H + 80)
    g2.add_color_stop_rgb(0.0, *SAND)
    g2.add_color_stop_rgb(1.0, *hexc("#382617"))
    ctx.set_source(g2)
    ctx.rectangle(-80, 1120, W + 160, H - 1040)
    ctx.fill()


def banner(ctx, title, sub, col=GOLD):
    rrect(ctx, 75, 95, 930, 145, 24)
    ctx.set_source_rgba(0.04, 0.06, 0.12, 0.92)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*col)
    ctx.stroke()
    text(ctx, title, W / 2, 150, 48, col, stroke=(0, 0, 0), stroke_w=6)
    text(ctx, sub, W / 2, 206, 32, WHITE, stroke=(0, 0, 0), stroke_w=4)


def draw_frame_raw(ctx, t):
    sx = math.sin(t * 58) * 18 * math.exp(-(t - 13.0) * 4.5) if 13.0 <= t <= 14.0 else 0.0
    sy = math.cos(t * 49) * 14 * math.exp(-(t - 13.0) * 4.5) if 13.0 <= t <= 14.0 else 0.0
    ctx.save()
    ctx.translate(sx, sy)
    draw_bg(ctx, t)

    t90_c, t90_t = hexc("#556B2F"), hexc("#A3B18A")
    vt4_c, vt4_t = hexc("#6B5B45"), hexc("#B0A18E")

    if t < 2.5:
        u = ease_out_back(clamp(t / 0.9))
        tx = lerp(-240, 260, u)
        vx = lerp(W + 240, 820, u)
        draw_tank(ctx, tx, 1280, 1.12, t, t90_c, t90_t, is_india=True)
        draw_tank(ctx, vx, 1280, 1.12, t, vt4_c, vt4_t, flip=True, is_india=False)
        banner(ctx, "T-90 BHISHMA VS VT-4", "BORDER TANK DUEL!", GOLD)

    elif t < 6.0:
        # VT-4 fires APFSDS, T-90 Kontakt-5 ERA blocks it
        recoil_v = clamp(1.0 - (t - 2.8) / 0.5) if t >= 2.8 else 0.0
        draw_tank(ctx, 260, 1280, 1.12, t, t90_c, t90_t, is_india=True)
        draw_tank(ctx, 820, 1280, 1.12, t, vt4_c, vt4_t, flip=True, is_india=False, recoil=recoil_v)
        mu = clamp((t - 2.85) / 1.1)
        if 0 < mu < 1:
            mx = lerp(640, 380, mu)
            draw_shell(ctx, mx, 1205, math.pi, RED)
        if t >= 3.95:
            eu = clamp((t - 3.95) / 0.8)
            if eu < 1:
                glow(ctx, 370, 1215, 130 * eu + 40, GOLD, (1.0 - eu) * 0.95)
        banner(ctx, "VT-4 FIRES 125MM SHELL!", "T-90 KONTAKT-5 ERA BLOCKS IT!", CYAN if t >= 3.95 else RED)

    elif t < 9.5:
        # T-90 locks green laser & fires Invar ATGM
        recoil_t = clamp(1.0 - (t - 7.1) / 0.5) if t >= 7.1 else 0.0
        draw_tank(ctx, 260, 1280, 1.12, t, t90_c, t90_t, is_india=True, recoil=recoil_t)
        draw_tank(ctx, 820, 1280, 1.12, t, vt4_c, vt4_t, flip=True, is_india=False)
        # Green laser beam
        ctx.move_to(430, 1200)
        ctx.line_to(770, 1215)
        ctx.set_source_rgba(0.13, 0.77, 0.37, 0.75)
        ctx.set_line_width(4)
        ctx.stroke()
        mu = clamp((t - 7.15) / 2.2)
        if mu > 0:
            mx = lerp(450, 680, mu)
            draw_shell(ctx, mx, 1205, 0.0, SAFFRON)
        banner(ctx, "LASER LOCKED!", "T-90 FIRES INVAR ATGM!", SAFFRON)

    elif t < 13.0:
        # VT-4 pops smoke & reverses as Invar closes in
        u = (t - 9.5) / 3.5
        vx = lerp(820, 890, u)
        draw_tank(ctx, 250, 1280, 1.10, t, t90_c, t90_t, is_india=True)
        draw_tank(ctx, vx, 1280, 1.10, t, vt4_c, vt4_t, flip=True, is_india=False)
        draw_smoke_puff(ctx, vx - 60, 1180, (u * 1.4) % 1.0, seed=3)
        mx = lerp(480, vx - 75, ease_in_out(u))
        draw_shell(ctx, mx, 1205 - math.sin(u * math.pi) * 40, 0.0, SAFFRON)
        text(ctx, f"IMPACT {max(0.1, 1.5 * (1 - u)):.1f} KM", vx, 1020, 30, RED, stroke=(0, 0, 0), stroke_w=4)
        banner(ctx, "VT-4 POPS SMOKE!", "INVAR ATGM LOCKED ON!", RED)

    elif t < 15.5:
        # Direct hit explosion
        u = (t - 13.0) / 2.5
        draw_tank(ctx, 280 + u * 80, 1280, 1.12, t, t90_c, t90_t, is_india=True)
        draw_tank(ctx, 880, 1280 + u * 10, 1.12, t, hexc("#2B2623"), hexc("#4A403A"), flip=True, is_india=False, barrel_ang=0.25 * u)
        eu = clamp(u * 1.3)
        if eu < 1.0:
            glow(ctx, 860, 1200, 260 * eu + 60, GOLD, (1.0 - eu) * 0.95)
            glow(ctx, 860, 1200, 170 * eu + 40, RED, (1.0 - eu) * 0.90)
        draw_smoke_puff(ctx, 860, 1160, (u * 1.2) % 1.0, seed=7)
        banner(ctx, "DIRECT HIT!", "VT-4 KNOCKED OUT!", GREEN)

    else:
        # T-90 Bhishma victory roll + debate loop
        u = (t - 15.5) / 2.5
        tx = lerp(360, 540, ease_out_back(clamp(u * 1.5)))
        glow(ctx, tx, 1220, 220, SAFFRON, 0.25)
        draw_tank(ctx, tx, 1280, 1.35, t, t90_c, t90_t, is_india=True)
        rrect(ctx, 95, 760, 890, 240, 28)
        ctx.set_source_rgba(0.04, 0.06, 0.12, 0.94)
        ctx.fill_preserve()
        ctx.set_line_width(6)
        ctx.set_source_rgb(*GOLD)
        ctx.stroke()
        text(ctx, "T-90 BHISHMA WINS!", W / 2, 840, 60, GREEN, stroke=(0, 0, 0), stroke_w=7)
        text(ctx, "AGREE OR DISAGREE? COMMENT!", W / 2, 930, 40, GOLD, stroke=(0, 0, 0), stroke_w=5)
        banner(ctx, "INDIA DOMINATES GROUND", "T-90S BHISHMA VICTORY", SAFFRON)

    text(ctx, "@REALITYSHIFTBYANKIT", W / 2, 1780, 30, SILVER, a=0.75, stroke=(0, 0, 0), stroke_w=3)
    ctx.restore()


def draw_frame(ctx, t):
    draw_frame_raw(ctx, t)
    if t >= 17.2:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_frame_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease_in_out((t - 17.2) / 0.75))


def build_audio(path: Path):
    n = int(SR * DUR)
    mix = pulse_music(DUR, bpm=BPM, seed=210) * 0.45
    bank = sfx_bank()

    def put(name, at, vol=0.60):
        sig = bank.get(name)
        if sig is None:
            return
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    put("whoosh", 0.10, 0.55)
    put("boom", 2.80, 0.70)
    put("zap", 3.95, 0.65)
    put("beep", 6.20, 0.55)
    put("boom", 7.10, 0.75)
    put("tick", 10.2, 0.45)
    put("tick", 11.2, 0.50)
    put("tick", 12.2, 0.55)
    put("boom", 13.0, 0.95)
    put("shimmer", 15.6, 0.60)

    peak = np.max(np.abs(mix))
    if peak > 0.92:
        mix *= 0.92 / peak
    write_wav(path, mix)


def thumbnail(ctx):
    draw_frame_raw(ctx, 8.2)
    rrect(ctx, 95, 620, 890, 220, 28)
    ctx.set_source_rgb(0.04, 0.06, 0.12)
    ctx.fill_preserve()
    ctx.set_line_width(7)
    ctx.set_source_rgb(*GOLD)
    ctx.stroke()
    text(ctx, "T-90 BHISHMA VS VT-4", W / 2, 695, 58, GOLD, stroke=(0, 0, 0), stroke_w=8)
    text(ctx, "REAL TANK BATTLE!", W / 2, 780, 48, RED, stroke=(0, 0, 0), stroke_w=6)


def main():
    out_shorts = OUT_DIR / "shorts"
    out_prev = OUT_DIR / "preview"
    work = OUT_DIR / "work" / "t90_vs_vt4"
    out_shorts.mkdir(parents=True, exist_ok=True)
    out_prev.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)

    raw = work / "raw.mp4"
    aud = work / "audio.wav"
    final = out_shorts / "t90_vs_vt4_short.mp4"
    thumb_path = out_prev / "t90_vs_vt4_thumb.png"

    build_audio(aud)

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", str(raw),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(FPS * DUR)):
        draw_frame(ctx, f / FPS)
        proc.stdin.write(surf.get_data())
    proc.stdin.close()
    proc.wait()

    subprocess.run([
        "ffmpeg", "-y", "-i", str(raw), "-i", str(aud),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(final),
    ], check=True)

    tsurf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    thumbnail(cairo.Context(tsurf))
    tsurf.write_to_png(str(thumb_path))
    print(f"DONE: {final}")
    print(f"THUMB: {thumb_path}")


if __name__ == "__main__":
    main()
