"""Brain Blitz dice_board_01 - "WHICH NUMBER ENDS ON TOP?" Board-game Dice Roll, 3 moves (13.0s, English-only).

A new world (not the floating die of mirror_dice_01): a big die tumbles across a colourful wooden board game,
square by square, along an arrow path to the finish flag. Three real rolls, true 3D tumbling.

Standard die (opposite faces sum to 7). Visible at the start: TOP = 1, FRONT = 2, RIGHT = 3
  Move 1: FORWARD (towards you) -> TOP = 5 (old back)
  Move 2: RIGHT                 -> TOP = 4 (old left)
  Move 3: FORWARD               -> TOP = 6 (old back = opposite of front 1)
  Answer: 6. Traps on the cards: 5 (after 1 move) and 4 (after 2 moves).

Timeline (13.0s):
  0.0 - 6.0s: die already hopping on START, path arrows light up one by one, countdown bar
  6.0 - 9.0s: three real rolls along the path (one per second)
  9.0 - 12.0s: answer card pops, "ANSWER: 6!"
  12.0 - 13.0s: loop fade to frame 0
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

NAME = "dice_board_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 13.0
BEAT_NO = 53
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.85, 0.18)
CYAN = (0.18, 0.84, 1.0)
RED = (0.95, 0.24, 0.28)
GREEN = (0.18, 0.86, 0.48)

ROLL_T = (6.0, 7.0, 8.0)        # start of each roll
ROLL_D = 0.85                   # seconds per roll
ANS_T = 9.0
LOOP_T = 12.0

CHOICES = [4, 6, 2, 5]
ANSWER = 6

# Moves: label, rotation axis, angle, board step (dx, dz) in die units (die edge = 2)
MOVES = [("FORWARD", "x", math.pi / 2, (0, 2)), ("RIGHT", "z", -math.pi / 2, (2, 0)),
         ("FORWARD", "x", math.pi / 2, (0, 2))]
START = {(0, 1, 0): 1, (0, 0, 1): 2, (1, 0, 0): 3, (0, -1, 0): 6, (0, 0, -1): 5, (-1, 0, 0): 4}

PIPS = {
    1: [(0, 0)],
    2: [(-0.48, -0.48), (0.48, 0.48)],
    3: [(-0.48, -0.48), (0, 0), (0.48, 0.48)],
    4: [(-0.48, -0.48), (0.48, -0.48), (-0.48, 0.48), (0.48, 0.48)],
    5: [(-0.48, -0.48), (0.48, -0.48), (0, 0), (-0.48, 0.48), (0.48, 0.48)],
    6: [(-0.48, -0.52), (0.48, -0.52), (-0.48, 0), (0.48, 0), (-0.48, 0.52), (0.48, 0.52)],
}
# In-face axes for every face direction (u, v)
AXES = {(0, 1, 0): ((1, 0, 0), (0, 0, -1)), (0, -1, 0): ((1, 0, 0), (0, 0, 1)),
        (0, 0, 1): ((1, 0, 0), (0, 1, 0)), (0, 0, -1): ((-1, 0, 0), (0, 1, 0)),
        (1, 0, 0): ((0, 0, -1), (0, 1, 0)), (-1, 0, 0): ((0, 0, 1), (0, 1, 0))}


def rot(v, axis, a):
    x, y, z = v
    c, s = math.cos(a), math.sin(a)
    if axis == "x":
        return (x, y * c - z * s, y * s + z * c)
    if axis == "y":
        return (x * c + z * s, y, -x * s + z * c)
    return (x * c - y * s, x * s + y * c, z)


def states():
    """Face map after 0, 1, 2, 3 moves."""
    out = [dict(START)]
    for _, axis, ang, _ in MOVES:
        cur = out[-1]
        nxt = {}
        for d, val in cur.items():
            nd = tuple(int(round(c)) for c in rot(d, axis, ang))
            nxt[nd] = val
        out.append(nxt)
    return out


STATES = states()
assert STATES[1][(0, 1, 0)] == 5 and STATES[2][(0, 1, 0)] == 4 and STATES[3][(0, 1, 0)] == ANSWER

# Camera
CAM_TARGET = (1.0, 0.6, 2.0)
CAM_CX, CAM_CY, CAM_S = 540, 780, 108


def proj(p):
    x, y, z = p[0] - CAM_TARGET[0], p[1] - CAM_TARGET[1], p[2] - CAM_TARGET[2]
    x, y, z = rot((x, y, z), "y", -0.55)
    x, y, z = rot((x, y, z), "x", 0.62)
    return (CAM_CX + x * CAM_S, CAM_CY - y * CAM_S, z)


def die_pose(t):
    """(face map, partial rotation (axis, angle) or None, centre position (x, y, z))."""
    px, pz = 0.0, 0.0
    for k, t0 in enumerate(ROLL_T):
        _, axis, ang, (dx, dz) = MOVES[k]
        if t < t0:
            hop = abs(math.sin(t * 5.0)) * 0.35 if k == 0 else 0.0
            return STATES[k], None, (px, 1.0 + hop, pz)
        if t < t0 + ROLL_D:
            u = ease((t - t0) / ROLL_D)
            lift = (math.sqrt(2) - 1) * math.sin(math.pi * u)
            return STATES[k], (axis, ang * u), (px + dx * u, 1.0 + lift, pz + dz * u)
        px, pz = px + dx, pz + dz
    return STATES[3], None, (px, 1.0, pz)


def draw_poly(ctx, pts):
    ctx.new_path()
    ctx.move_to(*pts[0][:2])
    for p in pts[1:]:
        ctx.line_to(*p[:2])
    ctx.close_path()


def draw_board(ctx, t):
    # Wooden board slab
    corners = [(-1.5, 0, -1.5), (3.5, 0, -1.5), (3.5, 0, 5.5), (-1.5, 0, 5.5)]
    draw_poly(ctx, [proj(c) for c in corners])
    fill_outline(ctx, (0.62, 0.38, 0.18), 6)
    edge = [(-1.5, 0, 5.5), (3.5, 0, 5.5), (3.5, -0.6, 5.5), (-1.5, -0.6, 5.5)]
    draw_poly(ctx, [proj(c) for c in edge])
    fill_outline(ctx, (0.42, 0.24, 0.10), 5)
    # Tiles (2x2 each), path tiles coloured like a board game
    path = {(0, 0): (0.95, 0.30, 0.30), (0, 2): (0.20, 0.62, 0.98), (2, 2): (0.98, 0.78, 0.16),
            (2, 4): (0.20, 0.82, 0.46)}
    for tx in (0, 2):
        for tz in (0, 2, 4):
            x0, z0 = tx - 0.94, tz - 0.94
            pts = [proj((x0, 0.01, z0)), proj((x0 + 1.88, 0.01, z0)), proj((x0 + 1.88, 0.01, z0 + 1.88)),
                   proj((x0, 0.01, z0 + 1.88))]
            draw_poly(ctx, pts)
            col = path.get((tx, tz), (0.96, 0.92, 0.82))
            fill_outline(ctx, col, 4)
    # Finish flag pattern on the last tile
    for i in range(4):
        for j in range(4):
            if (i + j) % 2:
                x0, z0 = 2 - 0.94 + i * 0.47, 4 - 0.94 + j * 0.47
                draw_poly(ctx, [proj((x0, 0.02, z0)), proj((x0 + 0.47, 0.02, z0)),
                                proj((x0 + 0.47, 0.02, z0 + 0.47)), proj((x0, 0.02, z0 + 0.47))])
                ctx.set_source_rgba(0.08, 0.08, 0.1, 0.55)
                ctx.fill()
    # Arrows on the path, lighting up one after another from t = 0 (they loop until the rolls start)
    arrows = [((0, 0), (0, 2)), ((0, 2), (2, 2)), ((2, 2), (2, 4))]
    for k, ((ax, az), (bx, bz)) in enumerate(arrows):
        lit = 1.0 if t >= ROLL_T[k] else (0.5 + 0.5 * max(0.0, math.sin(t * 3.2 - k * 1.3)))
        mx, mz = (ax + bx) / 2, (az + bz) / 2
        dx, dz = (bx - ax) / 2, (bz - az) / 2
        nx, nz = -dz, dx
        tip = (mx + dx * 0.55, 0.03, mz + dz * 0.55)
        l1 = (mx - dx * 0.35 + nx * 0.35, 0.03, mz - dz * 0.35 + nz * 0.35)
        l2 = (mx - dx * 0.35 - nx * 0.35, 0.03, mz - dz * 0.35 - nz * 0.35)
        draw_poly(ctx, [proj(tip), proj(l1), proj(l2)])
        ctx.set_source_rgba(1, 1, 1, 0.35 + 0.6 * lit)
        ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.8)
        ctx.set_line_width(3)
        ctx.stroke()


def draw_die(ctx, t):
    fmap, partial, (cx, cy, cz) = die_pose(t)
    # Shadow on the board
    sh = [proj((cx + dx, 0.02, cz + dz)) for dx, dz in ((-1.1, -1.1), (1.1, -1.1), (1.1, 1.1), (-1.1, 1.1))]
    draw_poly(ctx, sh)
    ctx.set_source_rgba(0, 0, 0, 0.28 / (1 + (cy - 1.0) * 2))
    ctx.fill()

    def xf(v):
        if partial:
            v = rot(v, partial[0], partial[1])
        return (v[0] + cx, v[1] + cy, v[2] + cz)

    faces = []
    for d, val in fmap.items():
        n = xf(d)
        n_rel = (n[0] - cx, n[1] - cy, n[2] - cz)
        # visibility: normal turned towards the camera
        c0 = proj((cx, cy, cz))
        c1 = proj((cx + n_rel[0], cy + n_rel[1], cz + n_rel[2]))
        if c1[2] - c0[2] <= 0.02:
            continue
        u_ax, v_ax = AXES[d]
        corners = [tuple(d[i] + su * u_ax[i] + sv * v_ax[i] for i in range(3))
                   for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        faces.append((c1[2], d, val, u_ax, v_ax, [proj(xf(c)) for c in corners]))
    faces.sort(key=lambda f: f[0])
    for depth, d, val, u_ax, v_ax, pts in faces:
        shade = 0.80 + 0.2 * clamp(depth)
        draw_poly(ctx, pts)
        fill_outline(ctx, (shade, shade, min(1.0, shade + 0.04)), 6.0)
        pip_col = (0.88, 0.14, 0.22) if val in (1, 4) else (0.12, 0.14, 0.22)
        for pu, pv in PIPS[val]:
            p3 = tuple(d[i] + pu * u_ax[i] + pv * v_ax[i] for i in range(3))
            px, py, _ = proj(xf(p3))
            ctx.arc(px, py, CAM_S * 0.14, 0, math.tau)
            ctx.set_source_rgb(*pip_col)
            ctx.fill()


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.10, 0.05, 0.18)
    g.add_color_stop_rgb(0.5, 0.20, 0.08, 0.28)
    g.add_color_stop_rgb(1, 0.06, 0.04, 0.12)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    # Soft table-lamp spotlight on the board
    rg = cairo.RadialGradient(540, 800, 40, 540, 800, 620)
    rg.add_color_stop_rgba(0, 1.0, 0.85, 0.55, 0.22 + 0.03 * math.sin(t * 2))
    rg.add_color_stop_rgba(1, 1.0, 0.85, 0.55, 0.0)
    ctx.set_source(rg)
    ctx.arc(540, 800, 620, 0, math.tau)
    ctx.fill()
    # Floating game tokens in the background
    for i, col in enumerate(((0.95, 0.3, 0.3), (0.2, 0.62, 0.98), (0.98, 0.78, 0.16), (0.2, 0.82, 0.46))):
        x = 120 + i * 280
        y = 420 + 30 * math.sin(t * 1.5 + i)
        ctx.arc(x, y, 18, 0, math.tau)
        ctx.set_source_rgba(*col, 0.35)
        ctx.fill()


def draw_scene(ctx, t):
    draw_bg(ctx, t)
    text(ctx, "90% PICK WRONG!", 540, 160, 74, GOLD, stroke=INK, sw=12)
    text(ctx, "WHICH NUMBER ENDS ON TOP?", 540, 245, 52, WHITE, stroke=INK, sw=10)
    text(ctx, "OPPOSITE FACES ADD UP TO 7", 540, 302, 34, CYAN, stroke=INK, sw=6)

    rem = clamp(1.0 - t / ROLL_T[0])
    rrect(ctx, 140, 338, 800, 24, 12)
    ctx.set_source_rgba(1, 1, 1, 0.14)
    ctx.fill()
    if rem > 0:
        bar_col = GREEN if rem > 0.4 else (GOLD if rem > 0.2 else RED)
        rrect(ctx, 140, 338, max(24, 800 * rem), 24, 12)
        ctx.set_source_rgb(*bar_col)
        ctx.fill()

    draw_board(ctx, t)
    draw_die(ctx, t)

    # Move pills (middle eye-zone)
    for k, (lbl, _, _, _) in enumerate(MOVES):
        cx = 200 + k * 340
        active = ROLL_T[k] <= t < ROLL_T[k] + ROLL_D
        done = t >= ROLL_T[k] + ROLL_D
        s = 1.0 + (0.05 * math.sin(t * 8 - k) if t < ROLL_T[0] else (0.08 if active else 0.0))
        ctx.save()
        ctx.translate(cx, 1080)
        ctx.scale(s, s)
        rrect(ctx, -150, -48, 300, 96, 22)
        bg = (0.18, 0.72, 0.42) if done else ((0.96, 0.68, 0.14) if active else (0.16, 0.20, 0.34))
        fill_outline(ctx, bg, 5)
        text(ctx, f"{k + 1}. {lbl}", 0, 12, 34, WHITE, stroke=INK, sw=6)
        ctx.restore()

    for i, val in enumerate(CHOICES):
        cx, cy = 165 + i * 250, 1250
        is_ans = val == ANSWER
        pop = ease_out_back(clamp((t - ANS_T) / 0.35)) if (t >= ANS_T and is_ans) else 0.0
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(1.0 + 0.16 * pop, 1.0 + 0.16 * pop)
        rrect(ctx, -92, -92, 184, 184, 30)
        card_c = (GREEN if is_ans else (0.20, 0.20, 0.28)) if t >= ANS_T else (0.16, 0.22, 0.38)
        fill_outline(ctx, card_c, 6)
        text(ctx, str(val), 0, 28, 92, WHITE if t < ANS_T or is_ans else (0.55, 0.55, 0.65), stroke=INK, sw=10)
        ctx.restore()

    if t >= ANS_T:
        u = ease_out_back(clamp((t - ANS_T) / 0.3))
        ctx.save()
        ctx.translate(540, 1425)
        ctx.scale(u, u)
        text(ctx, "ANSWER: 6! DID YOU GET IT?", 0, 0, 48, GOLD, stroke=INK, sw=9)
        ctx.restore()
    else:
        text(ctx, "COMMENT: 4, 6, 2 OR 5?", 540, 1425, 44, (0.85, 0.90, 1.0), stroke=INK, sw=8)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=53,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.20)], build=(4.0, ROLL_T[0]))
    put(bed, 0, 0.52)
    for k in range(6):                                     # countdown ticks
        put(tone([980 if k < 4 else 1320], 0.09, 28, 0.24), 0.1 + k * 1.0)
    for rt in ROLL_T:                                      # whoosh + wooden thud per roll
        sw = noise(0.30, 25, int(rt * 10)) * np.linspace(0, 1, int(SR * 0.30)) * 0.26
        put(sw, rt)
        put(tone([180, 260], 0.14, 18, 0.30), rt + ROLL_D - 0.05)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.30), ANS_T + j * 0.06)
    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_roll1", 6.45), ("p02_roll2", 7.45), ("p03_roll3", 8.45),
                    ("p04_ans", 9.8)):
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
