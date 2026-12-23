"""Brain Blitz lanes_10 - "WHICH TRAIN REACHES 24 KM STATION?" (Sat 26 Dec 2026)."""
import os
import sys

_GAMES = os.path.dirname(os.path.abspath(__file__))
if _GAMES not in sys.path:
    sys.path.insert(0, _GAMES)

import lanes_08 as base  # noqa: E402
import lanes as ln  # noqa: E402

base.base.NAME = "lanes_10_en"
base.base.OUT = os.path.join(ln.BASE, "output", base.base.NAME)
os.makedirs(base.base.OUT, exist_ok=True)
base.base.BEAT_NO = 15
base.base.STYLE = "marimba"
base.TARGET = 24
base.WIN_IDX = 0
base.base.TRAINS[:] = [
    dict(q="6 + 9 x 2", ans=24, tag="STATION!", col=(0.16, 0.78, 0.44), reveal=12.0,
         key=[(4.5, 0.0), (7.5, 0.40), (10.0, 0.72), (12.0, 1.00), (12.5, 1.00)]),
    dict(q="2 + 5 x 4", ans=22, tag="22 KM!", col=(1.00, 0.56, 0.12), reveal=10.6,
         key=[(4.5, 0.0), (7.4, 0.55), (10.2, 0.88), (10.6, 0.88)]),
    dict(q="3 + 5 x 4", ans=23, tag="23 KM!", col=(0.62, 0.38, 0.92), reveal=11.0,
         key=[(4.5, 0.0), (8.8, 0.75), (10.6, 0.92), (11.0, 0.92)]),
    dict(q="20 - 4 x 3", ans=8, tag="8 KM!", col=(0.18, 0.58, 0.96), reveal=7.2,
         key=[(4.5, 0.0), (6.8, 0.30), (7.2, 0.30)]),
]

if __name__ == "__main__":
    base.base.main()
    with open(os.path.join(base.base.OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE:\nWhich Train Reaches 24 KM Station? BODMAS Trap! #shorts\n\n"
            "DESCRIPTION:\nRemember BODMAS / PEMDAS — multiply before adding or subtracting!\n\n"
            "1) 6 + 9 x 2\n2) 2 + 5 x 4\n3) 3 + 5 x 4\n4) 20 - 4 x 3\n\n"
            "Comment 1, 2, 3, or 4!\n#Shorts #BrainBlitz #MathPuzzle #BODMAS\n\n"
            "TAGS:\nbodmas puzzle, pemdas math puzzle, which train wins, math riddle shorts, brain blitz, math trap, iq test shorts, math quiz\n"
        )
