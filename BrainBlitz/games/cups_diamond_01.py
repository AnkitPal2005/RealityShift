"""Brain Blitz cups_diamond_01 - "TRACK THE GOLD ORB!" 4-Cup 2D Diamond Track Shell Game (11.5s, English-only)."""
import math
import os
import subprocess
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402

NAME = "cups_diamond_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 11.5
BEAT_NO = 47
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.20, 0.26)
GREEN = (0.20, 0.90, 0.48)
GOLD = (1.00, 0.84, 0.18)
CYAN = (0.24, 0.86, 1.00)
EMERALD = (0.10, 0.65, 0.48)

# 2D Diamond Track Slots: 0=TOP, 1=RIGHT, 2=BOTTOM, 3=LEFT
SLOTS = [(540, 660), (830, 920), (540, 1180), (250, 920)]
# Ball starts in cup 0 (Slot 0 = TOP):
# 0->1 -> 1->2 -> 2->3 -> 3->1 -> 1->0 -> 0->2 -> 2->1 -> 1->3 (Final = Slot 3 = LEFT = #4!)
SWAPS = [
    (0.85, 1.55, 0, 1),
    (1.55, 2.25, 1, 2),
    (2.25, 2.95, 2, 3),
    (2.95, 3.60, 3, 1),
    (3.60, 4.25, 1, 0),
    (4.25, 4.90, 0, 2),
    (4.90, 5.55, 2, 1),
    (5.55, 6.25, 1, 3),
]
ANS_T, LOOP_T = 8.4, 10.6
_FIRST = []


def cup_positions(t):
    order = [0, 1, 2, 3]
    pos = [SLOTS[i] for i in range(4)]
    for t0, t1, a, b in SWAPS:
        if t >= t1:
            order[a], order[b] = order[b], order[a]
            pos[order[a]] = SLOTS[a]
            pos[order[b]] = SLOTS[b]
        elif t > t0:
            u = ease((t - t0) / (t1 - t0))
            ca, cb = order[a], order[b]
            xa, ya = SLOTS[a]
            xb, yb = SLOTS[b]
            # Perpendicular curve so cups don't collide on diagonal/cross swaps
            dx, dy = xb - xa, yb - ya
            dist = math.hypot(dx, dy) or 1.0
            nx, ny = -dy / dist, dx / dist
            arc = math.sin(u * math.pi) * 95.0
            pos[ca] = (xa + dx * u + nx * arc, ya + dy * u + ny * arc)
            pos[cb] = (xb - dx * u - nx * arc, yb - dy * u - ny * arc)
            break
    return pos, order


def draw_gold_orb(ctx, x, y, r=32, t=0.0):
    glow_r = r * (1.8 + 0.25 * math.sin(t * 8))
    g0 = cairo.RadialGradient(x, y, 4, x, y, glow_r)
    g0.add_color_stop_rgba(0.0, GOLD[0], GOLD[1], GOLD[2], 0.55)
    g0.add_color_stop_rgba(1.0, GOLD[0], GOLD[1], GOLD[2], 0.0)
    ctx.set_source(g0)
    ctx.arc(x, y, glow_r, 0, math.tau)
    ctx.fill()

    g = cairo.RadialGradient(x - 8, y - 8, 4, x, y, r)
    g.add_color_stop_rgb(0.0, 1.0, 0.98, 0.72)
    g.add_color_stop_rgb(0.55, GOLD[0], GOLD[1], GOLD[2])
    g.add_color_stop_rgb(1.0, 0.72, 0.48, 0.04)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, math.tau)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()


