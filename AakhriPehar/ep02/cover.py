import cairo
from scenes import *
s = frame(T["end"]-.6); c = cairo.Context(s)
pc.label(c, 540, 1420, ["DADI KI", "AAKHRI RAAT"], 1, red=("AAKHRI RAAT",), size=104); pc.label(c, 540, 1580, ["PART 2"], 1, red=(), size=110)
s.write_to_png(str(R/"cover_part2.png"))
