"""Reality Shift No-VO Short: Tejas Mk2 vs JF-17 Block 3 - Supersonic Dogfight (18.0s, Music + SFX only).

Action beats:
  0.0-2.5s : Head-to-head supersonic intercept + radar lock
  2.5-6.0s : JF-17 fires PL-15E; Tejas Mk2 pops flares & evades
  6.0-9.5s : Tejas Mk2 locks Uttam AESA radar & fires Astra Mk2
  9.5-13.0s: High-G chase; JF-17 drops flares as Astra closes in
 13.0-15.5s: Direct hit shockwave + JF-17 spirals down smoking
 15.5-18.0s: Tejas Mk2 victory flyby + debate hook + loop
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
    line,
    pulse_music,
    rrect,
    sfx_bank,
    text,
    write_wav,
)

TOPIC = "TEJAS MK2 VS JF-17 BLOCK 3 DOGFIGHT"
DUR = 18.0
BPM = 132

NAVY = hexc("#070D19")
NAVY_MID = hexc("#11213B")
SAFFRON = hexc("#FF9933")
INDIA_G = hexc("#138808")
CYAN = hexc("#38BDF8")
GOLD = hexc("#FFD166")
GREEN = hexc("#22C55E")
RED = hexc("#EF4444")
PAK_G = hexc("#16A34A")
WHITE = (1.0, 1.0, 1.0)
SILVER = hexc("#CBD5E1")
DARK_STEEL = hexc("#475569")

_FIRST = []


def draw_india_flag(ctx, x, y, w=56, h=36):
    """Draw upright Indian Tricolor flag with Ashoka Chakra."""
    ctx.save()
    ctx.translate(x - w / 2, y - h / 2)
    sh = h / 3.0
    ctx.rectangle(0, 0, w, sh)
    ctx.set_source_rgb(*SAFFRON)
    ctx.fill()
    ctx.rectangle(0, sh, w, sh)
    ctx.set_source_rgb(*WHITE)
    ctx.fill()
    ctx.rectangle(0, 2 * sh, w, sh)
    ctx.set_source_rgb(*INDIA_G)
    ctx.fill()
    ctx.arc(w / 2, h / 2, sh * 0.42, 0, math.tau)
    ctx.set_source_rgb(0.05, 0.15, 0.55)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.rectangle(0, 0, w, h)
    ctx.set_source_rgb(*WHITE)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def draw_pak_flag(ctx, x, y, w=56, h=36):
    """Draw upright Pakistan flag with crescent and star."""
    ctx.save()
    ctx.translate(x - w / 2, y - h / 2)
    ww = w * 0.25
    ctx.rectangle(0, 0, ww, h)
    ctx.set_source_rgb(*WHITE)
    ctx.fill()
    ctx.rectangle(ww, 0, w - ww, h)
    ctx.set_source_rgb(*PAK_G)
    ctx.fill()
    cx, cy = ww + (w - ww) * 0.48, h / 2
    ctx.arc(cx, cy, h * 0.28, 0, math.tau)
    ctx.set_source_rgb(*WHITE)
    ctx.fill()
    ctx.arc(cx + h * 0.08, cy - h * 0.05, h * 0.22, 0, math.tau)
    ctx.set_source_rgb(*PAK_G)
    ctx.fill()
    ctx.arc(cx + h * 0.17, cy - h * 0.12, h * 0.07, 0, math.tau)
    ctx.set_source_rgb(*WHITE)
    ctx.fill()
    ctx.rectangle(0, 0, w, h)
    ctx.set_source_rgb(*WHITE)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def draw_tejas_mk2(ctx, x, y, s, t, ang=0.0, flip=False, burner=1.0, flag=True):
    """Tejas Mk2 delta-wing + canards + IAF roundel."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(-s if flip else s, s)

    if burner > 0:
        fl = (75 + 22 * math.sin(t * 48)) * burner
        g = cairo.LinearGradient(-130, 0, -130 - fl, 0)
        g.add_color_stop_rgba(0.0, 1.0, 0.96, 0.65, 0.95)
        g.add_color_stop_rgba(0.5, 1.0, 0.55, 0.10, 0.80)
        g.add_color_stop_rgba(1.0, 1.0, 0.20, 0.00, 0.0)
        ctx.set_source(g)
        ctx.move_to(-126, -14)
        ctx.line_to(-126 - fl, 0)
        ctx.line_to(-126, 14)
        ctx.close_path()
        ctx.fill()

    ctx.move_to(-120, 0)
    ctx.line_to(-20, -108)
    ctx.line_to(35, -18)
    ctx.line_to(35, 18)
    ctx.line_to(-20, 108)
    ctx.close_path()
    ctx.set_source_rgb(*hexc("#64748B"))
    ctx.fill_preserve()
    ctx.set_line_width(3)
    ctx.set_source_rgb(*SILVER)
    ctx.stroke()

    for sy in (-1, 1):
        ctx.move_to(55, sy * 14)
        ctx.line_to(25, sy * 56)
        ctx.line_to(82, sy * 18)
        ctx.close_path()
        ctx.set_source_rgb(*hexc("#94A3B8"))
        ctx.fill()

    ctx.move_to(-130, -14)
    ctx.line_to(90, -16)
    ctx.line_to(165, 0)
    ctx.line_to(90, 16)
    ctx.line_to(-130, 14)
    ctx.close_path()
    ctx.set_source_rgb(*hexc("#94A3B8"))
    ctx.fill_preserve()
    ctx.set_line_width(3)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()

    ctx.save()
    ctx.translate(72, 0)
    ctx.scale(2.8, 0.7)
    ctx.arc(0, 0, 12, 0, math.tau)
    ctx.restore()
    ctx.set_source_rgb(*CYAN)
    ctx.fill()

    for ry in (-56, 56):
        ctx.arc(-40, ry, 14, 0, math.tau)
        ctx.set_source_rgb(*SAFFRON)
        ctx.fill()
        ctx.arc(-40, ry, 9, 0, math.tau)
        ctx.set_source_rgb(*WHITE)
        ctx.fill()
        ctx.arc(-40, ry, 5, 0, math.tau)
        ctx.set_source_rgb(*INDIA_G)
        ctx.fill()

    ctx.restore()
    if flag:
        draw_india_flag(ctx, x, y - 95 * s, w=int(58 * s), h=int(38 * s))