def draw_neon_cup(ctx, x, y, lift=0.0, win=False):
    ctx.save()
    ctx.translate(x, y - lift)
    col = GREEN if win else EMERALD
    edge = GOLD if win else CYAN
    ctx.move_to(-60, -82)
    ctx.line_to(60, -82)
    ctx.line_to(78, 70)
    ctx.line_to(-78, 70)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_line_width(5)
    ctx.set_source_rgb(*edge)
    ctx.stroke()
    rrect(ctx, -64, -14, 128, 22, 8)
    fill_outline(ctx, GOLD, 3)
    ctx.arc(0, -96, 16, 0, math.tau)
    ctx.set_source_rgb(*GOLD)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.04, 0.08, 0.14)
    g.add_color_stop_rgb(0.5, 0.06, 0.14, 0.22)
    g.add_color_stop_rgb(1.0, 0.03, 0.06, 0.12)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Diamond Track lines
    ctx.move_to(*SLOTS[0])
    for sx, sy in SLOTS[1:]:
        ctx.line_to(sx, sy)
    ctx.close_path()
    ctx.set_source_rgba(CYAN[0], CYAN[1], CYAN[2], 0.38)
    ctx.set_line_width(8)
    ctx.stroke()
    # Cross diagonals
    for a, b in ((0, 2), (1, 3)):
        ctx.move_to(*SLOTS[a])
        ctx.line_to(*SLOTS[b])
        ctx.set_source_rgba(GOLD[0], GOLD[1], GOLD[2], 0.22)
        ctx.set_line_width(4)
        ctx.stroke()

    for sx, sy in SLOTS:
        ctx.arc(sx, sy + 65, 62, 0, math.tau)
        ctx.set_source_rgba(0, 0, 0, 0.35)
        ctx.fill()

    # Top Hook Banner
    rrect(ctx, 120, 115, 840, 92, 24)
    fill_outline(ctx, RED, 6)
    text(ctx, "95% LOSE THIS!", 540, 178, 56, WHITE)
    text(ctx, "TRACK THE GOLD ORB!", 540, 274, 52, GOLD, stroke=INK, sw=6)

    pos, order = cup_positions(t)
    ball_slot = order.index(0)
    bx, by = pos[0]

    # Show orb at start (t < 0.85) and at reveal (t >= ANS_T)
    if t < 0.85:
        draw_gold_orb(ctx, bx, by + 35, 32, t)
    elif t >= ANS_T:
        draw_gold_orb(ctx, SLOTS[ball_slot][0], SLOTS[ball_slot][1] + 35, 34, t)

    # Draw cups sorted by Y so lower cups overlap naturally
    draw_order = sorted(range(4), key=lambda c: pos[c][1])
    for c in draw_order:
        cx, cy = pos[c]
        lift = 0.0
        if t < 0.85 and c == 0:
            lift = 105.0 * (1.0 - clamp((t - 0.45) / 0.40))
        elif t >= ANS_T and c == 0:
            lift = 115.0 * ease_out_back(clamp((t - ANS_T) / 0.35))
        draw_neon_cup(ctx, cx, cy, lift=lift, win=(t >= ANS_T and c == 0))

    # Slot numbers 1..4 after swaps finish
    if t >= 6.25:
        for slot_i, (sx, sy) in enumerate(SLOTS):
            win = (t >= ANS_T and slot_i == ball_slot)
            rrect(ctx, sx - 34, sy + 88, 68, 54, 14)
            fill_outline(ctx, GREEN if win else (0.12, 0.16, 0.24), 4)
            text(ctx, str(slot_i + 1), sx, sy + 128, 38, INK if win else WHITE)

    # Bottom status banner
    if t < 6.25:
        text(ctx, "WATCH CLOSELY...", 540, 1490, 48, CYAN, stroke=INK, sw=5)
    elif t < ANS_T:
        text(ctx, "1, 2, 3 OR 4? COMMENT!", 540, 1490, 54, GOLD, stroke=INK, sw=5)
    else:
        u = ease_out_back(clamp((t - ANS_T) / 0.35))
        ctx.save()
        ctx.translate(540, 1485)
        ctx.scale(u, u)
        rrect(ctx, -330, -48, 660, 96, 22)
        fill_outline(ctx, GREEN, 6)
        text(ctx, "CUP #4 HAD THE ORB!", 0, 16, 48, INK)
        ctx.restore()


def draw_frame(ctx, t):
    draw_raw(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.1)))


def build_audio(path):
    tone = ln.tone
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=147,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(4.8, ANS_T))
    put(bed, 0, 0.55)
    for t0, _, _, _ in SWAPS:
        put(tone([820, 1180], 0.08, 24, 0.24), t0)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.34), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_mid", 6.8), ("p02_hit", 9.0)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 0.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    if preview:
        print("previews in", OUT)
        return
    wav = os.path.join(OUT, "audio.wav")
    build_audio(wav)
    mp4 = os.path.join(OUT, NAME + "_short.mp4")
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(FPS * DUR)):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    print("DONE:", mp4)


if __name__ == "__main__":
    main()
