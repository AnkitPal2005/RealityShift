"""Brain Blitz lanes_11 - "WHICH TRAIN REACHES 16 KM STATION?" (Sun 27 Dec 2026)."""
import os
import sys

_GAMES = os.path.dirname(os.path.abspath(__file__))
if _GAMES not in sys.path:
    sys.path.insert(0, _GAMES)

import lanes_08 as base  # noqa: E402
import lanes as ln  # noqa: E402

base.base.NAME = "lanes_11_en"
base.base.OUT = os.path.join(ln.BASE, "output", base.base.NAME)
os.makedirs(base.base.OUT, exist_ok=True)
base.base.BEAT_NO = 16
base.base.STYLE = "house"
base.TARGET = 16
base.WIN_IDX = 2
base.base.TRAINS[:] = [
    dict(q="2 + 6 x 2", ans=14, tag="14 KM!", col=(1.00, 0.56, 0.12), reveal=10.4,
         key=[(4.5, 0.0), (7.4, 0.55), (10.0, 0.82), (10.4, 0.82)]),
    dict(q="20 - 4 x 2", ans=12, tag="12 KM", col=(0.62, 0.38, 0.92), reveal=9.4,
         key=[(4.5, 0.0), (8.8, 0.72), (9.4, 0.72)]),
    dict(q="4 + 6 x 2", ans=16, tag="STATION!", col=(0.16, 0.78, 0.44), reveal=12.0,
         key=[(4.5, 0.0), (7.5, 0.40), (10.0, 0.72), (12.0, 1.00), (12.5, 1.00)]),
    dict(q="14 - 3 x 4", ans=2, tag="2 KM!", col=(0.18, 0.58, 0.96), reveal=6.5,
         key=[(4.5, 0.0), (6.0, 0.12), (6.5, 0.12)]),
]

if __name__ == "__main__":
    base.base.main()
    with open(os.path.join(base.base.OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE:\nWhich Train Reaches 16 KM Station? BODMAS Trap! #shorts\n\n"
            "DESCRIPTION:\nRemember BODMAS / PEMDAS — multiply before adding or subtracting!\n\n"
            "1) 2 + 6 x 2\n2) 20 - 4 x 2\n3) 4 + 6 x 2\n4) 14 - 3 x 4\n\n"
            "Comment 1, 2, 3, or 4!\n#Shorts #BrainBlitz #MathPuzzle #BODMAS\n\n"
            "TAGS:\nbodmas puzzle, pemdas math puzzle, which train wins, math riddle shorts, brain blitz, math trap, iq test shorts, math quiz\n"
        )
