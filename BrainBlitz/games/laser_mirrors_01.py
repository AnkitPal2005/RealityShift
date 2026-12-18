"""Brain Blitz laser_mirrors_01 - "WHICH GEM DOES THE LIGHT HIT?" Pharaoh tomb, 4 mirrors (12.5s, English-only).
20 Dec 2026, Day 12/37.

New world (not the neon lab of optics_laser_01/02): a sandstone pharaoh tomb seen from above. A sun ray enters
through a hole in the left wall at 45 degrees and bounces off 4 bronze mirrors that stand STRAIGHT (2 upright,
1 flat, 1 upright), so every bounce is a real 45-degree reflection (angle in = angle out). 4 numbered gems wait.

The path and the answer are NOT hand-picked: trace() ray-casts the beam against the mirror segments
(r = d - 2(d.n)n), the gems (circles) and the walls, and the answer is whatever gem the beam reaches.
Designed path: hole (110,440) -> M1 (520,850) -> M2 (320,1050) -> M3 (520,1250) -> M4 (840,930) -> gem 2.
Trap: forget the last bounce and the beam "goes" to gem 3.

Timeline: 0.0-6.5 torches flicker, sand falls, beam stub pulses at the hole, countdown bar; 6.5-9.0 the ray
travels; 9.0 gem 2 lights up, red X on trap gem 3; 11.9-12.5 fade to frame 0.

Usage:  python games/laser_mirrors_01.py [--preview]
"""
import math
import os
import random
import subprocess
import sys

import cairo
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_BASE, "core"))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease_out_back, rrect, text  # noqa: E402
from shade import box, darker, lighter, line, orb, soft  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "laser_mirrors_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 12.5
BEAT_NO = 65
STYLE = "phonk"
SR = ln.SR

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN = (0.96, 0.24, 0.26), (0.20, 0.88, 0.46)
SUN = (1.0, 0.90, 0.45)
SAND, SAND_D = (0.86, 0.70, 0.46), (0.62, 0.46, 0.28)
BRONZE = (0.80, 0.56, 0.26)

FIRE_T, HIT_T, LOOP_T = 6.5, 9.0, 11.9
ROOM = (80, 380, 1000, 1320)                     # inner floor x0, y0, x1, y1
START = (110.0, 440.0)
DIR0 = (1 / math.sqrt(2), 1 / math.sqrt(2))
# mirrors: centre, "v" (upright: |) or "h" (flat: -), half length
MIRRORS = [((520, 850), "v", 62), ((320, 1050), "v", 62), ((520, 1250), "h", 62), ((840, 930), "v", 62)]
GEMS = [((140, 1230), "1", (0.25, 0.65, 1.0)), ((380, 470), "2", (0.20, 0.88, 0.50)),
        ((950, 820), "3", (0.96, 0.30, 0.40)), ((930, 490), "4", (0.72, 0.42, 1.0))]
GEM_R = 44
TRAP = "3"

UPLOAD = {
    "title": "90% Pick The Wrong Gem! Trace The Light Through 4 Mirrors | Day 12/37 #shorts",
    "description": ("A sun ray enters the pharaoh's tomb and bounces off 4 mirrors. Which gem does it hit: 1, 2, 3 "
                    "or 4? Trace it in your head before the timer ends, then comment your answer.\n\nDay 12 of 37 - "
                    "a new brain puzzle every day. Subscribe and train your brain.\n\n"
                    "#puzzle #brainteaser #logicpuzzle #shorts"),
    "tags": ["laser puzzle", "mirror puzzle", "light reflection puzzle", "brain teaser", "logic puzzle",
             "brain games", "iq test", "puzzle", "trace the laser", "physics puzzle", "brain blitz", "shorts"],
    "pinned": "Day 12/37: Which gem did YOU pick before the reveal - 1, 2, 3 or 4? Most people say 3. Be honest!",
}


