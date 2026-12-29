"""Render a katha with NO voice-over: soft SFX only, the song is added in the YouTube app.

The katha module lists its shot lengths in beats: SONG_BEATS = {"hook": [4, 2], ...}, one number per caption of the scene, so
every cut lands on a beat. Match --bpm to the chosen song and render again if needed.

  python -m core.novoice hanuman_lauh_maanav --preview       # shot sheet with the no-voice timings
  python -m core.novoice hanuman_lauh_maanav                 # render at 128 BPM
  python -m core.novoice hanuman_lauh_maanav --bpm 140
"""

import importlib
import multiprocessing as mp
import os
import subprocess
import sys
from collections import deque
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cairo
import numpy as np

from core import engine, katha

STORY = None


def setup(name, bpm):
    """Fill engine.SCENES with beat-locked timings; returns the total length."""
    global STORY
    STORY = importlib.import_module(f"kathas.{name}")
    engine.SCENES.clear()
    beat, t0 = 60 / bpm, 0
    for key, chunks in STORY.SCRIPT:
        beats = STORY.SONG_BEATS[key]
        assert len(beats) == len(chunks), key
        caps = [(sum(beats[:i]) * beat, cap) for i, (_, cap) in enumerate(chunks)]
        engine.SCENES.append({"key": key, "obj": STORY.SCENE_CLASSES[key](), "start": t0 * beat, "dur": sum(beats) * beat, "captions": caps})
        t0 += sum(beats)
    return t0 * beat


def frame(i):
    t = i / engine.FPS + 1e-6
    idx = max(k for k, s in enumerate(engine.SCENES) if t >= s["start"])
    surf = katha.compose(STORY, idx, t - engine.SCENES[idx]["start"])
    surf.flush()
    return bytes(surf.get_data())


def preview(name):
    shots = [(0, 0.0)]
    for i, s in enumerate(engine.SCENES):
        cuts = [c for c, _ in s["captions"]] + [s["dur"]]
        shots += [(i, a + (b - a) * 0.7) for a, b in zip(cuts, cuts[1:])]
    cols, sw, sh = 7, 330, 587
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * sw, -(-len(shots) // cols) * sh)
    c = cairo.Context(out)
    for n, (i, tl) in enumerate(shots):
        c.save()
        c.translate(n % cols * sw, n // cols * sh)
        c.scale(sw / engine.W, sh / engine.H)
        c.set_source_surface(katha.compose(STORY, i, tl))
        c.paint()
        c.restore()
    path = engine.OUT_DIR / "preview" / f"{name}_shots.png"
    out.write_to_png(str(path))
    print(f"preview: {path}")


def sound(total, path):
    bank, sr = engine.sfx_bank(), engine.SR
    mix = np.zeros(int(total * sr))
    events = [(max(0.0, s["start"] - 0.2), "whoosh") for s in engine.SCENES[1:]]
    for s in engine.SCENES:
        events += [(s["start"] + ev[0], ev[1]) for ev in s["obj"].events(s["dur"])]
    for t, snd in events:
        i = int(t * sr)
        clip = bank[snd][:max(0, len(mix) - i)] * engine.SFX_GAIN[snd]
        mix[i:i + len(clip)] += clip
    mix *= 0.5 / (np.max(np.abs(mix)) + 1e-9)                # leaves room for the song
    fade = int(0.3 * sr)
    mix[-fade:] *= np.linspace(1, 0, fade)
    engine.write_wav(path, mix)


def render(name, bpm):
    from core import policy, upload_kit
    policy.check(STORY, name)
    total = sum(s["dur"] for s in engine.SCENES)
    work = engine.OUT_DIR / "work" / name
    work.mkdir(parents=True, exist_ok=True)
    engine.SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    final = engine.SHORTS_DIR / f"{name}_short.mp4"
    sound(total, work / "sfx.wav")
    n = round(total * engine.FPS)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{engine.W}x{engine.H}", "-r", str(engine.FPS), "-i", "-",
                            "-i", str(work / "sfx.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-threads", "4", "-pix_fmt", "yuv420p", "-c:a", "aac",
                            "-b:a", "192k", "-movflags", "+faststart", str(final)], stdin=subprocess.PIPE)
    workers = max(1, (os.cpu_count() or 2) // 2)
    with ProcessPoolExecutor(workers, mp.get_context("spawn"), initializer=setup, initargs=(name, bpm)) as pool:
        q, nxt = deque(), 0
        for i in range(n):
            while nxt < n and len(q) < workers * 3:          # bounded queue: a frame is 8 MB
                q.append(pool.submit(frame, nxt))
                nxt += 1
            enc.stdin.write(q.popleft().result())
            if i % 150 == 0:
                print(f"frame {i}/{n}", flush=True)
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg failed")
    katha.write_alignment(STORY, final)
    upload_kit.build(STORY, final, total)
    print(f"DONE {final} ({total:.1f} s)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    name_ = sys.argv[1]
    bpm_ = float(sys.argv[sys.argv.index("--bpm") + 1]) if "--bpm" in sys.argv else 128.0
    from core import novoice                                 # the workers import this module by name, so use that copy
    print(f"{novoice.setup(name_, bpm_):.1f} s at {bpm_:.0f} BPM")
    novoice.preview(name_) if "--preview" in sys.argv else novoice.render(name_, bpm_)
