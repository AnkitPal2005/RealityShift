"""Character preview sheet + one sample 9:16 frame for the Raghav-Mohan + Bal Kanha series.

python tools/toon_sheet.py  ->  output/work/raghav_mohan/character_sheet.png, sample_frame.png
"""
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.toon import (INK, bal_kanha, ell, fill_line, hexc, mohan, mor_pankh, paper_bg, paper_label, poly,  # noqa: E402
                       raghav, vignette)

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output", "work", "raghav_mohan")
HEAD_Y = {"raghav": -436.5, "mohan": -532.5, "kanha": -440.0}
DRAW = {"raghav": raghav, "mohan": mohan, "kanha": bal_kanha}


def text(ctx, x, y, s, size, col=INK, font="Impact", center=True):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    ctx.move_to(x - w / 2 if center else x, y)
    ctx.set_source_rgb(*col)
    ctx.show_text(s)


def head_box(ctx, who, mood, bx, by, k=0.62):
    ctx.save()
    ctx.rectangle(bx - 120, by - 130, 240, 250)
    ctx.set_source_rgb(*hexc("#FBF4E4"))
    ctx.fill_preserve()
    ctx.set_source_rgb(*hexc("#C9B48A"))
    ctx.set_line_width(3)
    ctx.stroke_preserve()
    ctx.clip()
    kw = {"mood": mood}
    if who != "kanha":
        kw["arms"] = ("down", "down")
    else:
        kw["flute"] = False
        kw["glow"] = 0.5
    DRAW[who](ctx, bx, by + 10 - HEAD_Y[who] * k, k, **kw)
    ctx.restore()
    text(ctx, bx, by + 152, mood.replace("_closed", "").upper(), 26, hexc("#7A6A4A"))


def sheet():
    W, H = 1920, 1560
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    paper_bg(ctx, W, H)
    text(ctx, W / 2, 92, "KANHA AUR MOHAN  -  CHARACTER SHEET", 70)
    text(ctx, W / 2, 140, "Original designs for Divya Rahasya (Karm Aur Kripa series)", 30, hexc("#7A6A4A"),
         font="Arial")
    cols = [(330, "raghav", "RAGHAV", ["Class 6 topper, short", "Side-part hair + cowlick", "Red tilak, red thread",
                                         "Orange school bag"]),
            (960, "kanha", "BAL KANHA", ["Seen only by Mohan/Raghav", "Mor-pankh mukut, flute",
                                          "Pitambar + vaijayanti mala", "Always calm, never comic"]),
            (1590, "mohan", "MOHAN", ["Raghav's best friend, tall", "Curly hair, big ears",
                                       "Gap-tooth grin", "Green school bag"])]
    floor = 900
    for x, who, name, notes in cols:
        ell(ctx, x, floor - 4, 130, 22)
        ctx.set_source_rgba(0.3, 0.2, 0.1, 0.18)
        ctx.fill()
        if who == "raghav":
            raghav(ctx, x, floor, 1.0, mood="happy", arms=("hip", "wave"))
        elif who == "mohan":
            mohan(ctx, x, floor, 0.92, mood="happy", arms=("down", "wave"), flip=True)
        else:
            bal_kanha(ctx, x, floor, 0.98, mood="proud", flute=True)
        paper_label(ctx, x, floor + 70, [name], red=("KANHA",), size=56, seed=len(name))
        for i, n in enumerate(notes):
            text(ctx, x, floor + 150 + i * 34, n, 26, hexc("#4A3B2A"), font="Arial")
    moods = {"raghav": ["happy", "sad", "cry", "shock"], "mohan": ["happy", "sad", "cry", "proud"],
             "kanha": ["proud", "happy_closed"]}
    y = 1400
    # bottom row: 4 + 2 + 4 heads
    xs_r = [140, 330, 520, 710]
    xs_k = [865, 1055]
    xs_m = [1210, 1400, 1590, 1780]
    for xs, who in ((xs_r, "raghav"), (xs_k, "kanha"), (xs_m, "mohan")):
        for x, m in zip(xs, moods[who]):
            ctx.save()
            ctx.translate(x, y)
            ctx.scale(0.72, 0.72)
            head_box(ctx, who, m, 0, 0, 0.62)
            ctx.restore()
    vignette(ctx, W, H, 0.25)
    surf.write_to_png(os.path.join(OUT, "character_sheet.png"))


