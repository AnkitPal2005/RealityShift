"""Paper cut-out look (ported from SanatanKatha/core/papercut.py, 23 Dec 2026): torn-paper layers, cut-out pieces with a white edge and a lifted
shadow, stop-motion timing and a paper-grain overlay. Everything is drawn in code.

    from core import papercut as pc
    tq = pc.step(t)                                   # stop-motion clock (12 poses a second)
    pc.torn_layer(ctx, 980, "#2B1E33", seed=4)        # a torn strip of paper from y=980 down
    pc.piece(ctx, lambda: draw_figure(...), 540, 1170, tq, enter=0.4)   # a cut-out puppet
    pc.label(ctx, 540, 330, ["58", "RAATEIN"], u, red=("58",))         # torn-paper banner
    pc.grain(ctx)                                     # paper fibres over the whole frame, last
"""

import math
import random

import cairo

from core.engine import H, W, clamp, ease_out_cubic, hexc

FPS_STEP = 12            # stop-motion: poses per second
PAPER = (0.98, 0.96, 0.90)


def step(t, fps=FPS_STEP):
    """Hold each pose for 1/fps s, the way cut-out stop-motion is shot."""
    return math.floor(t * fps) / fps


def boil(tq, seed=0, amp=1.6):
    """Tiny per-pose jitter (hand-placed pieces never land in exactly the same spot)."""
    r = random.Random(int(tq * FPS_STEP) * 131 + seed)
    return r.uniform(-amp, amp), r.uniform(-amp, amp), r.uniform(-0.004, 0.004)


def _rgb(c):
    return hexc(c) if isinstance(c, str) else c


# ---------------------------------------------------------------- torn paper layers

def _edge(y, seed, amp, wave, jag, x0=-700, x1=W + 700, n=110):
    r = random.Random(seed)
    ph = r.uniform(0, math.tau)
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, y - amp * math.sin(x * wave + ph) - amp * 0.4 * math.sin(x * wave * 2.7 + ph * 2)
                    + r.uniform(-jag, jag)))
    return pts


def _poly_down(ctx, pts, dx=0.0, dy=0.0, bottom=H + 1400):   # deep: close-ups never run off the paper
    ctx.move_to(pts[0][0] + dx, bottom)
    for x, y in pts:
        ctx.line_to(x + dx, y + dy)
    ctx.line_to(pts[-1][0] + dx, bottom)
    ctx.close_path()


def torn_layer(ctx, y, col, seed=1, amp=26, wave=0.006, jag=5, shadow=0.32, edge=True):
    """A strip of coloured paper torn along its top edge, filling down to the bottom of the frame."""
    pts = _edge(y, seed, amp, wave, jag)
    if shadow:
        _poly_down(ctx, pts, 0, -10)
        ctx.set_source_rgba(0.06, 0.03, 0.02, shadow)
        ctx.fill()
    if edge:  # the white fibre line a torn edge shows
        _poly_down(ctx, pts, 0, -4)
        ctx.set_source_rgba(*PAPER, 0.85)
        ctx.fill()
    _poly_down(ctx, pts)
    ctx.set_source_rgb(*_rgb(col))
    ctx.fill()


def paper_sky(ctx, cols, seed=0, top=120, span=900):
    """Sky built from flat paper bands (top colour first), each band torn along its lower edge."""
    ctx.set_source_rgb(*_rgb(cols[0]))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    n = len(cols)
    for i, c in enumerate(cols[1:], 1):
        torn_layer(ctx, top + i * (span / n), c, seed=seed + i * 7, amp=10, wave=0.004, jag=3, shadow=0.18)


def disc(ctx, x, y, r, col, a=1.0, lift=8):
    """A paper circle (sun, moon, halo) with its white cut edge and a lifted shadow."""
    ctx.arc(x + lift, y + lift * 1.3, r + 5, 0, math.tau)
    ctx.set_source_rgba(0.06, 0.03, 0.02, 0.30 * a)
    ctx.fill()
    ctx.arc(x, y, r + 5, 0, math.tau)
    ctx.set_source_rgba(*PAPER, a)
    ctx.fill()
    ctx.arc(x, y, r, 0, math.tau)
    ctx.set_source_rgba(*_rgb(col), a)
    ctx.fill()


def rays(ctx, cx, cy, n, r, c1, c2, rot=0.0, a=1.0):
    """Paper sunburst: alternating wedges, the classic papercraft halo."""
    for i in range(n):
        a0 = rot + i * math.tau / n
        ctx.move_to(cx, cy)
        ctx.arc(cx, cy, r, a0, a0 + math.tau / n)
        ctx.close_path()
        ctx.set_source_rgba(*_rgb(c1 if i % 2 else c2), a)
        ctx.fill()


# ---------------------------------------------------------------- cut-out pieces

