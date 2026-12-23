"""Brain Blitz lanes_08 - "WHICH TRAIN REACHES 20 KM STATION?" (Thu 24 Dec 2026)."""
import os
import sys

_GAMES = os.path.dirname(os.path.abspath(__file__))
if _GAMES not in sys.path:
    sys.path.insert(0, _GAMES)

import lanes_07 as base  # noqa: E402
import lanes as ln  # noqa: E402

base.NAME = "lanes_08_en"
base.OUT = os.path.join(ln.BASE, "output", base.NAME)
os.makedirs(base.OUT, exist_ok=True)
base.BEAT_NO = 13
base.STYLE = "chiptune"

TARGET = 20
WIN_IDX = 1
base.TRAINS[:] = [
    dict(q="6 + 4 x 2", ans=14, tag="14 KM!", col=(1.00, 0.56, 0.12), reveal=10.4,
         key=[(4.5, 0.0), (7.4, 0.55), (10.0, 0.72), (10.4, 0.72)]),
    dict(q="4 + 8 x 2", ans=20, tag="STATION!", col=(0.16, 0.78, 0.44), reveal=12.0,
         key=[(4.5, 0.0), (7.5, 0.40), (10.0, 0.72), (12.0, 1.00), (12.5, 1.00)]),
    dict(q="18 - 3 x 2", ans=12, tag="12 KM", col=(0.62, 0.38, 0.92), reveal=9.4,
         key=[(4.5, 0.0), (8.8, 0.60), (9.4, 0.60)]),
    dict(q="10 - 2 x 4", ans=2, tag="2 KM!", col=(0.18, 0.58, 0.96), reveal=6.5,
         key=[(4.5, 0.0), (6.0, 0.14), (6.5, 0.14)]),
]


def _draw_world(ctx, t):
    g = base.cairo.LinearGradient(0, 0, 0, base.H)
    g.add_color_stop_rgb(0.0, 0.08, 0.06, 0.22)
    g.add_color_stop_rgb(0.3, 0.16, 0.14, 0.36)
    g.add_color_stop_rgb(1.0, 0.20, 0.22, 0.28)
    ctx.rectangle(0, 0, base.W, base.H)
    ctx.set_source(g)
    ctx.fill()
    ctx.rectangle(0, base.STATION_Y, base.W, base.H - base.STATION_Y)
    ctx.set_source_rgb(0.24, 0.25, 0.29)
    ctx.fill()
    ctx.rectangle(20, base.STATION_Y - 110, base.W - 40, 110)
    ctx.set_source_rgb(0.16, 0.20, 0.32)
    ctx.fill()
    ctx.new_path()
    base.rrect(ctx, base.W / 2 - 220, base.STATION_Y - 32, 440, 58, 16)
    base.fill_outline(ctx, (0.98, 0.85, 0.22), 5)
    base.text(ctx, f"STATION - {TARGET} KM", base.W / 2, base.STATION_Y - 2, 34, base.INK)


def _header(ctx, t):
    if t < base.PICK_END:
        pulse = 1 + 0.02 * base.math.sin(t * 4)
        base.hl(ctx, 515, 112, 740 * pulse, 108)
        base.text(ctx, "WHICH TRAIN WINS?", 515, 110, 72 * pulse, base.INK)
        base.text(ctx, f"ANSWER = KM  |  {TARGET} = STATION", 515, 222, 42, (1.0, 0.92, 0.35), stroke=base.INK, sw=6)
        left = base.PICK_END - t
        cx, cy, r = 968, 145, 58
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * base.math.pi)
        base.fill_outline(ctx, base.WHITE, 5)
        ctx.set_source_rgb(*base.RED)
        ctx.set_line_width(10)
        ctx.arc(cx, cy, r - 6, -base.math.pi / 2, -base.math.pi / 2 + 2 * base.math.pi * (left / base.PICK_END))
        ctx.stroke()
        base.text(ctx, str(int(base.math.ceil(left))), cx, cy + 2, 54, base.INK)
    elif t < base.ANS_T:
        base.hl(ctx, 540, 118, 700, 98, (0.98, 0.88, 0.30))
        base.text(ctx, "FULL SPEED AHEAD!", 540, 118, 64, base.INK)
    elif t < base.PROMPT_T:
        k = base.ease_out_back((t - base.ANS_T) / 0.3)
        ctx.save()
        ctx.translate(540, 140)
        ctx.scale(k, k)
        base.hl(ctx, 0, 0, 860, 128, (0.18, 0.82, 0.44))
        base.text(ctx, f"{WIN_IDX + 1} WINS!  {base.TRAINS[WIN_IDX]['q']} = {TARGET}", 0, -18, 58, base.WHITE, stroke=base.INK, sw=6)
        base.text(ctx, "BODMAS / PEMDAS: MULTIPLY FIRST!", 0, 34, 34, (1, 0.95, 0.45))
        ctx.restore()
    else:
        k = base.ease_out_back((t - base.PROMPT_T) / 0.3)
        ctx.save()
        ctx.translate(540, 140)
        ctx.scale(k, k)
        base.hl(ctx, 0, 0, 880, 142, (1.0, 0.92, 0.32))
        base.text(ctx, "1, 2, 3 OR 4?", 0, -24, 70, base.INK)
        base.text(ctx, "DID YOU SPOT THE TRAP?", 0, 34, 36, (0.85, 0.14, 0.18))
        ctx.restore()


base.draw_world = _draw_world
base.header = _header

if __name__ == "__main__":
    base.main()
    with open(os.path.join(base.OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            f"TITLE:\nWhich Train Reaches {TARGET} KM Station? BODMAS Trap! #shorts\n\n"
            f"DESCRIPTION:\nRemember BODMAS / PEMDAS — multiply before adding or subtracting!\n\n"
            f"1) 6 + 4 x 2\n2) 4 + 8 x 2\n3) 18 - 3 x 2\n4) 10 - 2 x 4\n\n"
            f"Comment 1, 2, 3, or 4!\n#Shorts #BrainBlitz #MathPuzzle #BODMAS\n\n"
            f"TAGS:\nbodmas puzzle, pemdas math puzzle, which train wins, math riddle shorts, brain blitz, math trap, iq test shorts, math quiz\n"
        )
