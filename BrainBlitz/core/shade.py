"""Shading brushes for Brain Blitz art (16 Dec 2026): splines with gradients, soft light and shadow, rounded tubes.

Light comes from the upper left. Colours are (r, g, b) tuples."""
import math

import cairo


def mix(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def lighter(c, u=0.35):
    return mix(c, (1, 1, 0.95), u)


def darker(c, u=0.4):
    return mix(c, (0.12, 0.04, 0.06), u)


def smooth(ctx, pts, closed=True, k=1 / 6):
    """Catmull-Rom spline through the points."""
    n = len(pts)
    ctx.new_path()
    ctx.move_to(*pts[0])
    for i in range(n if closed else n - 1):
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[0]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else pts[-1]
        ctx.curve_to(p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k,
                     p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k, *p2)
    if closed:
        ctx.close_path()


def soft(ctx, x, y, rx, ry, c, a, rot=0.0):
    """Feathered ellipse: the brush for every highlight, shadow and glow."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(max(rx, 0.1), max(ry, 0.1))
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, *c, a)
    g.add_color_stop_rgba(0.5, *c, a * 0.55)
    g.add_color_stop_rgba(1, *c, 0)
    ctx.set_source(g)
    ctx.rectangle(-1, -1, 2, 2)
    ctx.fill()
    ctx.restore()


def _paint(ctx, col, box, blobs, inside, edge):
    """Fill the current path: light to dark gradient over box, blobs and details clipped inside, thin edge."""
    path = ctx.copy_path()
    ctx.save()
    ctx.clip()
    g = cairo.LinearGradient(*box)
    g.add_color_stop_rgb(0, *lighter(col, 0.30))
    g.add_color_stop_rgb(0.45, *col)
    g.add_color_stop_rgb(1, *darker(col, 0.38))
    ctx.set_source(g)
    ctx.paint()
    for b in blobs:
        soft(ctx, *b)
    if inside:
        inside()
    ctx.restore()
    ctx.new_path()
    if edge:
        ctx.append_path(path)
        ctx.set_source_rgba(*darker(col, 0.72), 0.9)
        ctx.set_line_width(edge)
        ctx.stroke()


def form(ctx, pts, col, blobs=(), inside=None, edge=2.0, k=1 / 6):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    smooth(ctx, pts, k=k)
    _paint(ctx, col, (min(xs), min(ys), max(xs) * 0.8 + min(xs) * 0.2, max(ys)), blobs, inside, edge)


def orb(ctx, x, y, rx, ry, col, rot=0.0, edge=2.0, shine=0.5):
    """Round shaded ellipse."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(rx, ry)
    ctx.new_path()
    ctx.arc(0, 0, 1, 0, math.tau)
    g = cairo.RadialGradient(-0.35, -0.42, 0.05, -0.1, -0.1, 1.15)
    g.add_color_stop_rgb(0, *lighter(col, shine))
    g.add_color_stop_rgb(0.5, *col)
    g.add_color_stop_rgb(1, *darker(col, 0.45))
    ctx.set_source(g)
    ctx.fill_preserve()                                        # the path survives restore, the colour does not
    ctx.restore()
    if edge:
        ctx.set_source_rgba(*darker(col, 0.72), 0.9)
        ctx.set_line_width(edge)
        ctx.stroke()
    ctx.new_path()


def box(ctx, x, y, w, h, r, col, blobs=(), inside=None, edge=2.0):
    ctx.new_path()
    for cx, cy, a in ((x + w - r, y + r, -1), (x + w - r, y + h - r, 0), (x + r, y + h - r, 1), (x + r, y + r, 2)):
        ctx.arc(cx, cy, r, a * math.pi / 2, (a + 1) * math.pi / 2)
    ctx.close_path()
    _paint(ctx, col, (x, y, x + w * 0.3, y + h), blobs, inside, edge)


def tube(ctx, pts, w, col, edge=2.0):
    """Rounded limb, handle or rope of width w through the points."""
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    steps = [(darker(col, 0.72), w + 2 * edge, 0)] if edge else []
    for i in range(7):
        u = i / 6
        c = mix(darker(col, 0.34), col, min(1, u * 1.8)) if u < 0.55 else mix(col, lighter(col, 0.32), (u - 0.55) / 0.45)
        steps.append((c, w * (1 - 0.80 * u), u * w * 0.17))
    for c, lw, off in steps:
        smooth(ctx, [(x - off, y - off) for x, y in pts], closed=False)
        ctx.set_source_rgb(*c)
        ctx.set_line_width(max(1, lw))
        ctx.stroke()
    ctx.restore()


def line(ctx, pts, w, col, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    smooth(ctx, pts, closed=False)
    ctx.set_source_rgba(*col, a)
    ctx.set_line_width(w)
    ctx.stroke()