# ----------------------------------------------------------------- real ray tracing
def _ray_seg(p, d, a, b):
    ex, ey = b[0] - a[0], b[1] - a[1]
    den = d[0] * ey - d[1] * ex
    if abs(den) < 1e-9:
        return None
    wx, wy = a[0] - p[0], a[1] - p[1]
    t = (wx * ey - wy * ex) / den
    u = (wx * d[1] - wy * d[0]) / den
    return t if t > 1e-6 and -1e-9 <= u <= 1 + 1e-9 else None


def _ray_circle(p, d, c, r):
    fx, fy = p[0] - c[0], p[1] - c[1]
    b = fx * d[0] + fy * d[1]
    disc = b * b - (fx * fx + fy * fy - r * r)
    if disc < 0:
        return None
    t = -b - math.sqrt(disc)
    return t if t > 1e-6 else None


def mirror_seg(m):
    (x, y), kind, hl = m
    return ((x, y - hl), (x, y + hl)) if kind == "v" else ((x - hl, y), (x + hl, y))


def trace():
    """Returns (points, mirror order, gem label or None). Pure physics, nothing hand-picked."""
    p, d = START, DIR0
    pts, order = [START], []
    for _ in range(12):
        best = (1e18, None, None)
        for i, m in enumerate(MIRRORS):
            t = _ray_seg(p, d, *mirror_seg(m))
            if t is not None and t < best[0]:
                best = (t, "m", i)
        for i, (c, _, _) in enumerate(GEMS):
            t = _ray_circle(p, d, c, GEM_R)
            if t is not None and t < best[0]:
                best = (t, "g", i)
        x0, y0, x1, y1 = ROOM
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
            t = _ray_seg(p, d, a, b)
            if t is not None and t < best[0]:
                best = (t, "w", None)
        t, kind, i = best
        q = (p[0] + d[0] * t, p[1] + d[1] * t)
        if kind == "g":
            pts.append(GEMS[i][0])                              # end the beam in the gem's centre
            return pts, order, GEMS[i][1]
        pts.append(q)
        if kind == "w":
            return pts, order, None
        a, b = mirror_seg(MIRRORS[i])
        ex, ey = b[0] - a[0], b[1] - a[1]
        L = math.hypot(ex, ey)
        n = (-ey / L, ex / L)
        dn = d[0] * n[0] + d[1] * n[1]
        d = (d[0] - 2 * dn * n[0], d[1] - 2 * dn * n[1])         # angle in = angle out
        order.append(i)
        p = q
    return pts, order, None


PATH, ORDER, ANSWER = trace()
assert ORDER == [0, 1, 2, 3], ORDER                             # the ray really uses all 4 mirrors, once each
assert ANSWER is not None and ANSWER != TRAP, ANSWER
SEG = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(PATH, PATH[1:])]
TOTAL = sum(SEG)
BOUNCE_D = [sum(SEG[:k + 1]) for k in range(len(ORDER))]


def along(dist):
    pts = [PATH[0]]
    for (a, b), L in zip(zip(PATH, PATH[1:]), SEG):
        if dist >= L:
            pts.append(b)
            dist -= L
        else:
            k = dist / L
            pts.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
            break
    return pts


# ----------------------------------------------------------------- drawing
_STILL = []
SANDFALL = [(random.Random(k).uniform(100, 980), random.Random(k + 7).uniform(0, 1), random.Random(k + 13).uniform(1.5, 3))
            for k in range(60)]


