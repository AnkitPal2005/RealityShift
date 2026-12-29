import cairo
from draw import *
s = frame(T["end"]-.6); c = cairo.Context(s)
pc.label(c, 540, 330, ["DADI KI", "AAKHRI RAAT"], 1, red=("AAKHRI RAAT",), size=104); pc.label(c, 540, 1500, ["PART 1"], 1, red=(), size=110)
s.write_to_png(str(R/"cover_part1.png"))
