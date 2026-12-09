"""Brain Blitz mirror_dice_01 - "WHICH NUMBER ON TOP?" 3D Die Mental Rotation Trap (10.0s, English-only).

Standard 6-sided die (opposite faces sum to 7):
  Start: TOP = 2, FRONT = 1, RIGHT = 3  (so BOTTOM = 5, BACK = 6, LEFT = 4)
  Move 1: Roll FORWARD (towards viewer) -> TOP = 6, FRONT = 2, RIGHT = 3
  Move 2: Roll RIGHT                    -> TOP = 4, FRONT = 2, RIGHT = 6
  Answer: 4!

Timeline (10.0s):
  0.0 - 5.5s: Live 5.5s countdown, floating 3D die, pulsing move cards ("ROLL FORWARD" -> "ROLL RIGHT")
  5.5 - 8.0s: Die physically animates Roll 1 (forward -> 6 on top) then Roll 2 (right -> 4 on top)
  8.0 - 9.4s: Answer reveal ("4 IS ON TOP! 1, 3, 4 OR 5?")
  9.4 - 10.0s: Smooth loop fade to frame 0
"""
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

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "mirror_dice_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 31
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.85, 0.18)
CYAN = (0.18, 0.84, 1.0)
RED = (0.95, 0.24, 0.28)
GREEN = (0.18, 0.86, 0.48)
DARK = (0.07, 0.08, 0.14)

ROLL1_T0, ROLL1_T1 = 5.5, 6.65
ROLL2_T0, ROLL2_T1 = 6.75, 7.90
ANS_T = 7.95
LOOP_T = 9.40

CHOICES = [1, 3, 4, 5]
ANSWER_IDX = 2  # 4

# Pip coordinates in [-1, 1] x [-1, 1] for values 1..6
PIPS = {
    1: [(0, 0)],
    2: [(-0.48, -0.48), (0.48, 0.48)],
    3: [(-0.48, -0.48), (0, 0), (0.48, 0.48)],
    4: [(-0.48, -0.48), (0.48, -0.48), (-0.48, 0.48), (0.48, 0.48)],
    5: [(-0.48, -0.48), (0.48, -0.48), (0, 0), (-0.48, 0.48), (0.48, 0.48)],
    6: [(-0.48, -0.52), (0.48, -0.52), (-0.48, 0), (0.48, 0), (-0.48, 0.52), (0.48, 0.52)],
}


def rot_x(v, a):
    x, y, z = v
    c, s = math.cos(a), math.sin(a)
    return (x, y * c - z * s, y * s + z * c)


def rot_y(v, a):
    x, y, z = v
    c, s = math.cos(a), math.sin(a)
    return (x * c + z * s, y, -x * s + z * c)


def rot_z(v, a):
    x, y, z = v
    c, s = math.cos(a), math.sin(a)
    return (x * c - y * s, x * s + y * c, z)


def proj(v, cx, cy, scale):
    # Isometric-ish camera: slight tilt down and left
    x, y, z = rot_y(v, -0.55)
    x, y, z = rot_x((x, y, z), 0.48)
    return (cx + x * scale, cy - y * scale, z)


