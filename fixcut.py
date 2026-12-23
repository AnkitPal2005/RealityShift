"""Re-cut a Short's KikiVoice narration at known line breaks, when --kiki-split puts a cut in the wrong place.

KikiVoice sometimes runs two lines together with no pause, and the splitter then cuts mid-line (one clip holds
two lines, the next is nearly empty). Give the correct break times and this rewrites the scene clips + word
timings, snapping each cut to the longest pause within 0.45 s.

Usage (from the repo root, after copying the voice to output/work/<short>/files/narrator.mp3):
    python fixcut.py <RealityShift|SanatanKatha> <short>              # cut times from voice_inbox/MAPPING.md
    python fixcut.py <RealityShift|SanatanKatha> <short> 7.0 15.5 ... # cut times given here (lines - 1 of them)
Then render as usual:  cd <project> && python make.py <short> --engine files
"""
import importlib
import json
import os
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
MAPPING = ROOT / "SanatanKatha" / "voice_inbox" / "MAPPING.md"


def cuts_from_mapping(name):
    for line in MAPPING.read_text(encoding="utf-8").splitlines():
        if line.startswith(f"- {name}:") and "cuts (s):" in line:
            return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", line.split("cuts (s):", 1)[1])]
    raise SystemExit(f"no cut times for {name} in {MAPPING} - give them on the command line")


def snap(e, t):
    """Midpoint of the longest quiet run within 0.45 s of t (10 ms frames); quietest frame if there is none."""
    c = int(t * 100)
    lo, hi = max(0, c - 45), min(len(e), c + 45)
    q = e[lo:hi] < 0.04
    best, best_len, i = None, 0, 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]:
                j += 1
            mid = lo + (i + j) // 2
            if j - i > best_len or (j - i == best_len and abs(mid - c) < abs(best - c)):
                best, best_len = mid, j - i
            i = j
        else:
            i += 1
    if best is None:
        best = lo + int(np.argmin(e[lo:hi]))
    return best, best_len * 10


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3 or sys.argv[1] not in ("RealityShift", "SanatanKatha"):
        raise SystemExit(__doc__)
    proj, name = ROOT / sys.argv[1], sys.argv[2].removesuffix(".py")
    want = [float(x) for x in sys.argv[3:]] or cuts_from_mapping(name)
    sys.path.insert(0, str(proj))
    os.chdir(proj)
    from core import engine, voice_kit
    pkg = "shorts" if (proj / "shorts").is_dir() else "kathas"
    story = importlib.import_module(f"{pkg}.{name}")
    rows = voice_kit.lines_of(story)
    if len(want) != len(rows) - 1:
        raise SystemExit(f"{name} has {len(rows)} lines, so it needs {len(rows) - 1} cut times (got {len(want)})")
    audio, _ = voice_kit.load_parts(voice_kit.folder(name), "narrator")
    hop = int(0.01 * engine.SR)
    e = np.abs(audio[:len(audio) // hop * hop]).reshape(-1, hop).max(axis=1)
    e = e / (e.max() + 1e-9)
    cuts = []
    for t in want:
        frame, pause_ms = snap(e, t)
        cuts.append(frame * hop)
        print(f"cut {t:6.2f}s -> {frame / 100:6.2f}s (pause {pause_ms} ms)")
    work = engine.WORK_DIR / name / "files"
    bounds = [0] + cuts + [len(audio)]
    for (si, li, _, text), a0, a1 in zip(rows, bounds, bounds[1:]):
        out = work / f"scene_{si + 1:02d}_l{li:02d}.wav"
        clip = audio[a0:a1]
        engine.write_wav(out, clip)
        out.with_suffix(".json").write_text(json.dumps(voice_kit.word_starts(clip, text)), encoding="utf-8")
        print(f"   {out.name} {(a1 - a0) / engine.SR:5.2f}s  {text[:50]}")
    print(f"\nNext: cd {sys.argv[1]} && python make.py {name} --engine files")


if __name__ == "__main__":
    main()
