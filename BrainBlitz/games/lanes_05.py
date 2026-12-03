"""Brain Blitz lanes_05 - "WHO SCORES THE GOAL?" BODMAS football penalty shootout (4 pitch lanes).

Tight 16.5s pacing (zero dead hold at the end!):
  1) 3 + 3 x 2  = 9   (left-to-right 12 -> THE TRAP: rockets ahead, stops short at 9M)
  2) 10 - 2 x 2 = 6   (left-to-right 16 -> stops at 6M)
  3) 8 - 4 x 2  = 0   (left-to-right 8  -> blocked at 0M)
  4) 2 + 5 x 2  = 12  (left-to-right 14 -> curves straight into the 12M GOAL!)

Timeline: 0-4.5s countdown | 4.5-12.5s kicks & staggered stops |
          12.5-13.8s answer | 13.8-15.8s prompt | 15.8-16.5s loop fade.
"""
import os
import sys
import math
import subprocess

import numpy as np
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling games (maze_01, cups_01...)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))  # shared engine
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, text, rrect, fill_outline, INK  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "lanes_05_en"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 16.5
BEAT_NO = 9
STYLE = "house"
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)

PICK_END, KICK_END, ANS_T, PROMPT_T, LOOP_T = 4.5, 12.5, 12.5, 13.8, 15.8

LANE_X = [24, 286, 548, 810]
LW = 246
SPOT_Y = 1710
GOAL_Y = 410
TRAVEL = SPOT_Y - 100 - GOAL_Y

BALLS = [
    dict(q="3 + 3 x 2", ans=9, tag="9M SHORT!", col=(1.00, 0.56, 0.12), reveal=10.2,
         key=[(4.5, 0.0), (7.2, 0.48), (9.8, 0.75), (10.2, 0.75)]),
    dict(q="10 - 2 x 2", ans=6, tag="6M", col=(0.62, 0.38, 0.92), reveal=8.2,
         key=[(4.5, 0.0), (7.8, 0.50), (8.2, 0.50)]),
    dict(q="8 - 4 x 2", ans=0, tag="0M BLOCKED!", col=(0.18, 0.58, 0.96), reveal=6.0,
         key=[(4.5, 0.0), (5.2, 0.04), (5.8, 0.0), (6.0, 0.0)]),
    dict(q="2 + 5 x 2", ans=12, tag="GOAL!!", col=(0.95, 0.26, 0.46), reveal=12.0,
         key=[(4.5, 0.0), (7.5, 0.38), (10.0, 0.68), (12.0, 1.00), (12.5, 1.00)]),
]


def ball_prog(i, t):
    if t <= PICK_END:
        return 0.0
    pts = BALLS[i]["key"]
    if t >= pts[-1][0]:
        return pts[-1][1]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t <= t1:
            return p0 + (p1 - p0) * ease((t - t0) / max(1e-4, t1 - t0))
    return pts[-1][1]


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def draw_pitch(ctx, t):
    # Night stadium sky at top
    g = cairo.LinearGradient(0, 0, 0, GOAL_Y)
    g.add_color_stop_rgb(0.0, 0.04, 0.07, 0.16)
    g.add_color_stop_rgb(1.0, 0.09, 0.16, 0.30)
    ctx.rectangle(0, 0, W, GOAL_Y)
    ctx.set_source(g)
    ctx.fill()

    # Stadium floodlight glow
    for fx in (180, 900):
        lg = cairo.RadialGradient(fx, 180, 10, fx, 180, 220)
        lg.add_color_stop_rgba(0, 1, 1, 0.9, 0.35)
        lg.add_color_stop_rgba(1, 1, 1, 0.9, 0.0)
        ctx.set_source(lg)
        ctx.arc(fx, 180, 220, 0, 2 * math.pi)
        ctx.fill()

    # Striped green football pitch
    stripe_h = 120
    y = GOAL_Y
    idx = 0
    while y < H:
        ctx.rectangle(0, y, W, stripe_h)
        ctx.set_source_rgb(0.11, 0.44, 0.19) if idx % 2 == 0 else ctx.set_source_rgb(0.14, 0.52, 0.23)
        ctx.fill()
        y += stripe_h
        idx += 1

    # Goal net box at top
    ctx.rectangle(24, GOAL_Y - 120, W - 48, 120)
    ctx.set_source_rgba(1, 1, 1, 0.14)
    ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.28)
    ctx.set_line_width(2)
    for gx in range(36, W - 24, 36):
        ctx.move_to(gx, GOAL_Y - 120)
        ctx.line_to(gx, GOAL_Y)
    for gy in range(GOAL_Y - 120, GOAL_Y + 1, 30):
        ctx.move_to(24, gy)
        ctx.line_to(W - 24, gy)
    ctx.stroke()

    # Goal crossbar & line
    ctx.set_source_rgb(*WHITE)
    ctx.set_line_width(10)
    ctx.move_to(24, GOAL_Y)
    ctx.line_to(W - 24, GOAL_Y)
    ctx.stroke()

    # Goal banner
    ctx.new_path()
    rrect(ctx, W / 2 - 190, GOAL_Y - 30, 380, 56, 16)
    fill_outline(ctx, (0.98, 0.85, 0.22), 5)
    text(ctx, "GOAL - 12M!", W / 2, GOAL_Y - 1, 36, INK)