def classroom(ctx, W, H):
    ctx.rectangle(0, 0, W, H)
    ctx.set_source_rgb(*hexc("#CFE3D2"))
    ctx.fill()
    ctx.rectangle(0, 980, W, 260)  # dado
    ctx.set_source_rgb(*hexc("#E8B86A"))
    ctx.fill()
    ctx.rectangle(0, 1240, W, H - 1240)  # floor down to the bottom edge
    ctx.set_source_rgb(*hexc("#B98B5E"))
    ctx.fill()
    for i in range(9):
        ctx.move_to(0, 1300 + i * 75)
        ctx.line_to(W, 1300 + i * 75)
        ctx.set_source_rgba(0.4, 0.25, 0.1, 0.25)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(150, 470, 560, 330)  # chalkboard
    fill_line(ctx, hexc("#2F5A44"), 12)
    ctx.select_font_face("Comic Sans MS")
    ctx.set_font_size(46)
    ctx.set_source_rgba(1, 1, 1, 0.85)
    for i, s in enumerate(["UNIT TEST", "1) 12 x 4 = ?", "2) 81 / 9 = ?"]):
        ctx.move_to(190, 545 + i * 72)
        ctx.show_text(s)
    ctx.rectangle(800, 500, 170, 210)  # Kanha photo on the wall
    fill_line(ctx, hexc("#C98A2E"), 10)
    ctx.rectangle(818, 518, 134, 174)
    ctx.set_source_rgb(*hexc("#FFE9B0"))
    ctx.fill()
    ctx.save()
    ctx.rectangle(818, 518, 134, 174)
    ctx.clip()
    bal_kanha(ctx, 885, 760, 0.33, mood="proud", flute=True)
    ctx.restore()
    for i in range(3):  # marigold string
        ell(ctx, 818 + i * 67, 506, 14, 14)
        fill_line(ctx, hexc("#F29A1E"), 3)
    ctx.arc(540, 380, 56, 0, 6.3)  # clock
    fill_line(ctx, (1, 1, 1), 8)
    ctx.move_to(540, 380)
    ctx.line_to(540, 345)
    ctx.move_to(540, 380)
    ctx.line_to(570, 392)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(6)
    ctx.stroke()
    for x in (120, 650):  # desks
        poly(ctx, [(x - 10, 1060), (x + 320, 1060), (x + 320, 1095), (x - 10, 1095)], hexc("#B0703A"))
        for lx in (x + 10, x + 280):
            ctx.rectangle(lx, 1095, 22, 140)
            fill_line(ctx, hexc("#8A5428"), 6)


def sample_frame():
    W, H = 1080, 1920
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    classroom(ctx, W, H)
    raghav(ctx, 300, 1250, 0.9, mood="proud", arms=("hip", "down"), look=(0.6, 0))
    mohan(ctx, 790, 1250, 0.82, mood="cry", arms=("chest", "down"), flip=True)
    mor_pankh(ctx, 470, 1225, 0.55, -1.2)  # small sign on the floor
    vignette(ctx, W, H, 0.4)
    paper_label(ctx, W / 2, 330, ["TOPPER", "NE", "ZERO", "KYUN", "LIYA?"], red=("ZERO",), size=74,
                bg=hexc("#FFD93B"), rot=-0.03, seed=5)
    paper_label(ctx, W / 2, 1420, ["PURI", "CLASS", "HANS", "PADI"], red=("HANS",), size=70, seed=9)
    surf.write_to_png(os.path.join(OUT, "sample_frame.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    sheet()
    sample_frame()
    print(OUT)
