# Brain Blitz - Drawing Standard (user, 21 Dec 2026)

This is the same quality bar as the Divya Rahasya new art standard
(`../../.agents/skills/divya-short-studio/references/new_art_standard.md`), rewritten for puzzle Shorts. The Brain
Blitz rules in `../../AGENTS.md` #16 and #20 still apply: English only, a new game or world every Short, motion from
t = 0, equations in the middle eye-zone at y = 950-1150, and a 0.5 s ego hook at frame 0.

## The BB kit
- `core/shade.py` has the shading brushes: `form()`, `orb()`, `box()`, `tube()`, `soft()`, `line()`, `lighter()` / `darker()`.
  Every object is shaded with these: a gradient fill, a soft highlight, a soft shadow and a dark edge. Never use a
  flat single-colour fill.
- `core/lanes.py` is the BODMAS lanes engine. `core/spot_diff.py` is the spot-the-difference engine.
  `core/beats.py` + `core/phonk.py` handle music.

## Rules
1. **A new world every Short.** Each world has its own painted background (sky or room, 3 depth layers, a floor
   down to the bottom edge) and its own objects. Reusing an old scene with new numbers is a fail
   (user: "same video ho gyi").
2. **Shaded objects.** Cars, players, animals and props are built from `form` / `orb` / `tube` with light and shadow.
   Characters show emotion: wide eyes on a trap, a grin on a win.
3. **Motion from frame 0.** Something moves in every frame. No frozen 4 s countdown.
4. **Camera.** Use a slow zoom or pan, and a punch-in close-up on the answer reveal.
5. **Readable text.** English, big, with a stroke. Put equations at y = 950-1150, never at the bottom where the
   Shorts UI covers them. No emoji glyphs (they render as □).
6. **Spot-the-difference.** Both pictures are identical except for the planned differences. Count them in code.
   The answer frame circles exactly those differences.

## Before you say "done"
Run `python games/<name>.py --preview` (where the module supports it), or render and pull a frame strip:
```
ffmpeg -i output/<name>/<file>.mp4 -vf "fps=1/2,scale=216:384,tile=8x2" -frames:v 1 strip.png
```
Open it and check every tile:
- Does every frame move?
- Is the text inside the safe zone?
- Are there exactly the planned differences?
- Is this world new compared with the last 5 games?

Paste the raw `ls -la --time-style=+%H:%M:%S` output of the module and the image. Never report a check you did not run.
