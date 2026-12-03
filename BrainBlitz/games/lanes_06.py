"""Brain Blitz lanes_06 - "WHICH TRAIN REACHES THE STATION?" BODMAS bullet train race (4 rail tracks).

Tight 16.5s pacing (winner is Train 2 so viewers can't pattern-guess Lane 4!):
  1) 3 + 4 x 2  = 11  (left-to-right 14 -> THE TRAP: surges ahead, stops at 11 KM)
  2) 1 + 7 x 2  = 15  (left-to-right 16 -> WINNER! Pulls into the 15 KM STATION!)
  3) 12 - 3 x 2 = 6   (left-to-right 18 -> stops at 6 KM)
  4) 10 - 5 x 2 = 0   (left-to-right 10 -> stuck at 0 KM!)

Timeline: 0-4.5s countdown | 4.5-12.5s race | 12.5-13.8s answer | 13.8-15.8s prompt | 15.8-16.5s loop.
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

NAME = "lanes_06_en"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 16.5
BEAT_NO = 11
STYLE = "chiptune"
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)

PICK_END, RACE_END, ANS_T, PROMPT_T, LOOP_T = 4.5, 12.5, 12.5, 13.8, 15.8

LANE_X = [24, 286, 548, 810]
LW = 246
START_Y = 1715
STATION_Y = 410
TRAVEL = START_Y - 120 - STATION_Y

TRAINS = [
    dict(q="3 + 4 x 2", ans=11, tag="11 KM!", col=(1.00, 0.56, 0.12), reveal=10.4,
         key=[(4.5, 0.0), (7.4, 0.50), (10.0, 0.73), (10.4, 0.73)]),
    dict(q="1 + 7 x 2", ans=15, tag="STATION!", col=(0.16, 0.78, 0.44), reveal=12.0,
         key=[(4.5, 0.0), (7.5, 0.40), (10.0, 0.70), (12.0, 1.00), (12.5, 1.00)]),
    dict(q="12 - 3 x 2", ans=6, tag="6 KM", col=(0.62, 0.38, 0.92), reveal=8.3,
         key=[(4.5, 0.0), (7.9, 0.40), (8.3, 0.40)]),
    dict(q="10 - 5 x 2", ans=0, tag="0 KM!", col=(0.18, 0.58, 0.96), reveal=6.0,
         key=[(4.5, 0.0), (5.2, 0.03), (5.8, 0.0), (6.0, 0.0)]),
]


def train_prog(i, t):
    if t <= PICK_END:
        return 0.0
    pts = TRAINS[i]["key"]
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


def draw_world(ctx, t):
    # Dusk city skyline sky
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.08, 0.06, 0.20)
    g.add_color_stop_rgb(0.3, 0.16, 0.14, 0.34)
    g.add_color_stop_rgb(1.0, 0.22, 0.24, 0.30)
    ctx.rectangle(0, 0, W, H)
    ctx.set_source(g)
    ctx.fill()

    # Ballast bed
    ctx.rectangle(0, STATION_Y, W, H - STATION_Y)
    ctx.set_source_rgb(0.24, 0.25, 0.29)
    ctx.fill()

    # Station roof & platform at top
    ctx.rectangle(20, STATION_Y - 110, W - 40, 110)
    ctx.set_source_rgb(0.16, 0.20, 0.32)
    ctx.fill()
    ctx.new_path()
    rrect(ctx, W / 2 - 220, STATION_Y - 32, 440, 58, 16)
    fill_outline(ctx, (0.98, 0.85, 0.22), 5)
    text(ctx, "STATION - 15 KM", W / 2, STATION_Y - 2, 34, INK)


def draw_lane(ctx, i, t):
    T = TRAINS[i]
    x = LANE_X[i]
    px = x + LW / 2

    # Wooden sleepers + steel rails
    ctx.set_source_rgb(0.38, 0.26, 0.18)
    for sy in range(STATION_Y + 30, START_Y + 40, 44):
        ctx.rectangle(px - 62, sy, 124, 14)
    ctx.fill()

    ctx.set_source_rgb(0.75, 0.78, 0.84)
    ctx.set_line_width(8)
    for rx in (px - 44, px + 44):
        ctx.move_to(rx, STATION_Y + 26)
        ctx.line_to(rx, START_Y + 40)
    ctx.stroke()

    prog = train_prog(i, t)
    ty = START_Y - prog * TRAVEL
    moving = PICK_END < t < T["reveal"]
    jx = math.sin(t * 50 + i) * (2.5 if moving else 0.0)

    # Bullet train body
    ctx.save()
    ctx.translate(px + jx, ty)
    # Speed trail
    if moving:
        ctx.set_source_rgba(*T["col"], 0.4)
        ctx.rectangle(-26, -10, 52, 85)
        ctx.fill()

    # Nose + carriage
    ctx.new_path()
    ctx.move_to(0, -152)
    ctx.curve_to(38, -118, 40, -65, 38, -4)
    ctx.line_to(-38, -4)
    ctx.curve_to(-40, -65, -38, -118, 0, -152)
    ctx.close_path()
    fill_outline(ctx, WHITE, 5)

    # Color stripe & windshield
    ctx.save()
    ctx.clip()
    ctx.rectangle(-42, -85, 84, 24)
    ctx.set_source_rgb(*T["col"])
    ctx.fill()
    ctx.restore()

    # Re-stroke outline
    ctx.new_path()
    ctx.move_to(0, -152)
    ctx.curve_to(38, -118, 40, -65, 38, -4)
    ctx.line_to(-38, -4)
    ctx.curve_to(-40, -65, -38, -118, 0, -152)
    ctx.close_path()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()

    # Dark cockpit glass
    ctx.new_path()
    rrect(ctx, -24, -124, 48, 28, 10)
    fill_outline(ctx, (0.14, 0.22, 0.34), 3)

    text(ctx, str(i + 1), 0, -34, 34, INK)
    ctx.restore()

    # Math card at bottom
    card_y = START_Y + 72
    ctx.new_path()
    rrect(ctx, x + 8, card_y, LW - 16, 66, 14)
    fill_outline(ctx, WHITE, 4)
    show_ans = t >= T["reveal"]
    label = f"{T['q']} = {T['ans']}" if show_ans else T["q"]
    text(ctx, label, px, card_y + 34, 31 if show_ans else 38, INK)

    if show_ans:
        k = ease_out_back((t - T["reveal"]) / 0.25)
        tag_y = (ty + 46) if T["ans"] == 15 else max(STATION_Y + 56, ty - 178)
        bg = (0.16, 0.78, 0.42) if T["ans"] == 15 else (RED if T["ans"] == 0 else (0.98, 0.82, 0.20))
        fg = WHITE if T["ans"] in (15, 0) else INK
        ctx.save()
        ctx.translate(px, tag_y)
        ctx.scale(k, k)
        ctx.new_path()
        rrect(ctx, -98, -26, 196, 52, 16)
        fill_outline(ctx, bg, 4)
        text(ctx, T["tag"], 0, 1, 30, fg)
        ctx.restore()


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        hl(ctx, 515, 112, 740 * pulse, 108)
        text(ctx, "WHICH TRAIN WINS?", 515, 110, 72 * pulse, INK)
        text(ctx, "ANSWER = KM  |  15 = STATION", 515, 222, 42, (1.0, 0.92, 0.35), stroke=INK, sw=6)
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
        text(ctx, "FULL SPEED AHEAD!", 540, 118, 64, INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.3)
        ctx.save()
        ctx.translate(540, 140)
        ctx.scale(k, k)
        hl(ctx, 0, 0, 860, 128, (0.18, 0.82, 0.44))
        text(ctx, "2 WINS!  1 + 7 x 2 = 15", 0, -18, 58, WHITE, stroke=INK, sw=6)
        text(ctx, "BODMAS / PEMDAS: MULTIPLY FIRST!", 0, 34, 34, (1, 0.95, 0.45))
        ctx.restore()
    else:
        k = ease_out_back((t - PROMPT_T) / 0.3)
        ctx.save()
        ctx.translate(540, 140)
        ctx.scale(k, k)
        hl(ctx, 0, 0, 880, 142, (1.0, 0.92, 0.32))
        text(ctx, "1, 2, 3 OR 4?", 0, -24, 70, INK)
        text(ctx, "DID YOU SPOT THE TRAP?", 0, 34, 36, (0.85, 0.14, 0.18))
        ctx.restore()


def draw_frame(ctx, t):
    draw_world(ctx, t)
    for i in range(4):
        draw_lane(ctx, i, t)
    header(ctx, t)
    if t >= LOOP_T:
        a = clamp((t - LOOP_T) / (DUR - LOOP_T))
        ctx.push_group()
        draw_world(ctx, 0.0)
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

    # Train horn at departure
    put(tone([440, 554], 0.4, 4, 0.34), PICK_END)

    for idx, f in ((3, 140), (2, 380), (0, 520)):
        put(tone([f], 0.28, 8, 0.28), TRAINS[idx]["reveal"])

    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.65, 5, 0.34), TRAINS[1]["reveal"] + j * 0.06)

    put(tone([784, 988, 1175], 0.9, 4, 0.28), PROMPT_T)
    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_race", 6.5), ("p02_win", 12.2), ("p03_prompt", 14.5)]:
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
