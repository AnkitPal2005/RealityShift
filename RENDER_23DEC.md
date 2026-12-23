# Task: render the 23 Dec 2026 Shorts (do it all, do not ask questions)

You are the agent rendering these Shorts. Everything is ready: scripts, scenes, voices and the
correct cut times. Your only job is to run the steps below and report the results. Do not ask the
user anything; if something fails, follow "If something fails" and keep going.

## Do NOT change anything
- Do not edit any script, scene, narration, setting or voice file (`SanatanKatha/kathas/*.py`,
  `RealityShift/shorts/*.py`, `core/`, `*.mp3`). The user has approved them as they are.
- Do not shorten, speed up or trim any Short. Some come out longer than 60 s. That is approved.
  `make.py` prints `[LENGTH LOCK] FAILED ... Do NOT upload` and exits with code 1 for them:
  **ignore that line and that exit code.** It is not an error.
- Do not commit or push anything.

## Steps
1. From the repo root, install once (Python 3.14, ffmpeg and ffprobe on PATH):
   ```
   python -m venv .venv
   .venv\Scripts\activate          (macOS/Linux: source .venv/bin/activate)
   pip install -r requirements.txt
   ```
   The first run downloads the Whisper "small" model (~460 MB) into `.cache/whisper`. That is expected.
2. From the repo root, run:
   ```
   python render_23dec.py
   ```
   It does every Short by itself: copies its voice from `SanatanKatha/voice_inbox/` (mapping in
   `SanatanKatha/voice_inbox/MAPPING.md`), splits it into scene clips, re-cuts the 4 Shorts with
   known bad cuts using `fixcut.py`, renders, and checks the mp4. Two Shorts render at a time;
   each takes about 7-20 minutes depending on the machine. Let it run to the end, even if it takes hours.
   Logs: `render_logs/<short>.log`.
3. When it finishes it prints `=== REPORT ===`. Give the user that report, and for every Short
   marked OK, the title, description and tags from its upload kit
   (`<project>/output/shorts/<short>_short_upload.md`).

## If something fails
- A Short marked `RENDER FAILED` or `VOICE SPLIT FAILED`: read the end of its log in `render_logs/`.
  If it is a missing package or ffmpeg problem, fix the environment (never the Short) and re-run only it:
  `python render_23dec.py <short>`.
- A Short that renders but whose log shows a Python error inside the Short's own code: do not
  fix the code. Report it to the user with the error lines.
- `NO VOICE`: the voice file is missing from `SanatanKatha/voice_inbox/`. Report it and go on.

## Output
Videos: `RealityShift/output/shorts/` (RS) and `SanatanKatha/output/shorts/` (DR), as
`<short>_short.mp4`, with `<short>_short_thumb.png` and `<short>_short_upload.md` next to each.