def draw_die(ctx, cx, cy, scale, rx, ry, rz, state_step=0):
    """Draw 3D die with faces mapped to current orientation.

    Base orientation before roll animations:
      +Y (top) = 2, -Y (bottom) = 5
      +Z (front) = 1, -Z (back) = 6
      +X (right) = 3, -X (left) = 4
    """
    if state_step == 0:
        faces = [
            ((0, 1, 0), (1, 0, 0), (0, 0, -1), 2, (0.98, 0.98, 1.0)),
            ((0, -1, 0), (1, 0, 0), (0, 0, 1), 5, (0.80, 0.84, 0.92)),
            ((0, 0, 1), (1, 0, 0), (0, 1, 0), 1, (0.90, 0.93, 0.98)),
            ((0, 0, -1), (-1, 0, 0), (0, 1, 0), 6, (0.82, 0.86, 0.94)),
            ((1, 0, 0), (0, 0, -1), (0, 1, 0), 3, (0.76, 0.81, 0.90)),
            ((-1, 0, 0), (0, 0, 1), (0, 1, 0), 4, (0.86, 0.90, 0.97)),
        ]
    elif state_step == 1:
        # After Roll Forward (+90 deg around X): TOP=6, FRONT=2, RIGHT=3, LEFT=4, BACK=5, BOTTOM=1
        faces = [
            ((0, 1, 0), (1, 0, 0), (0, 0, -1), 6, (0.98, 0.98, 1.0)),
            ((0, -1, 0), (1, 0, 0), (0, 0, 1), 1, (0.80, 0.84, 0.92)),
            ((0, 0, 1), (1, 0, 0), (0, 1, 0), 2, (0.90, 0.93, 0.98)),
            ((0, 0, -1), (-1, 0, 0), (0, 1, 0), 5, (0.82, 0.86, 0.94)),
            ((1, 0, 0), (0, 0, -1), (0, 1, 0), 3, (0.76, 0.81, 0.90)),
            ((-1, 0, 0), (0, 0, 1), (0, 1, 0), 4, (0.86, 0.90, 0.97)),
        ]
    else:
        # After Roll Right (-90 deg around Z): TOP=4, FRONT=2, RIGHT=6, LEFT=1, BACK=5, BOTTOM=3
        faces = [
            ((0, 1, 0), (1, 0, 0), (0, 0, -1), 4, (0.98, 0.98, 1.0)),
            ((0, -1, 0), (1, 0, 0), (0, 0, 1), 3, (0.80, 0.84, 0.92)),
            ((0, 0, 1), (1, 0, 0), (0, 1, 0), 2, (0.90, 0.93, 0.98)),
            ((0, 0, -1), (-1, 0, 0), (0, 1, 0), 5, (0.82, 0.86, 0.94)),
            ((1, 0, 0), (0, 0, -1), (0, 1, 0), 6, (0.76, 0.81, 0.90)),
            ((-1, 0, 0), (0, 0, 1), (0, 1, 0), 1, (0.86, 0.90, 0.97)),
        ]

    def xform(v):
        v = rot_x(v, rx)
        v = rot_y(v, ry)
        v = rot_z(v, rz)
        return v

    # Sort faces back-to-front by projected z of face center
    rendered = []
    for nrm, u_ax, v_ax, val, col in faces:
        nc = xform(nrm)
        _, _, cz = proj(nc, cx, cy, scale)
        corners_3d = [
            (nrm[i] - u_ax[i] - v_ax[i]) for i in range(3)
        ], [
            (nrm[i] + u_ax[i] - v_ax[i]) for i in range(3)
        ], [
            (nrm[i] + u_ax[i] + v_ax[i]) for i in range(3)
        ], [
            (nrm[i] - u_ax[i] + v_ax[i]) for i in range(3)
        ]
        pts = [proj(xform(tuple(c)), cx, cy, scale)[:2] for c in corners_3d]
        rendered.append((cz, pts, nrm, u_ax, v_ax, val, col))

    rendered.sort(key=lambda item: item[0])
    for cz, pts, nrm, u_ax, v_ax, val, col in rendered[-3:]:
        ctx.new_path()
        ctx.move_to(*pts[0])
        for px, py in pts[1:]:
            ctx.line_to(px, py)
        ctx.close_path()
        fill_outline(ctx, col, 6.0)

        # Draw pips on the face
        pip_col = (0.88, 0.14, 0.22) if val in (1, 4) else (0.12, 0.14, 0.22)
        for pu, pv in PIPS[val]:
            p3 = tuple(nrm[i] + pu * u_ax[i] + pv * v_ax[i] for i in range(3))
            px, py, _ = proj(xform(p3), cx, cy, scale)
            # Foreshortened ellipse approximated by circle scaled by face tilt
            ctx.arc(px, py, scale * 0.13, 0, math.tau)
            ctx.set_source_rgb(*pip_col)
            ctx.fill()


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.05, 0.06, 0.12)
    g.add_color_stop_rgb(0.55, 0.10, 0.11, 0.22)
    g.add_color_stop_rgb(1, 0.05, 0.05, 0.10)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    # Subtle animated grid
    ctx.set_source_rgba(0.25, 0.65, 1.0, 0.06)
    ctx.set_line_width(2)
    off = (t * 28) % 90
    for y in range(0, H + 90, 90):
        ctx.move_to(0, y + off)
        ctx.line_to(W, y + off)
    for x in range(0, W + 90, 90):
        ctx.move_to(x, 0)
        ctx.line_to(x, H)
    ctx.stroke()


