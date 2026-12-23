"""Demo: Bhagwan Parashuram — full murti-standard + paper-cutout character rig.

Generates a 1080x1920 preview PNG with:
  - Full-body Bhagwan Parashuram (jata-joot, tripundra + red tilak, beard, rudraksha mala, saffron dhoti, Parashu axe)
  - Torn-paper backdrop + pc.piece() white cut-out edge + lifted shadow + pc.grain()
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import H, W, hexc, lerp
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.engine import circle, line
from core.hastinapur import purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, stroke
from kathas.geeta_niyam_15_sapna import rays

PARA_SKIN = (hexc("#F2C49A"), hexc("#CE8E60"), hexc("#744020"))
PARA_DHOTI = (hexc("#FF9E3A"), hexc("#D86614"), hexc("#6E2804"))
PARA_ANG = (hexc("#FFD07A"), hexc("#E88A24"), hexc("#7E3808"))
HAIR_DARK = (hexc("#34241E"), hexc("#120A08"))
BEARD_COL = hexc("#1C120E")


def head_parashuram(ctx, t):
    """Sage-warrior head: tall jata-joot topknot, flowing locks behind ears, clear forehead tripundra, sculpted beard."""
    # Flowing locks tucked behind ears/neck
    form(ctx, [(-46, -14), (-58, 22), (-54, 62), (-36, 48), (-34, 8)], HAIR_DARK[0], HAIR_DARK[1], (-58, -14), (-34, 62), w=1.0)
    form(ctx, [(46, -14), (58, 22), (54, 62), (36, 48), (34, 8)], HAIR_DARK[0], HAIR_DARK[1], (34, -14), (58, 62), w=1.0)
    # Main hair cap + temples (high forehead for clean tripundra)
    form(ctx, [(-48, -10), (-52, -46), (-34, -78), (0, -88), (34, -78), (52, -46), (48, -10),
               (38, -34), (18, -48), (0, -45), (-18, -48), (-38, -34)],
         HAIR_DARK[0], HAIR_DARK[1], (-45, -88), (45, -10), k=0.14, w=1.0)
    # Tall Jata-Joot (ascetic topknot) + rudraksha band
    form(ctx, [(-22, -80), (-28, -118), (-14, -142), (0, -148), (14, -142), (28, -118), (22, -80)],
         HAIR_DARK[0], HAIR_DARK[1], (-28, -148), (28, -80), k=0.16, w=1.0)
    for rx in (-16, -8, 0, 8, 16):
        circle(ctx, rx, -84, 4.2, hexc("#8E4218"))
        circle(ctx, rx - 1, -85, 1.5, hexc("#D8844A"), 0.7)
    # Shaiva Tripundra (3 crisp white ash lines) + bold crimson tilak, clear of eyebrows
    for ty in (-42, -36, -30):
        line(ctx, [(-14, ty), (14, ty)], hexc("#FFF6E8"), 2.2, 0.94)
    circle(ctx, 0, -36, 4.0, hexc("#E02020"))
    # Sculpted jaw beard (open around mouth y=18..30 so lips & skin show clearly) + neat moustache + lips
    form(ctx, [(-38, 10), (-34, 44), (-16, 66), (0, 74), (16, 66), (34, 44), (38, 10),
               (24, 32), (12, 34), (0, 35), (-12, 34), (-24, 32)],
         HAIR_DARK[0], BEARD_COL, (-38, 10), (38, 74), k=0.12, w=1.0)
    # Visible warm lips between moustache and beard
    form(ctx, [(-11, 22), (-4, 20), (0, 21), (4, 20), (11, 22), (7, 26), (0, 27), (-7, 26)],
         hexc("#C46A56"), hexc("#883C2E"), (-11, 20), (11, 27), w=0.8)
    line(ctx, [(-10, 22.5), (0, 23.2), (10, 22.5)], hexc("#5A2218"), 1.6, 0.9)
    form(ctx, [(-21, 13), (-8, 8), (0, 12), (8, 8), (21, 13), (12, 17), (0, 14), (-12, 17)],
         HAIR_DARK[0], BEARD_COL, (-21, 8), (21, 17), w=0.8)


p.CAST["parashuram"] = (PARA_SKIN, PARA_DHOTI, PARA_ANG)
p.HEADS["parashuram"] = head_parashuram


def parashu_axe(ctx, x, y, s=1.0, ang=0.0):
    """Bhagwan Parashuram's iconic Parashu (curved crescent battle-axe with golden shaft & rudraksha)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    # Wooden/golden staff
    form(ctx, [(-7, -380), (7, -380), (8, 360), (-8, 360)],
         hexc("#8A4E22"), hexc("#3A1E0A"), (-8, -380), (8, 360), w=1.4)
    # Gold ferrules
    for fy in (-310, -190, 320):
        form(ctx, [(-11, fy - 12), (11, fy - 12), (11, fy + 12), (-11, fy + 12)],
             GOLD_L, GOLD_D, (-11, fy - 12), (11, fy + 12), w=1.0)
    # Crescent steel blade
    form(ctx, [(8, -330), (88, -378), (118, -335), (124, -270), (112, -210), (78, -172), (8, -220)],
         hexc("#EAF2FA"), hexc("#5C6C7E"), (8, -378), (124, -172), k=0.12, w=1.8)
    # Bright cutting edge
    line(ctx, [(88, -376), (118, -335), (124, -270), (112, -210), (78, -174)], hexc("#FFFFFF"), 3.2, 0.9)
    # Back spike
    form(ctx, [(-7, -290), (-48, -275), (-7, -258)], GOLD_L, GOLD_D, (-48, -290), (-7, -258), w=1.2)
    ctx.restore()