def draw_jf17(ctx, x, y, s, t, ang=0.0, flip=False, burner=1.0, flag=True):
    """JF-17 Block 3 swept-wing fighter."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(-s if flip else s, s)

    if burner > 0:
        fl = (65 + 18 * math.sin(t * 45)) * burner
        g = cairo.LinearGradient(-122, 0, -122 - fl, 0)
        g.add_color_stop_rgba(0.0, 0.9, 0.9, 1.0, 0.90)
        g.add_color_stop_rgba(0.5, 0.9, 0.4, 0.15, 0.75)
        g.add_color_stop_rgba(1.0, 0.8, 0.1, 0.0, 0.0)
        ctx.set_source(g)
        ctx.move_to(-118, -12)
        ctx.line_to(-118 - fl, 0)
        ctx.line_to(-118, 12)
        ctx.close_path()
        ctx.fill()

    for sy in (-1, 1):
        ctx.move_to(-25, sy * 16)
        ctx.line_to(-75, sy * 98)
        ctx.line_to(-100, sy * 92)
        ctx.line_to(-78, sy * 16)
        ctx.close_path()
        ctx.set_source_rgb(*DARK_STEEL)
        ctx.fill_preserve()
        ctx.set_line_width(3)
        ctx.set_source_rgb(*SILVER)
        ctx.stroke()

        ctx.move_to(-96, sy * 12)
        ctx.line_to(-124, sy * 48)
        ctx.line_to(-134, sy * 42)
        ctx.line_to(-118, sy * 12)
        ctx.close_path()
        ctx.set_source_rgb(*DARK_STEEL)
        ctx.fill()

    ctx.move_to(-122, -13)
    ctx.line_to(82, -15)
    ctx.line_to(152, 0)
    ctx.line_to(82, 15)
    ctx.line_to(-122, 13)
    ctx.close_path()
    ctx.set_source_rgb(*hexc("#64748B"))
    ctx.fill_preserve()
    ctx.set_line_width(3)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()

    ctx.save()
    ctx.translate(65, 0)
    ctx.scale(2.5, 0.65)
    ctx.arc(0, 0, 11, 0, math.tau)
    ctx.restore()
    ctx.set_source_rgb(*GOLD)
    ctx.fill()

    for ry in (-56, 56):
        ctx.arc(-62, ry, 12, 0, math.tau)
        ctx.set_source_rgb(*PAK_G)
        ctx.fill()
        ctx.arc(-62, ry, 6, 0, math.tau)
        ctx.set_source_rgb(*WHITE)
        ctx.fill()

    ctx.restore()
    if flag:
        draw_pak_flag(ctx, x, y - 95 * s, w=int(58 * s), h=int(38 * s))


def draw_missile(ctx, x, y, ang, col=GOLD):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    # Smoke trail
    g = cairo.LinearGradient(-14, 0, -140, 0)
    g.add_color_stop_rgba(0.0, 1.0, 0.9, 0.7, 0.90)
    g.add_color_stop_rgba(0.4, 1.0, 0.5, 0.1, 0.60)
    g.add_color_stop_rgba(1.0, 0.8, 0.8, 0.8, 0.0)
    ctx.set_source(g)
    ctx.move_to(-14, -7)
    ctx.line_to(-140, -18)
    ctx.line_to(-140, 18)
    ctx.line_to(-14, 7)
    ctx.close_path()
    ctx.fill()
    # Body
    rrect(ctx, -18, -5, 42, 10, 4)
    ctx.set_source_rgb(*WHITE)
    ctx.fill()
    ctx.move_to(24, -5)
    ctx.line_to(38, 0)
    ctx.line_to(24, 5)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill()
    ctx.restore()


def draw_flares(ctx, x, y, u, seed=0):
    if u <= 0 or u >= 1:
        return
    for i in range(6):
        ang = (i - 2.5) * 0.28 + math.sin(seed + i * 3.1) * 0.15
        dist = u * (130 + i * 25)
        fx = x - math.cos(ang) * dist
        fy = y + math.sin(ang) * dist + u * u * 90
        a = (1.0 - u) * 0.95
        glow(ctx, fx, fy, 34, GOLD, a * 0.6)
        circle(ctx, fx, fy, 9 * (1.0 - u * 0.4), WHITE, a=a)


def target_box(ctx, x, y, col=RED, label="LOCK"):
    s = 96
    ctx.set_source_rgb(*col)
    ctx.set_line_width(4)
    for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        cx, cy = x + dx * s, y + dy * s
        ctx.move_to(cx - dx * 28, cy)
        ctx.line_to(cx, cy)
        ctx.line_to(cx, cy - dy * 28)
    ctx.stroke()
    text(ctx, label, x, y + s + 34, 26, col, stroke=(0, 0, 0), stroke_w=3)


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, *NAVY)
    g.add_color_stop_rgb(0.5, *NAVY_MID)
    g.add_color_stop_rgb(1.0, *NAVY)
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Scrolling speed clouds/streaks
    ctx.set_source_rgba(1, 1, 1, 0.10)
    ctx.set_line_width(3)
    for i in range(14):
        sy = 260 + i * 110
        sx = ((W + 400) - (t * (420 + (i % 4) * 140) + i * 230) % (W + 400)) - 200
        ctx.move_to(sx, sy)
        ctx.line_to(sx + 160, sy)
    ctx.stroke()


def banner(ctx, title, sub, col=GOLD):
    rrect(ctx, 80, 95, 920, 145, 24)
    ctx.set_source_rgba(0.04, 0.07, 0.15, 0.90)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*col)
    ctx.stroke()
    text(ctx, title, W / 2, 150, 50, col, stroke=(0, 0, 0), stroke_w=6)
    text(ctx, sub, W / 2, 206, 32, WHITE, stroke=(0, 0, 0), stroke_w=4)


def draw_frame_raw(ctx, t):
    # Screen shake on direct hit (13.0-13.8s)
    sx = math.sin(t * 55) * 18 * math.exp(-(t - 13.0) * 4.5) if 13.0 <= t <= 14.0 else 0.0
    sy = math.cos(t * 48) * 14 * math.exp(-(t - 13.0) * 4.5) if 13.0 <= t <= 14.0 else 0.0
    ctx.save()
    ctx.translate(sx, sy)
    draw_bg(ctx, t)

    if t < 2.5:
        # Scene 1: Head-to-head intercept
        u = ease_out_back(clamp(t / 0.8))
        tx, ty = lerp(-220, 290, u), 700 + math.sin(t * 4) * 10
        jx, jy = lerp(W + 220, 790, u), 1160 - math.sin(t * 4) * 10
        draw_tejas_mk2(ctx, tx, ty, 1.35, t, ang=0.14)
        draw_jf17(ctx, jx, jy, 1.35, t, ang=-0.14, flip=True)
        if t > 0.9:
            target_box(ctx, jx, jy, RED, "JF-17 LOCKED")
            target_box(ctx, tx, ty, CYAN, "TEJAS MK2")
        banner(ctx, "TEJAS MK2 VS JF-17 BLK 3", "SUPERSONIC DOGFIGHT!", GOLD)

    elif t < 6.0:
        # Scene 2: JF-17 fires PL-15E, Tejas Mk2 pops flares & dodges
        u = (t - 2.5) / 3.5
        jx, jy = 800, 1220 - u * 120
        dodge = ease_in_out(clamp((t - 3.6) / 1.2))
        tx, ty = 260 + u * 80, lerp(780, 480, dodge)
        draw_jf17(ctx, jx, jy, 1.30, t, ang=-0.18, flip=True)
        draw_tejas_mk2(ctx, tx, ty, 1.30, t, ang=-0.45 * math.sin(dodge * math.pi))
        # PL-15E missile flies from JF-17 past Tejas's old position
        mu = clamp((t - 2.8) / 2.0)
        if mu > 0:
            mx = lerp(jx - 60, -180, mu)
            my = lerp(jy - 20, 820, mu)
            draw_missile(ctx, mx, my, math.pi + 0.18, RED)
        draw_flares(ctx, tx, ty, clamp((t - 3.4) / 1.6), seed=1)
        banner(ctx, "JF-17 FIRES PL-15E!", "TEJAS MK2 POPS FLARES & DODGES!", CYAN if dodge > 0.4 else RED)

    elif t < 9.5:
        # Scene 3: Tejas Mk2 locks Uttam AESA radar & launches Astra Mk2
        u = (t - 6.0) / 3.5
        tx, ty = 240, 620 + math.sin(t * 3) * 14
        jx, jy = 810, 1140 + math.sin(t * 4) * 18
        # Radar cone from Tejas to JF-17
        g = cairo.LinearGradient(tx + 100, ty, jx, jy)
        g.add_color_stop_rgba(0.0, 0.22, 0.74, 0.97, 0.45)
        g.add_color_stop_rgba(1.0, 0.22, 0.74, 0.97, 0.05)
        ctx.set_source(g)
        ctx.move_to(tx + 120, ty)
        ctx.line_to(jx + 100, jy - 130)
        ctx.line_to(jx - 100, jy + 130)
        ctx.close_path()
        ctx.fill()

        draw_tejas_mk2(ctx, tx, ty, 1.32, t, ang=0.35)
        draw_jf17(ctx, jx, jy, 1.32, t, ang=-0.12, flip=True)
        target_box(ctx, jx, jy, GREEN, "UTTAM AESA LOCK")
        mu = clamp((t - 7.1) / 2.2)
        if mu > 0:
            mx = lerp(tx + 90, jx - 110, mu)
            my = lerp(ty + 40, jy - 40, mu)
            draw_missile(ctx, mx, my, math.atan2(jy - ty, jx - tx), SAFFRON)
        banner(ctx, "UTTAM AESA LOCK!", "TEJAS MK2 FIRES ASTRA MK-2!", SAFFRON)

    elif t < 13.0:
        # Scene 4: High-G chase, JF-17 drops flares as Astra closes in
        u = (t - 9.5) / 3.5
        jx, jy = 780, 960 + math.sin(t * 7) * 75
        tx, ty = 200, 740 + math.sin(t * 5) * 30
        draw_tejas_mk2(ctx, tx, ty, 1.15, t, ang=0.18)
        draw_jf17(ctx, jx, jy, 1.38, t, ang=0.28 * math.cos(t * 7), flip=True)
        draw_flares(ctx, jx, jy, (u * 1.4) % 1.0, seed=2)
        mx = lerp(340, jx - 75, ease_in_out(u))
        my = lerp(780, jy, ease_in_out(u))
        draw_missile(ctx, mx, my, math.atan2(jy - 780, jx - 340), SAFFRON)
        target_box(ctx, jx, jy, RED, f"IMPACT {max(0.1, 1.2 * (1 - u)):.1f} KM")
        banner(ctx, "JF-17 TRIES TO ESCAPE!", "ASTRA MK-2 CLOSING IN!", RED)

    elif t < 15.5:
        # Scene 5: Direct hit explosion + JF-17 spirals down
        u = (t - 13.0) / 2.5
        jx, jy = 760 + u * 80, 940 + u * u * 520
        draw_tejas_mk2(ctx, 260 + u * 260, 620 - u * 160, 1.30, t, ang=-0.35)
        draw_jf17(ctx, jx, jy, 1.32, t, ang=u * 2.8, flip=True, burner=0.0)
        # Explosion shockwave
        eu = clamp(u * 1.5)
        if eu < 1.0:
            glow(ctx, 760, 940, 260 * eu + 80, GOLD, (1.0 - eu) * 0.95)
            glow(ctx, 760, 940, 160 * eu + 50, RED, (1.0 - eu) * 0.90)
            ctx.arc(760, 940, 320 * eu, 0, math.tau)
            ctx.set_source_rgba(1.0, 0.85, 0.3, (1.0 - eu) * 0.8)
            ctx.set_line_width(10)
            ctx.stroke()
        banner(ctx, "DIRECT HIT!", "JF-17 SHOT DOWN!", GREEN)

    else:
        # Scene 6: Tejas Mk2 victory flyby + debate loop
        u = (t - 15.5) / 2.5
        tx = lerp(220, 540, ease_out_back(clamp(u * 1.5)))
        ty = 720 + math.sin(t * 4) * 12
        glow(ctx, tx, ty, 240, SAFFRON, 0.32)
        draw_tejas_mk2(ctx, tx, ty, 1.65, t, ang=-0.08)
        rrect(ctx, 95, 1020, 890, 240, 28)
        ctx.set_source_rgba(0.04, 0.07, 0.15, 0.95)
        ctx.fill_preserve()
        ctx.set_line_width(6)
        ctx.set_source_rgb(*GOLD)
        ctx.stroke()
        text(ctx, "TEJAS MK2 WINS!", W / 2, 1100, 66, GREEN, stroke=(0, 0, 0), stroke_w=7)
        text(ctx, "AGREE OR DISAGREE? COMMENT!", W / 2, 1190, 42, GOLD, stroke=(0, 0, 0), stroke_w=5)
        banner(ctx, "INDIA DOMINATES THE SKY", "HAL TEJAS MK2 VICTORY", SAFFRON)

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
    mix = pulse_music(DUR, bpm=BPM, seed=208) * 0.45
    bank = sfx_bank()

    def put(name, at, vol=0.60):
        sig = bank.get(name)
        if sig is None:
            return
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    put("whoosh", 0.10, 0.65)
    put("beep", 0.95, 0.55)
    put("whoosh", 2.80, 0.65)
    put("zap", 3.45, 0.55)
    put("beep", 6.20, 0.55)
    put("whoosh", 7.10, 0.70)
    put("tick", 10.2, 0.45)
    put("tick", 11.2, 0.50)
    put("tick", 12.2, 0.55)
    put("boom", 13.0, 0.90)
    put("shimmer", 15.6, 0.60)

    peak = np.max(np.abs(mix))
    if peak > 0.92:
        mix *= 0.92 / peak
    write_wav(path, mix)


def thumbnail(ctx):
    draw_frame_raw(ctx, 8.2)
    rrect(ctx, 110, 1340, 860, 210, 28)
    ctx.set_source_rgb(0.04, 0.07, 0.15)
    ctx.fill_preserve()
    ctx.set_line_width(7)
    ctx.set_source_rgb(*GOLD)
    ctx.stroke()
    text(ctx, "TEJAS MK2 VS JF-17", W / 2, 1415, 62, GOLD, stroke=(0, 0, 0), stroke_w=8)
    text(ctx, "REAL DOGFIGHT!", W / 2, 1495, 48, RED, stroke=(0, 0, 0), stroke_w=6)


def main():
    out_shorts = OUT_DIR / "shorts"
    out_prev = OUT_DIR / "preview"
    work = OUT_DIR / "work" / "tejas_mk2_vs_jf17"
    out_shorts.mkdir(parents=True, exist_ok=True)
    out_prev.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)

    raw = work / "raw.mp4"
    aud = work / "audio.wav"
    final = out_shorts / "tejas_mk2_vs_jf17_short.mp4"
    thumb_path = out_prev / "tejas_mk2_vs_jf17_thumb.png"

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