def draw_lane(ctx, i, t):
    B = BALLS[i]
    x = LANE_X[i]
    px = x + LW / 2
    # Lane borders
    ctx.set_source_rgba(1, 1, 1, 0.25)
    ctx.set_line_width(4)
    ctx.move_to(x + 6, GOAL_Y)
    ctx.line_to(x + 6, SPOT_Y + 40)
    ctx.move_to(x + LW - 6, GOAL_Y)
    ctx.line_to(x + LW - 6, SPOT_Y + 40)
    ctx.stroke()

    # Penalty spot
    ctx.arc(px, SPOT_Y, 14, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.85)
    ctx.fill()

    prog = ball_prog(i, t)
    by = SPOT_Y - prog * TRAVEL
    moving = PICK_END < t < B["reveal"]

    # Glowing trail behind ball
    if prog > 0.02:
        ctx.set_source_rgba(*B["col"], 0.45)
        ctx.set_line_width(18)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(px, SPOT_Y)
        ctx.line_to(px, by + 20)
        ctx.stroke()

    # Soccer ball
    ctx.save()
    ctx.translate(px, by)
    if moving:
        ctx.rotate((t - PICK_END) * 10.0)
    r = 46
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    fill_outline(ctx, WHITE, 5)
    # Classic pentagon patches
    ctx.set_source_rgb(*INK)
    ctx.arc(0, 0, 14, 0, 2 * math.pi)
    ctx.fill()
    for a in range(5):
        ang = a * 2 * math.pi / 5
        ctx.arc(math.cos(ang) * 32, math.sin(ang) * 32, 9, 0, 2 * math.pi)
        ctx.fill()
    ctx.restore()

    # Number badge on ball
    ctx.new_path()
    ctx.arc(px + 34, by - 34, 20, 0, 2 * math.pi)
    fill_outline(ctx, B["col"], 3)
    text(ctx, str(i + 1), px + 34, by - 34, 24, WHITE)

    # Math card at bottom
    card_y = SPOT_Y + 72
    ctx.new_path()
    rrect(ctx, x + 8, card_y, LW - 16, 66, 14)
    fill_outline(ctx, WHITE, 4)
    show_ans = t >= B["reveal"]
    label = f"{B['q']} = {B['ans']}" if show_ans else B["q"]
    text(ctx, label, px, card_y + 34, 32 if show_ans else 38, INK)

    if show_ans:
        k = ease_out_back((t - B["reveal"]) / 0.25)
        ty = (by + 74) if B["ans"] == 12 else max(GOAL_Y + 56, by - 82)
        bg = (0.16, 0.78, 0.42) if B["ans"] == 12 else (RED if B["ans"] == 0 else (0.98, 0.82, 0.20))
        fg = WHITE if B["ans"] in (12, 0) else INK
        ctx.save()
        ctx.translate(px, ty)
        ctx.scale(k, k)
        ctx.new_path()
        rrect(ctx, -104, -26, 208, 52, 16)
        fill_outline(ctx, bg, 4)
        text(ctx, B["tag"], 0, 1, 30, fg)
        ctx.restore()


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        hl(ctx, 515, 112, 740 * pulse, 108)
        text(ctx, "WHO SCORES THE GOAL?", 515, 110, 68 * pulse, INK)
        text(ctx, "ANSWER = METERS  |  12 = GOAL", 515, 222, 42, (1.0, 0.92, 0.35), stroke=INK, sw=6)
        left = PICK_END - t
        cx, cy, r = 968, 145, 58
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, WHITE, 5)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(10)
        ctx.arc(cx, cy, r - 6, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (left / PICK_END))
        ctx.stroke()
        text(ctx, str(int(math.ceil(left))), cx, cy + 2, 54, INK)
    elif t < ANS_T:
        hl(ctx, 540, 118, 700, 98, (0.98, 0.88, 0.30))
        text(ctx, "GOAL OR BLOCKED?!", 540, 118, 66, INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.3)
        ctx.save()
        ctx.translate(540, 140)
        ctx.scale(k, k)
        hl(ctx, 0, 0, 860, 128, (0.18, 0.82, 0.44))
        text(ctx, "4 SCORES!  2 + 5 x 2 = 12", 0, -18, 58, WHITE, stroke=INK, sw=6)
        text(ctx, "BODMAS / PEMDAS: MULTIPLY FIRST!", 0, 34, 34, (1, 0.95, 0.45))
        ctx.restore()
    else:
        k = ease_out_back((t - PROMPT_T) / 0.3)
        ctx.save()
        ctx.translate(540, 140)
        ctx.scale(k, k)
        hl(ctx, 0, 0, 880, 142, (1.0, 0.92, 0.32))
        text(ctx, "1, 2, 3 OR 4?", 0, -24, 70, INK)
        text(ctx, "DID YOU GET IT RIGHT?", 0, 34, 36, (0.85, 0.14, 0.18))
        ctx.restore()