def cutout(ctx, fn, edge=7, lift=(9, 13), shadow=0.38, bbox=None):
    """Draw fn() as a cut-out paper piece: lifted shadow, white cut edge, then the art.
    Anything drawn by fn gets the edge, so keep glows outside fn."""
    ctx.save()
    if bbox:
        x, y, w, h = bbox
        ctx.rectangle(x - edge - 20, y - edge - 20, w + 2 * edge + 40 + lift[0], h + 2 * edge + 40 + lift[1])
        ctx.clip()
    ctx.push_group()
    fn()
    pat = ctx.pop_group()
    ctx.save()
    ctx.translate(lift[0] + edge * 0.5, lift[1] + edge * 0.5)
    ctx.set_source_rgba(0.06, 0.03, 0.02, shadow)
    ctx.mask(pat)
    ctx.restore()
    if edge:
        for i in range(10):
            a = i * math.tau / 10
            ctx.save()
            ctx.translate(edge * math.cos(a), edge * math.sin(a))
            ctx.set_source_rgb(*PAPER)
            ctx.mask(pat)
            ctx.restore()
    ctx.set_source(pat)
    ctx.paint()
    ctx.restore()


def piece(ctx, fn, px, py, tq, enter=None, side=1, sway=0.012, seed=0, a=1.0, bbox=None, edge=7):
    """A cut-out puppet pinned at (px, py) - usually the feet. It slides in on a stick when `enter` is the
    time it appears (stop-motion steps), sways a little about the pin, and boils between poses."""
    if a <= 0:
        return
    dx = dy = rot = 0.0
    if enter is not None:
        u = clamp((tq - enter) / 0.45)
        if u <= 0:
            return
        k = ease_out_cubic(u)
        dx += side * (1 - k) * 700
        rot += side * (1 - k) * 0.25
    bx, by, br = boil(tq, seed)
    rot += br + sway * math.sin(tq * 2.2 + seed)
    if bbox:  # the clip box travels with the piece (and grows for the entrance tilt)
        pad = 140 * abs(rot) / 0.25 + 4
        bbox = (bbox[0] + dx + bx - pad, bbox[1] + by - pad, bbox[2] + 2 * pad, bbox[3] + 2 * pad)

    def draw():
        ctx.save()
        ctx.translate(px + dx + bx, py + dy + by)
        ctx.rotate(rot)
        ctx.translate(-px, -py)
        fn()
        ctx.restore()

    if a < 1:
        ctx.push_group()
        cutout(ctx, draw, edge=edge, bbox=bbox)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
    else:
        cutout(ctx, draw, edge=edge, bbox=bbox)


def label(ctx, cx, cy, words, u, red=(), size=72, bg="#FFD93B", rot=-0.03, seed=1):
    """Torn-paper banner that drops in and settles in two stop-motion steps."""
    if u <= 0:
        return
    k = clamp(step(u) / 0.25)
    drop = (1 - ease_out_cubic(k)) * -160
    tilt = rot + (1 - k) * 0.12
    paper_label(ctx, cx, cy + drop, words, red=red, size=size, bg=_rgb(bg), rot=tilt, seed=seed)


# ---------------------------------------------------------------- paper fibres

_GRAIN = None


def _grain_surface():
    global _GRAIN
    if _GRAIN is None:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        c.set_source_rgb(1, 1, 1)
        c.paint()
        r = random.Random(11)
        for _ in range(int(W * H / 260)):
            c.rectangle(r.uniform(0, W), r.uniform(0, H), r.choice((1, 2, 2, 3)), r.choice((1, 2)))
            c.set_source_rgba(0.30, 0.22, 0.14, r.uniform(0.04, 0.12))
            c.fill()
        c.set_line_width(1.2)
        for _ in range(1400):  # fibres
            x, y = r.uniform(0, W), r.uniform(0, H)
            a, ln = r.uniform(0, math.tau), r.uniform(8, 26)
            c.move_to(x, y)
            c.curve_to(x + ln * 0.3 * math.cos(a + 0.5), y + ln * 0.3 * math.sin(a + 0.5),
                       x + ln * 0.7 * math.cos(a - 0.4), y + ln * 0.7 * math.sin(a - 0.4),
                       x + ln * math.cos(a), y + ln * math.sin(a))
            c.set_source_rgba(0.35, 0.26, 0.16, r.uniform(0.06, 0.14))
            c.stroke()
        _GRAIN = s
    return _GRAIN


def grain(ctx, a=1.0):
    """Multiply paper fibres over everything drawn so far (call last in a scene)."""
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_MULTIPLY)
    ctx.set_source_surface(_grain_surface(), 0, 0)
    ctx.paint_with_alpha(a)
    ctx.restore()


# ---------------------------------------------------------------- camera, transitions, particles

