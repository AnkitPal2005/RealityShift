"""Shared paper pieces for the five Shorts of 30 Dec 2026 - 3 Jan 2027 (Somnath, Haifa, Jaswantgarh, Ekka, Raahat).

Only props and the scene base live here; every Short draws its own places, cast and shots.
"""

import math
import random
import sys

import cairo

from core import airwar as aw
from core import engine
from core import figures as fg
from core import lego
from core import papercut as pc
from core.engine import *  # noqa: F401,F403
from core.figures import form, mix, person, stroke
from shorts.chabahar import Cued
from shorts.walong_1962 import aim_arms, muzzle, paper_poly

SAFFRON, GREEN, RED, GOLD, SKY = (hexc(c) for c in ("#FFA53A", "#5FE08A", "#FF6A5A", "#FFD166", "#8FD8FF"))
FG = 1700


def ease(u):
    return ease_out_cubic(clamp(u))


def spec(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


class Shot(Cued):
    """CUES = {name: (WORD, fallback fraction)}; EV = [(cue name or "0", offset, sound)]; paint() draws the picture."""
    CUES = {}
    EV = (("0", 0.0, "whoosh"),)

    def beats(self, d):
        return {k: self.cue(w, d * f) for k, (w, f) in self.CUES.items()}

    def events(self, d):
        b = self.beats(d)
        b["0"] = 0.02
        return [(b[k] + o, snd) for k, o, snd in self.EV if b[k] + o < d]

    def draw(self, ctx, t, d):
        self.paint(ctx, t, pc.step(t), d, self.beats(d))
        pc.grain(ctx)


def piece(ctx, fn, x, y, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=360, h=1080, low=70):
    pc.piece(ctx, fn, x, y, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w * s, y - h * s, 2 * w * s, h * s + low))


def man(ctx, who, x, y, s, tq, pose="stand", mood="firm", flip=False, enter=None, side=-1, seed=0, a=1.0, w=360, **kw):
    """One cut-out character with the feet at (x, y)."""
    piece(ctx, lambda: person(ctx, x, y, s, tq + seed * 0.7, who, pose=pose, mood=mood, flip=flip, **kw), x, y, tq, s=s, enter=enter, side=side,
          seed=seed, a=a, w=w)


def gunner(ctx, who, x, y, s, tq, gun="rifle", fire=0.0, flip=False, mood="firm", enter=None, side=-1, seed=0, walk=False):
    """A character firing along +x (flip = along -x); the flash stays outside the cut-out."""
    piece(ctx, lambda: person(ctx, x, y, s, tq + seed, who, pose="none", mood=mood, flip=flip, walk=walk,
                              arms=lambda: aim_arms(ctx, fg.WHO[who], gun, recoil=fire)), x, y, tq, s=s, w=560, enter=enter, side=side, seed=seed)
    muzzle(ctx, x, y, s, flip, fire, gun=gun)


def foe(ctx, x, y, s, tq, col="#241C1A", flip=False, seed=0, who="guard", pose="guard", walk=True, a=1.0, rim="#C8A078"):
    """An attacker as a dark paper silhouette with a rifle."""
    piece(ctx, lambda: fg.silhouette(ctx, lambda c=None: person(c or ctx, x, y, s, tq + seed * 0.37, who, pose=pose, mood="firm", flip=flip, walk=walk),
                                     hexc(col), hexc(rim)), x, y, tq, s=s, seed=seed, a=a)


def flick(tq, rate=9.0, ph=0.0):
    """Automatic fire: 0..1 flash strength on a stepped clock."""
    return max(0.0, math.sin(tq * rate * math.tau / 2 + ph)) ** 2


def streaks(ctx, tq, x0, y0, x1, y1, n=6, spread=90, seed=0, col="#FFE08A"):
    """Tracer dashes flying from (x0, y0) to (x1, y1)."""
    r = random.Random(seed)
    for _ in range(n):
        o, sp, dy0, dy1 = r.random(), r.uniform(1.6, 2.6), r.uniform(-20, 20), r.uniform(-spread, spread)
        u = (tq * sp + o) % 1
        v = min(1, u + 0.07)
        ax, ay = lerp(x0, x1, u), lerp(y0 + dy0, y1 + dy1, u)
        bx, by = lerp(x0, x1, v), lerp(y0 + dy0, y1 + dy1, v)
        line(ctx, [(ax, ay), (bx, by)], hexc("#FF9A3A"), 13, 0.45)
        line(ctx, [(ax, ay), (bx, by)], hexc(col), 6)


def sheet(ctx, col, seed=1, rings=9):
    """Kraft staff-map paper with contour rings."""
    ctx.set_source_rgb(*hexc(col))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(seed)
    dark = mix(hexc(col), (0.35, 0.2, 0.05), 0.4)
    for k in range(rings):
        cx, cy = r.uniform(60, 1020), r.uniform(520, 1700)
        for j in range(4):
            ctx.save()
            ctx.translate(cx, cy)
            ctx.rotate(k)
            ctx.scale(1.5, 1)
            ctx.arc(0, 0, 34 + 30 * j, 0, math.tau)
            ctx.restore()
            stroke(ctx, dark, 2.4, 0.5)


def polyline(ctx, pts, u, col, w, dash=None):
    """The first u (0..1) of a polyline."""
    n = (len(pts) - 1) * clamp(u)
    i = int(n)
    out = list(pts[:i + 1])
    if i < len(pts) - 1:
        f = n - i
        out.append((lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)))
    if len(out) < 2:
        return out[-1]
    ctx.move_to(*out[0])
    for p in out[1:]:
        ctx.line_to(*p)
    if dash:
        ctx.set_dash(dash)
    stroke(ctx, hexc(col), w)
    ctx.set_dash([])
    return out[-1]


def pin(ctx, x, y, tq, col="#D8281E", u=1.0):
    if u <= 0:
        return
    q = ease(u / 0.25)
    rr = 24 + 46 * ((tq * 0.9) % 1)
    ctx.new_path()
    ctx.arc(x, y, rr, 0, math.tau)
    stroke(ctx, hexc(col), 6, 0.8 * (1 - (tq * 0.9) % 1))
    pc.disc(ctx, x, y - 200 * (1 - q), 24, col)


def paper_card(ctx, x, y, w, h, col="#FFF8EA", rot=0.0, body=None):
    """A lifted sheet of paper; body() draws on it around (0, 0)."""
    def fn():
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rot)
        rrect(ctx, -w / 2, -h / 2, w, h, 10)
        rgba(ctx, hexc(col))
        ctx.fill()
        if body:
            body()
        ctx.restore()
    pc.cutout(ctx, fn, edge=6)


def sun_rays(ctx, tq, x, y, c1="#FFF0B8", c2="#FFFFFF", a=0.22):
    pc.rays(ctx, x, y, 20, 1700, c1, c2, rot=tq * 0.08, a=a)


def petals(ctx, tq, seed=5, n=26):
    pc.bits(ctx, tq, n=n, seed=seed, cols=("#FF9933", "#FFFFFF", "#138808"), fall=120, drift=40)


def ending(story_name, ctx, t, question, at=0.1, y=560, **kw):
    lego.ending(sys.modules[story_name], ctx, t, t - at, t - at - 0.55, question=question, y=y, **kw)


def headline(ctx, rows):
    """Thumbnail text over a dark top gradient: rows of (text, y, size, colour)."""
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.85)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    for s, y, size, c in rows:
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, s, 540, y, size, hexc(c), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)


def run(name):
    """The render entry every story's main() calls."""
    import importlib
    from core import upload_kit
    story = importlib.import_module(f"shorts.{name}")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))
