"""Brain Blitz lanes_09 - "WHICH TRAIN REACHES 12 KM STATION?" (Fri 25 Dec 2026)."""
import os
import sys

_GAMES = os.path.dirname(os.path.abspath(__file__))
if _GAMES not in sys.path:
    sys.path.insert(0, _GAMES)

import lanes_08 as base  # noqa: E402
import lanes as ln  # noqa: E402

base.base.NAME = "lanes_09_en"
base.base.OUT = os.path.join(ln.BASE, "output", base.base.NAME)
os.makedirs(base.base.OUT, exist_ok=True)
base.base.BEAT_NO = 14
base.base.STYLE = "dnb"
base.TARGET = 12
base.WIN_IDX = 3
base.base.TRAINS[:] = [
    dict(q="3 + 3 x 2", ans=9, tag="9 KM!", col=(1.00, 0.56, 0.12), reveal=9.8,
         key=[(4.5, 0.0), (7.4, 0.50), (9.4, 0.72), (9.8, 0.72)]),
    dict(q="4 + 2 x 2", ans=8, tag="8 KM!", col=(0.62, 0.38, 0.92), reveal=9.2,
         key=[(4.5, 0.0), (8.8, 0.65), (9.2, 0.65)]),
    dict(q="15 - 3 x 3", ans=6, tag="6 KM", col=(0.18, 0.58, 0.96), reveal=8.2,
         key=[(4.5, 0.0), (7.8, 0.45), (8.2, 0.45)]),
    dict(q="2 + 5 x 2", ans=12, tag="STATION!", col=(0.16, 0.78, 0.44), reveal=12.0,
         key=[(4.5, 0.0), (7.5, 0.40), (10.0, 0.72), (12.0, 1.00), (12.5, 1.00)]),
]

if __name__ == "__main__":
    base.base.main()
    with open(os.path.join(base.base.OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE:\nWhich Train Reaches 12 KM Station? BODMAS Trap! #shorts\n\n"
            "DESCRIPTION:\nRemember BODMAS / PEMDAS — multiply before adding or subtracting!\n\n"
            "1) 3 + 3 x 2\n2) 4 + 2 x 2\n3) 15 - 3 x 3\n4) 2 + 5 x 2\n\n"
            "Comment 1, 2, 3, or 4!\n#Shorts #BrainBlitz #MathPuzzle #BODMAS\n\n"
            "TAGS:\nbodmas puzzle, pemdas math puzzle, which train wins, math riddle shorts, brain blitz, math trap, iq test shorts, math quiz\n"
        )