def cam(ctx, fx, fy, z, k=1.0, ax=540, ay=860):
    """Zoom z about focus (fx, fy); k = how far the focus is pulled to the screen anchor (ax, ay)."""
    tx, ty = fx + (ax - fx) * k, fy + (ay - fy) * k
    ctx.translate(tx, ty)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def shake(tq, at, amp=14, decay=6.0):
    """Stop-motion camera kick after a hit at time `at`."""
    if tq < at:
        return 0.0, 0.0
    e = math.exp(-(tq - at) * decay) * amp
    r = random.Random(int(tq * FPS_STEP) * 7 + 1)
    return r.uniform(-e, e), r.uniform(-e, e)


def tear_in(ctx, t, col="#140A0C", dur=0.32, seed=21):
    """Scene opens by a dark paper sheet being torn away upward (a cut on the beat, never a blank frame)."""
    u = clamp(step(t) / dur)
    if u >= 1:
        return
    y = (1 - ease_out_cubic(u)) * H * 0.7 - 60          # first frame already shows the bottom of the shot
    pts = _edge(y, seed, 30, 0.007, 10)
    for dy, c in ((14, (0.05, 0.02, 0.02, 0.5)), (5, (*PAPER, 1.0)), (0, None)):
        ctx.move_to(pts[0][0], -100)
        for x, yy in pts:
            ctx.line_to(x, yy + dy)
        ctx.line_to(pts[-1][0], -100)
        ctx.close_path()
        if c:
            ctx.set_source_rgba(*c)
        else:
            ctx.set_source_rgb(*_rgb(col))
        ctx.fill()


def bits(ctx, tq, n=26, seed=3, cols=("#F3CD72", "#E8596A", "#FFF2D0"), fall=90, drift=30, size=(8, 18), y0=0, y1=H, a=0.9):
    """Drifting scraps of cut paper (petals / embers) - always something moving on screen."""
    r = random.Random(seed)
    for i in range(n):
        x0, yy0 = r.uniform(-40, W + 40), r.uniform(y0, y1)
        sp, ph, sz = r.uniform(0.6, 1.4), r.uniform(0, math.tau), r.uniform(*size)
        c = cols[i % len(cols)]
        y = y0 + ((yy0 - y0) + tq * fall * sp) % max(1, (y1 - y0))
        x = x0 + drift * math.sin(tq * 1.3 * sp + ph)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(tq * 2.0 * sp + ph)
        ctx.scale(1, 0.55 + 0.45 * math.sin(tq * 3 * sp + ph))
        for dx, dy, cc in ((3, 4, (0.05, 0.02, 0.02, 0.35 * a)), (0, 0, None)):
            ctx.move_to(dx - sz, dy)
            ctx.curve_to(dx - sz * 0.3, dy - sz * 0.8, dx + sz * 0.3, dy - sz * 0.8, dx + sz, dy)
            ctx.curve_to(dx + sz * 0.3, dy + sz * 0.8, dx - sz * 0.3, dy + sz * 0.8, dx - sz, dy)
            ctx.close_path()
            if cc:
                ctx.set_source_rgba(*cc)
            else:
                ctx.set_source_rgba(*_rgb(c), a)
            ctx.fill()
        ctx.restore()


def pulse(ctx, u, col=(0.75, 0.05, 0.08), a=0.45):
    """Red (or any) edge pulse for a hard beat; u = 0..1 since the beat."""
    if u <= 0 or u >= 1:
        return
    k = (1 - u) * a
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.25, W / 2, H / 2, H * 0.75)
    g.add_color_stop_rgba(0, *col, 0)
    g.add_color_stop_rgba(1, *col, k)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()


def paper_label(ctx, cx, cy, words, red=(), size=64, bg=(1, 1, 1), rot=-0.02, seed=1, font="Impact"):
    """Torn-paper subtitle label: Roman words, the ones in `red` drawn red."""
    ctx.save()
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    space = size * 0.28
    widths = [ctx.text_extents(wd).x_advance for wd in words]
    tw = sum(widths) + space * (len(words) - 1)
    pw, ph = tw + size * 0.8, size * 1.45
    ctx.translate(cx, cy)
    ctx.rotate(rot)
    rnd = random.Random(seed)
    pts = []
    n = 18
    for i in range(n + 1):
        pts.append((-pw / 2 + pw * i / n, -ph / 2 + rnd.uniform(-4, 4)))
    for i in range(n + 1):
        pts.append((pw / 2 - pw * i / n, ph / 2 + rnd.uniform(-4, 4)))
    for dx, dy, c in ((7, 8, (0, 0, 0, 0.35)), (0, 0, None)):
        ctx.move_to(pts[0][0] + dx, pts[0][1] + dy)
        for p in pts[1:]:
            ctx.line_to(p[0] + dx, p[1] + dy)
        ctx.close_path()
        if c:
            ctx.set_source_rgba(*c)
        else:
            ctx.set_source_rgb(*bg)
        ctx.fill()
    x = -tw / 2
    for wd, wdt in zip(words, widths):
        ctx.move_to(x, size * 0.36)
        ctx.set_source_rgb(*(hexc("#E3261E") if wd in red else (0.08, 0.08, 0.08)))
        ctx.show_text(wd)
        x += wdt + space
    ctx.restore()