def draw_scene(ctx, t):
    draw_bg(ctx, t)

    # Top ego hook + question
    text(ctx, "95% FAIL THIS!", 540, 165, 68, GOLD, stroke=INK, sw=12)
    text(ctx, "WHICH NUMBER ON TOP?", 540, 250, 56, WHITE, stroke=INK, sw=10)
    text(ctx, "OPPOSITE FACES = 7", 540, 308, 34, CYAN, stroke=INK, sw=6)

    # Live 5.5s countdown bar
    rem = clamp(1.0 - t / ROLL1_T0)
    rrect(ctx, 140, 345, 800, 26, 13)
    ctx.set_source_rgba(1, 1, 1, 0.14)
    ctx.fill()
    if rem > 0:
        bar_col = GREEN if rem > 0.4 else (GOLD if rem > 0.2 else RED)
        rrect(ctx, 140, 345, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*bar_col)
        ctx.fill()

    # 3D Die state
    hover_y = 665 + math.sin(t * 3.2) * 10 * (1.0 - clamp((t - ROLL1_T0) * 3))
    if t < ROLL1_T0:
        step, rx, ry, rz = 0, math.sin(t * 2.1) * 0.06, math.cos(t * 1.7) * 0.08, 0.0
    elif t < ROLL1_T1:
        u = ease((t - ROLL1_T0) / (ROLL1_T1 - ROLL1_T0))
        step, rx, ry, rz = 0, u * (math.pi / 2), 0.0, 0.0
    elif t < ROLL2_T0:
        step, rx, ry, rz = 1, 0.0, 0.0, 0.0
    elif t < ROLL2_T1:
        u = ease((t - ROLL2_T0) / (ROLL2_T1 - ROLL2_T0))
        step, rx, ry, rz = 1, 0.0, 0.0, -u * (math.pi / 2)
    else:
        step, rx, ry, rz = 2, 0.0, 0.0, 0.0

    # Glow behind die
    rg = cairo.RadialGradient(540, hover_y, 20, 540, hover_y, 260)
    gc = GREEN if t >= ANS_T else CYAN
    rg.add_color_stop_rgba(0, gc[0], gc[1], gc[2], 0.32)
    rg.add_color_stop_rgba(1, gc[0], gc[1], gc[2], 0.0)
    ctx.set_source(rg)
    ctx.arc(540, hover_y, 260, 0, math.tau)
    ctx.fill()

    draw_die(ctx, 540, hover_y, 148, rx, ry, rz, state_step=step)

    # Move instruction pills (y = 975)
    m1_active = ROLL1_T0 <= t < ROLL1_T1
    m2_active = ROLL2_T0 <= t < ROLL2_T1
    for idx, (cx, lbl, active, done) in enumerate((
        (300, "1. ROLL FORWARD", m1_active, t >= ROLL1_T1),
        (780, "2. ROLL RIGHT", m2_active, t >= ROLL2_T1),
    )):
        s = 1.0 + (0.06 * math.sin(t * 8) if t < ROLL1_T0 else (0.08 if active else 0.0))
        ctx.save()
        ctx.translate(cx, 995)
        ctx.scale(s, s)
        rrect(ctx, -195, -52, 390, 104, 24)
        bg = (0.18, 0.72, 0.42) if done else ((0.96, 0.68, 0.14) if active else (0.16, 0.20, 0.34))
        fill_outline(ctx, bg, 5)
        text(ctx, lbl, 0, 12, 36, WHITE, stroke=INK, sw=6)
        ctx.restore()

    # Arrow between pills
    text(ctx, "->", 540, 1007, 46, GOLD, stroke=INK, sw=7)

    # 4 Choice cards (y = 1215)
    for i, val in enumerate(CHOICES):
        cx = 165 + i * 250
        cy = 1215
        is_ans = (i == ANSWER_IDX)
        pop = ease_out_back(clamp((t - ANS_T) / 0.35)) if (t >= ANS_T and is_ans) else 0.0
        sc = 1.0 + 0.16 * pop
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(sc, sc)
        rrect(ctx, -95, -95, 190, 190, 32)
        if t >= ANS_T:
            card_c = GREEN if is_ans else (0.20, 0.20, 0.28)
        else:
            card_c = (0.16, 0.22, 0.38)
        fill_outline(ctx, card_c, 6)
        text(ctx, str(val), 0, 28, 92, WHITE if t < ANS_T or is_ans else (0.55, 0.55, 0.65),
             stroke=INK, sw=10)
        ctx.restore()

    # Bottom verdict / comment prompt (above Shorts UI)
    if t >= ANS_T:
        u = ease_out_back(clamp((t - ANS_T) / 0.3))
        ctx.save()
        ctx.translate(540, 1410)
        ctx.scale(u, u)
        text(ctx, "ANSWER: 4! DID YOU GET IT?", 0, 0, 48, GOLD, stroke=INK, sw=9)
        ctx.restore()
    else:
        text(ctx, "COMMENT: 1, 3, 4 OR 5?", 540, 1410, 42, (0.85, 0.90, 1.0), stroke=INK, sw=8)


def draw_frame(ctx, t):
    draw_scene(ctx, t)
    if t >= LOOP_T:
        u = clamp((t - LOOP_T) / (DUR - LOOP_T))
        ctx.push_group()
        draw_scene(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(u)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=31,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.20)], build=(3.8, ROLL1_T0))
    put(bed, 0, 0.52)

    for k in range(5):
        put(tone([980 if k < 3 else 1320], 0.09, 28, 0.24), 0.1 + k * 1.05)

    for rt in (ROLL1_T0, ROLL2_T0):
        sw = noise(0.32, 25, int(rt * 10)) * np.linspace(0, 1, int(SR * 0.32)) * 0.28
        put(sw, rt)
        put(tone([340, 460], 0.16, 12, 0.22), rt + 0.9)

    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.30), ANS_T + j * 0.06)

    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_roll1", 6.1), ("p02_roll2", 7.3), ("p03_ans", 8.6)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.0)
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
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
