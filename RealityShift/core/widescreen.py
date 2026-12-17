"""16:9 version of a painted Short (17 Dec 2026): the same scenes, voice and timing on a 1920x1080 camera.

The places are painted 2400 px wide (figures.SPAN), and every shot gets its own window (centre y, zoom) on the tall scene.
  python -m core.widescreen sekhon_pvc --sheet <png>     stills of every shot
  python -m core.widescreen sekhon_pvc                   render (needs the rendered Short: its timing and master audio)
"""

import importlib
import json
import math
import pickle
import subprocess
import sys
from pathlib import Path

import cairo
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from core import engine, lego  # noqa: E402
from core import figures as fg  # noqa: E402
from core import himalaya as hm  # noqa: E402

VW, VH = 1920, 1080
SIDE = 560


def widen():
    """Paint every place from -660 to 1740 instead of -200 to 1280."""
    fg.SPAN[:] = [-660, 1740]
    fg.MARGIN[0] = 660
    ridge, field, snow = hm.ridge, hm.snowfield, hm.snowfall
    big = engine.W + 2 * SIDE

    def shifted(fn, scale_n=None):
        def run(c, *a, **k):
            old, hm.W = hm.W, big
            c.save()
            c.translate(-SIDE, 0)
            if scale_n is not None and len(a) > scale_n:
                a = list(a)
                a[scale_n] = round(a[scale_n] * big / engine.W)
            fn(c, *a, **k)
            c.restore()
            hm.W = old
        return run
    hm.ridge, hm.snowfield, hm.snowfall = shifted(ridge, 5), shifted(field), shifted(snow, 1)


def compose(story, idx, tl):
    sc = engine.SCENES[idx]
    obj, d = sc["obj"], sc["dur"]
    cuts = obj.cuts(d)
    i = max(k for k, x in enumerate(cuts) if tl >= x or k == 0)
    cy, z = story.FRAMES.get(story.SHOTS[obj.key][0][i][1].__name__, (840, 1.0))
    z *= 1 + .03 * tl / d
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH)
    ctx = cairo.Context(surf)
    ctx.save()
    ctx.translate(VW / 2, VH / 2)
    ctx.scale(z, z)
    ctx.translate(-engine.W / 2, -cy)
    obj.draw(ctx, tl, d)
    ctx.restore()
    g = cairo.RadialGradient(VW / 2, VH / 2, VH * .55, VW / 2, VH / 2, VW * .62)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, .5)
    ctx.set_source(g)
    ctx.paint()
    g = cairo.LinearGradient(0, 800, 0, VH)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, .55)
    ctx.set_source(g)
    ctx.rectangle(0, 800, VW, 280)
    ctx.fill()
    engine.text(ctx, "REALITY SHIFT", VW - 60, 54, 26, (1, 1, 1), a=.75, anchor="r", stroke=(0, 0, 0), stroke_w=4)
    caption(ctx, sc, tl, story.HOT)
    dark = clamp01(1 - tl / .16) if idx else 0
    if idx == len(engine.SCENES) - 1:
        dark = max(dark, clamp01((tl - d + .35) / .35))
    if dark:
        ctx.set_source_rgba(0, 0, 0, dark)
        ctx.paint()
    return surf


def caption(ctx, sc, tl, hot, size=84, gap=22, room=1560):
    """lego caption_plain with the width of a 16:9 screen."""
    cur = lego._current(sc, tl)
    if cur is None:
        return
    start, cap = cur
    words = cap.split(" ")
    ws = [engine.text_width(ctx, w, size, font=engine.CAPTION_FONT, bold=False) for w in words]
    total = sum(ws) + gap * (len(ws) - 1)
    k = min(1.0, room / total) * (.86 + .14 * engine.ease_out_back(clamp01((tl - start + .03) / .18)))
    ctx.save()
    ctx.translate(VW / 2, 990)
    ctx.scale(k, k)
    x = -total / 2
    for w, ww in zip(words, ws):
        c = hot.get(w.strip(engine.PUNCT + "."), (1, 1, 1))
        for dx, dy, col, a, sw in ((3, 6, (0, 0, 0), .55, 20), (0, 0, c, 1, 13)):
            engine.text(ctx, w, x + dx, dy, size, col, font=engine.CAPTION_FONT, bold=False, anchor="l", a=a, stroke=(0, 0, 0), stroke_w=sw)
        x += ww + gap
    ctx.restore()


def clamp01(x):
    return max(0.0, min(1.0, x))


def load(name):
    story = importlib.import_module(f"shorts.{name}")
    widen()
    story.WIDE[0] = True
    work = engine.OUT_DIR / "work" / name / "par"
    engine.SCENES.clear()
    for k, s, d, c in pickle.loads((work / "sc.pkl").read_bytes()):
        engine.SCENES.append({"key": k, "obj": story.SCENE_CLASSES[k](), "start": s, "dur": d, "captions": c})
    return story, work


def part(story, a, b, out):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{VW}x{VH}", "-r", str(engine.FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "medium", "-crf", "18", "-threads", "2", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(a, b):
        t = f / engine.FPS
        i = max(k for k, s in enumerate(engine.SCENES) if t >= s["start"] or k == 0)
        sf = compose(story, i, t - engine.SCENES[i]["start"])
        sf.flush()
        p.stdin.write(bytes(sf.get_data()))
    p.stdin.close()
    return p.wait()


def sheet(story, out, per=20):
    shots = []
    for i, s in enumerate(engine.SCENES):
        c = s["obj"].cuts(s["dur"]) + [s["dur"]]
        shots += [(i, a + (b - a) * .6) for a, b in zip(c, c[1:])]
    w, h = 480, 270
    for p in range(0, len(shots), per):
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * 4, h * 5)
        c = cairo.Context(sf)
        for k, (i, x) in enumerate(shots[p:p + per]):
            c.save()
            c.translate(w * (k % 4), h * (k // 4))
            c.scale(w / VW, h / VH)
            c.set_source_surface(compose(story, i, x))
            c.paint()
            c.restore()
        sf.write_to_png(f"{out}_{p // per + 1}.png")


def main():
    a = sys.argv[1:]
    name = a[0]
    story, work = load(name)
    if "--sheet" in a:
        return sheet(story, a[a.index("--sheet") + 1])
    if "--part" in a:
        i = a.index("--part")
        sys.exit(part(story, int(a[i + 1]), int(a[i + 2]), a[i + 3]))
    last = engine.SCENES[-1]
    n, jobs = int((last["start"] + last["dur"]) * engine.FPS), 11
    c = [n * i // jobs for i in range(jobs + 1)]
    ps = [subprocess.Popen([sys.executable, __file__, name, "--part", str(x), str(y), str(work / f"w{i:02d}.mp4")]) for i, (x, y) in enumerate(zip(c, c[1:]))]
    if any(p.wait() for p in ps):
        raise SystemExit("a render part failed")
    (work / "w.txt").write_text("".join(f"file 'w{i:02d}.mp4'\n" for i in range(jobs)))
    out = engine.OUT_DIR / "longform" / f"{name}_16x9.mp4"
    audio = next((engine.OUT_DIR / "work" / name).rglob("master_audio.wav"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "w.txt"), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", str(out)], check=True)
    thumb = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1280, 720)
    ctx = cairo.Context(thumb)
    ctx.scale(2 / 3, 2 / 3)
    story.thumbnail_wide(ctx)
    thumb.write_to_png(str(out.with_name(f"{name}_16x9_thumb.png")))
    print(out)


if __name__ == "__main__":
    main()