def draw_frame(ctx, t):
    draw_pitch(ctx, t)
    for i in range(4):
        draw_lane(ctx, i, t)
    header(ctx, t)
    if t >= LOOP_T:
        a = clamp((t - LOOP_T) / (DUR - LOOP_T))
        ctx.push_group()
        draw_pitch(ctx, 0.0)
        for i in range(4):
            draw_lane(ctx, i, 0.0)
        header(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


def build_audio(path):
    import beats
    mix = beats.music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=BEAT_NO,
                          breaks=[(PICK_END - 0.3, PICK_END + 0.1)], build=(2.5, PICK_END))

    def put(seg, t, vol=1.0):
        i = int(t * SR)
        if i >= len(mix):
            return
        n = min(len(seg), len(mix) - i)
        mix[i:i + n] += seg[:n] * vol

    def tone(freqs, dur, decay=6.0, vol=0.45):
        tt = np.arange(int(SR * dur)) / SR
        w = np.zeros_like(tt)
        for f in freqs:
            w += np.sin(2 * np.pi * f * tt)
        return (w / len(freqs)) * np.exp(-tt * decay) * np.minimum(1, tt / 0.004) * vol

    for s in range(int(PICK_END)):
        put(tone([780, 1560], 0.12, 18, 0.32), float(s))

    # Referee whistle at kick-off
    put(tone([2600, 2750], 0.35, 5, 0.35), PICK_END)

    for idx, f in ((2, 140), (1, 380), (0, 520)):
        put(tone([f], 0.28, 8, 0.28), BALLS[idx]["reveal"])

    # Goal fanfare
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.65, 5, 0.34), BALLS[3]["reveal"] + j * 0.06)

    put(tone([784, 988, 1175], 0.9, 4, 0.28), PROMPT_T)
    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_kick", 5.5), ("p02_mid", 9.0), ("p03_goal", 12.2), ("p04_prompt", 14.5)]:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.0)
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