def still(ctx):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.16, 0.09, 0.05)
    g.add_color_stop_rgb(0.5, 0.24, 0.14, 0.07)
    g.add_color_stop_rgb(1, 0.10, 0.06, 0.04)
    ctx.set_source(g)
    ctx.paint()
    x0, y0, x1, y1 = ROOM
    # thick sandstone walls
    box(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 18, (0.66, 0.48, 0.28))
    for yy in range(int(y0 - 40), int(y1 + 40), 28):
        line(ctx, [(x0 - 40, yy), (x1 + 40, yy)], 1.5, (0.40, 0.26, 0.14), 0.45)
    # floor tiles
    ctx.save()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.clip()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.set_source_rgb(*SAND)
    ctx.fill()
    rnd = random.Random(5)
    for i in range(int((x1 - x0) / 92) + 1):
        for j in range(int((y1 - y0) / 92) + 1):
            c = lighter(SAND, rnd.uniform(0, 0.15)) if (i + j) % 2 else darker(SAND, rnd.uniform(0.02, 0.12))
            ctx.rectangle(x0 + i * 92, y0 + j * 92, 92, 92)
            ctx.set_source_rgb(*c)
            ctx.fill()
            ctx.rectangle(x0 + i * 92, y0 + j * 92, 92, 92)
            ctx.set_source_rgba(*SAND_D, 0.55)
            ctx.set_line_width(2)
            ctx.stroke()
    for _ in range(140):                                       # sand grains / cracks
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        soft(ctx, x, y, rnd.uniform(3, 9), rnd.uniform(2, 5), SAND_D, 0.35)
    # carved sun disc + scarab in the floor centre (decoration, plain shapes)
    ctx.arc(700, 1120, 70, 0, math.tau)
    ctx.set_source_rgba(*SAND_D, 0.5)
    ctx.set_line_width(5)
    ctx.stroke()
    for k in range(12):
        a = k * math.tau / 12
        line(ctx, [(700 + 80 * math.cos(a), 1120 + 80 * math.sin(a)), (700 + 100 * math.cos(a), 1120 + 100 * math.sin(a))],
             4, SAND_D, 0.45)
    # vignette inside the tomb
    rg = cairo.RadialGradient(540, 850, 250, 540, 850, 780)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0)
    rg.add_color_stop_rgba(1, 0.10, 0.04, 0.0, 0.55)
    ctx.set_source(rg)
    ctx.paint()
    ctx.restore()
    # hole in the left wall where the sun comes in
    rrect(ctx, x0 - 44, START[1] - 34, 56, 68, 12)
    ctx.set_source_rgb(1.0, 0.95, 0.70)
    ctx.fill()


def background(ctx):
    if not _STILL:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        still(cairo.Context(s))
        _STILL.append(s)
    ctx.set_source_surface(_STILL[0], 0, 0)
    ctx.paint()


def torch(ctx, x, y, t, k):
    f = 1 + 0.12 * math.sin(t * 13 + k) + 0.08 * math.sin(t * 21 + 2 * k)
    soft(ctx, x, y, 150 * f, 150 * f, (1, 0.62, 0.22), 0.32)
    box(ctx, x - 9, y + 4, 18, 34, 4, (0.36, 0.22, 0.12))
    orb(ctx, x, y + 2, 16, 8, (0.50, 0.32, 0.16), edge=1.5)
    for j, col in enumerate(((1, 0.45, 0.10), (1, 0.75, 0.20), (1, 0.95, 0.65))):
        r = (18 - 5 * j) * f
        sway = 4 * math.sin(t * 9 + k + j)
        ctx.move_to(x - r, y)
        ctx.curve_to(x - r, y - r * 1.2, x + sway, y - r * 2.4, x + sway, y - r * 2.8)
        ctx.curve_to(x + sway, y - r * 2.4, x + r, y - r * 1.2, x + r, y)
        ctx.close_path()
        ctx.set_source_rgba(*col, 0.95)
        ctx.fill()


def mirror(ctx, m, t, lit):
    (x, y), kind, hl = m
    ctx.save()
    ctx.translate(x, y)
    if kind == "h":
        ctx.rotate(math.pi / 2)
    soft(ctx, 8, 6, 26, hl + 14, (0, 0, 0), 0.45)
    box(ctx, -13, -hl - 6, 26, 2 * hl + 12, 8, darker(BRONZE, 0.2))
    shimmer = 0.5 + 0.5 * math.sin(t * 4 + x * 0.03)
    g = cairo.LinearGradient(0, -hl, 0, hl)
    g.add_color_stop_rgb(0, 0.95, 0.90, 0.80)
    g.add_color_stop_rgb(clamp(0.2 + 0.6 * shimmer), 1, 1, 1)
    g.add_color_stop_rgb(1, 0.70, 0.78, 0.86)
    rrect(ctx, -6, -hl, 12, 2 * hl, 5)
    ctx.set_source(g)
    ctx.fill()
    for s in (-1, 1):                                          # bronze end caps
        orb(ctx, 0, s * (hl + 2), 14, 10, BRONZE, edge=1.5)
    if lit > 0:
        soft(ctx, 0, 0, 60, 60, SUN, 0.8 * lit)
    ctx.restore()


