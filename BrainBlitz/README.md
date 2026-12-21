# Brain Blitz - puzzle Shorts (global, English only)

Rules: `../../AGENTS.md` #16 and #20 (English only, new game/world every Short, motion from t=0,
equations in the middle eye-zone y=950-1150).

**Drawing standard (user, 21 Dec 2026):** read `DRAWING_STANDARD.md` before making any game - shaded objects
with `core/shade.py`, a new painted world every Short, motion from frame 0, and the checks to run before "done".

| Folder | What lives there |
|---|---|
| `core/` | Shared engine only: `lanes.py` (BODMAS lanes engine), `spot_diff.py` (spot-the-difference engine), `beats.py` + `phonk.py` (music) |
| `games/` | One module per puzzle Short. New Short = new file here (e.g. `lanes_07.py`), never an old one with new numbers |
| `tools/` | One-time helpers (`setup_pipeline.py` makes the SFX in `assets/audio/`) |
| `assets/` | `audio/`, `images/` (logo), `realistic/` |
| `output/<name>/` | Renders (git-ignored) |

Run from this folder:

```
python games/lanes_06.py              # full render -> output/<name>/
python games/lanes_06.py --preview    # stills only (where the module supports it)
```

Each game adds `games/` and `core/` to `sys.path` itself, so `import lanes`, `import spot_diff`,
`import maze_01` all work. The growth advisor (`python growth.py ... bb`) scans every file in `games/`.