def parashuram(ctx, x, y, s, t, mood="firm"):
    """Full murti-standard Bhagwan Parashuram holding his Parashu axe."""
    # Custom arm joints: left arm resting firm, right arm raised holding Parashu
    joints = ((-116, -545), (-110, -425), (132, -575), (185, -510))
    purush(ctx, x, y, s, t, who="parashuram", mood=mood, joints=joints, kinds=("fist", "grip"))
    # Rudraksha mala across chest
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for i in range(13):
        u = i / 12
        mx = lerp(-44, 44, u)
        my = -695 + 115 * math.sin(u * math.pi)
        circle(ctx, mx, my, 7.2, hexc("#7A3412"))
        circle(ctx, mx - 2, my - 2, 2.4, hexc("#D8844A"), 0.7)
    ctx.restore()
    # Parashu in right hand
    parashu_axe(ctx, x + 185 * s, y - 510 * s, s=s * 0.95, ang=-0.12)


def render_demo():
    out_dir = _ROOT / "output" / "preview"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "demo_parashuram.png"

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    tq = pc.step(0.5)

    # Warm saffron-dawn torn-paper world
    ctx.rectangle(0, 0, W, H)
    ctx.set_source_rgb(*hexc("#2A1812"))
    ctx.fill()
    pc.torn_layer(ctx, 260, "#4E2416", seed=11)
    pc.torn_layer(ctx, 560, "#8E3E1C", seed=12)
    pc.torn_layer(ctx, 980, "#C86828", seed=13)
    pc.torn_layer(ctx, 1480, "#3A2218", seed=14)

    # Golden aura behind character
    rays(ctx, 540, 820, 0.5, 0.45)

    # Paper cut-out character piece
    pc.piece(ctx, lambda: parashuram(ctx, 515, 1680, 1.05, tq, mood="firm"),
             515, 1680, tq, seed=22, bbox=(200, 380, 760, 1340))

    # Torn-paper title labels
    pc.label(ctx, 540, 240, ["BHAGWAN", "PARASHURAM"], 1.0, red=("PARASHURAM",))
    pc.label(ctx, 540, 345, ["PAPER", "CUT-OUT"], 1.0, red=("CUT-OUT",), size=50, bg="#FFF7E2", rot=0.02, seed=3)
    pc.grain(ctx)

    surf.write_to_png(str(out_path))
    print("saved:", out_path)


if __name__ == "__main__":
    render_demo()
