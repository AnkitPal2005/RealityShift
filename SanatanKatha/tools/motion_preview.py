"""Moving preview with music + SFX, before any voice exists (AGENTS.md #25: show it before asking for the voice).

python tools/motion_preview.py <katha>  ->  output/preview/<katha>_motion.mp4
Scene length is estimated from the spoken words (DR ~0.37 s per word, already incl. Kiki's line pauses);
captions start in proportion to their word counts. The real render re-times everything from the voice.
"""
import hashlib
import importlib
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from core import engine, katha  # noqa: E402

SEC_PER_WORD = 0.37


def main(name):
    story = importlib.import_module(f"kathas.{name}")
    engine.SCENES.clear()
    t0 = 0.0
    for key, chunks in story.SCRIPT:
        words = [len(hi.split()) for hi, _ in chunks]
        speak = sum(words) * SEC_PER_WORD
        caps, acc = [], 0
        for n, (_, cap) in zip(words, chunks):
            caps.append((speak * acc / sum(words), cap))
            acc += n
        dur = speak
        engine.SCENES.append({"key": key, "obj": story.SCENE_CLASSES[key](), "start": t0, "dur": dur, "captions": caps})
        t0 += dur
    total = t0
    out = engine.OUT_DIR / "preview"
    out.mkdir(parents=True, exist_ok=True)
    wav, mp4 = out / f"{name}_motion_audio.wav", out / f"{name}_motion.mp4"

    n = int(total * engine.SR)
    music = engine.MUSIC_STYLES[getattr(story, "MUSIC_STYLE", "tension")](
        total, bpm=getattr(story, "MUSIC_BPM", 100),
        seed=getattr(story, "MUSIC_SEED", int(hashlib.md5(name.encode()).hexdigest()[:8], 16)))
    mix = np.pad(music, (0, max(0, n - len(music))))[:n] * getattr(story, "MUSIC_VOLUME", 0.2) * 1.6
    bank = engine.sfx_bank()
    events = [(max(0.0, s["start"] - 0.2), "whoosh") for s in engine.SCENES[1:]] \
        if getattr(story, "SCENE_WHOOSH", True) else []
    for s in engine.SCENES:
        events += [(s["start"] + ev[0], ev[1]) for ev in s["obj"].events(s["dur"])]
    for et, snd in events:
        clip = bank[snd] * engine.SFX_GAIN[snd] * getattr(story, "SFX_SCALE", 1.0)
        i0 = int(et * engine.SR)
        end = min(n, i0 + len(clip))
        if end > i0:
            mix[i0:end] += clip[:end - i0]
    mix *= 0.89 / (np.max(np.abs(mix)) + 1e-9)
    engine.write_wav(wav, mix)

    frames = int(total * engine.FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s",
                           f"{engine.W}x{engine.H}", "-r", str(engine.FPS), "-i", "-", "-i", str(wav),
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "veryfast",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", str(mp4)], stdin=subprocess.PIPE)
    for f in range(frames):
        t = f / engine.FPS
        idx = max(i for i, s in enumerate(engine.SCENES) if t >= s["start"] or i == 0)
        surf = katha.compose(story, idx, t - engine.SCENES[idx]["start"])
        surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close()
    ff.wait()
    wav.unlink(missing_ok=True)
    print(f"{mp4}  ({total:.1f} s, {len(engine.SCENES)} scenes)")
    for s in engine.SCENES:
        print(f"  {s['key']:8s} {s['start']:5.2f}-{s['start'] + s['dur']:5.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