def gem(ctx, g, t, state):
    (x, y), lbl, col = g
    k = int(lbl)
    sc = 1 + 0.04 * math.sin(t * 4 + k)
    if state == "hit":
        sc = 1 + 0.25 * ease_out_back(clamp((t - HIT_T) / 0.3))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    if state == "hit":
        soft(ctx, 0, 0, 130, 130, (0.4, 1, 0.6), 0.7)
    orb(ctx, 0, 6, GEM_R, GEM_R, (0.80, 0.62, 0.22), edge=2.5)          # gold plate
    ctx.new_path()
    for j in range(6):
        a = j * math.tau / 6 + 0.3 * math.sin(t * 0.8)
        ctx.line_to(30 * math.cos(a), 30 * math.sin(a))
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*darker(col, 0.6))
    ctx.set_line_width(3)
    ctx.stroke()
    soft(ctx, -9, -10, 12, 8, (1, 1, 1), 0.9)
    tw = 0.5 + 0.5 * math.sin(t * 5 + k * 2)
    line(ctx, [(14, -22 - 6 * tw), (14, -22 + 6 * tw)], 2, WHITE, tw)
    line(ctx, [(8 - 6 * tw, -22), (20 + 6 * tw, -22)], 2, WHITE, tw)
    ctx.restore()
    # number badge
    bx, by = x + (40 if x < 540 else -40), y - 44
    ctx.arc(bx, by, 26, 0, math.tau)
    ctx.set_source_rgb(*(GREEN if state == "hit" else (0.14, 0.10, 0.08)))
    ctx.fill_preserve()
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, lbl, bx, by + 1, 38, WHITE, stroke=INK, sw=5)
    if state == "trap":
        u = ease_out_back(clamp((t - HIT_T - 0.25) / 0.3))
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(u, u)
        for s in (-1, 1):
            line(ctx, [(-40, -40 * s), (40, 40 * s)], 18, WHITE)
            line(ctx, [(-40, -40 * s), (40, 40 * s)], 11, RED)
        ctx.restore()


def beam(ctx, pts, a=1.0):
    for lw, col, al in ((40, SUN, 0.18), (20, SUN, 0.45), (9, (1, 0.97, 0.80), 0.95), (3, WHITE, 1.0)):
        ctx.new_path()
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgba(*col, al * a)
        ctx.set_line_width(lw)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()


def draw_scene(ctx, t):
    background(ctx)
    for k, (x, y) in enumerate(((60, 1310), (1020, 1310), (1020, 640), (640, 360))):
        torch(ctx, x, y, t, k)
    for x, ph, sp in SANDFALL:                                 # sand dust drifting in the sun shaft
        y = ROOM[1] + ((ph + t * 0.05 * sp) % 1.0) * (ROOM[3] - ROOM[1])
        soft(ctx, x, y, sp, sp, (1, 0.92, 0.70), 0.5)

    dist = clamp((t - FIRE_T) / (HIT_T - FIRE_T)) * TOTAL if t >= FIRE_T else 0.0
    for i, m in enumerate(MIRRORS):
        k = ORDER.index(i)
        lit = clamp((dist - BOUNCE_D[k] + 10) / 40) if dist > 0 else 0.0
        mirror(ctx, m, t, lit)
    for g in GEMS:
        st = "idle"
        if t >= HIT_T:
            st = "hit" if g[1] == ANSWER else ("trap" if g[1] == TRAP else "idle")
        gem(ctx, g, t, st)

    # sun stub at the hole shows the starting direction from frame 0
    stub = 70 + 14 * math.sin(t * 6)
    soft(ctx, START[0], START[1], 60, 60, SUN, 0.9)
    beam(ctx, [START, (START[0] + DIR0[0] * stub, START[1] + DIR0[1] * stub)], 0.9)
    if dist > 0:
        pts = along(dist)
        beam(ctx, pts)
        hx, hy = pts[-1]
        soft(ctx, hx, hy, 34, 34, (1, 1, 0.85), 1.0)

    # header + countdown bar (top), prompts under the tomb (above the Shorts UI)
    pulse = 1 + 0.03 * math.sin(t * 5)
    ctx.save()
    ctx.translate(540, 140)
    ctx.scale(pulse, pulse)
    text(ctx, "90% PICK WRONG!", 0, 0, 92, GOLD, stroke=INK, sw=13)
    ctx.restore()
    text(ctx, "WHICH GEM DOES THE LIGHT HIT?", 540, 228, 54, WHITE, stroke=INK, sw=10)
    rem = clamp(1 - t / FIRE_T)
    rrect(ctx, 140, 284, 800, 24, 12)
    ctx.set_source_rgba(1, 1, 1, 0.16)
    ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 284, max(24, 800 * rem), 24, 12)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else (GOLD if rem > 0.2 else RED)))
        ctx.fill()
    if t >= HIT_T:
        u = ease_out_back(clamp((t - HIT_T) / 0.3))
        ctx.save()
        ctx.translate(540, 1420)
        ctx.scale(u, u)
        text(ctx, f"GEM {ANSWER}! NOT {TRAP}!", 0, 0, 80, GREEN, stroke=INK, sw=12)
        text(ctx, "DAY 12/37 | WHAT DID YOU PICK?", 0, 84, 44, WHITE, stroke=INK, sw=8)
        ctx.restore()
    elif t >= FIRE_T:
        text(ctx, "TRACE IT...", 540, 1420, 70, SUN, stroke=INK, sw=10)
    else:
        text(ctx, "1, 2, 3 OR 4?", 540, 1420, 80, WHITE, stroke=INK, sw=12)
        text(ctx, "4 MIRRORS - TRACE THE LIGHT!", 540, 1500, 44, SUN, stroke=INK, sw=8)


def draw_frame(ctx, t):
    draw_scene(ctx, t)
    if t >= LOOP_T:
        ctx.push_group()
        draw_scene(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(clamp((t - LOOP_T) / (DUR - LOOP_T - 0.04)))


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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=65, breaks=[(HIT_T - 0.25, HIT_T + 0.2)],
                  build=(4.0, FIRE_T)), 0, 0.52)
    for k in range(6):
        put(tone([1020 if k < 4 else 1380], 0.08, 28, 0.24), 0.5 + k)
    put(tone([1600, 900], 0.22, 14, 0.32), FIRE_T)
    for d in BOUNCE_D:
        put(tone([1450, 2170], 0.12, 22, 0.28), FIRE_T + d / TOTAL * (HIT_T - FIRE_T))
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.32), HIT_T + j * 0.06)
    put(tone([180, 120], 0.3, 8, 0.25), HIT_T + 0.25)          # buzz on the trap X
    ln._lane_finish(mix, path)


def write_upload():
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write("TITLE:\n" + UPLOAD["title"] + "\n\nDESCRIPTION:\n" + UPLOAD["description"] + "\n\nTAGS:\n"
                + ", ".join(UPLOAD["tags"]) + "\n\nPINNED COMMENT:\n" + UPLOAD["pinned"]
                + f"\n\nANSWER: gem {ANSWER} (mirrors hit in order {[i + 1 for i in ORDER]})\n")


def main():
    print("traced path:", [(round(x), round(y)) for x, y in PATH], "-> gem", ANSWER)
    write_upload()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_mid", 8.0), ("p02_hit", 10.0)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    if "--preview" in sys.argv:
        print("previews in", OUT)
        return
    wav = os.path.join(OUT, "audio.wav")
    build_audio(wav)
    mp4 = os.path.join(OUT, NAME + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
