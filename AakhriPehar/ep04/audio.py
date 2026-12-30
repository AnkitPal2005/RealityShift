import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from aud import *
M = Mix("04"); T = M.T
M.mark("A0", .35); M.say("01", .3); M.mark("B"); M.say("02", .25); M.mark("C"); M.say("03", .35); M.mark("D"); M.say("04", .25); M.mark("E"); M.say("05", .3)
M.mark("F"); M.say("06", .15); M.mark("stop", .35); M.say("07", .35); M.mark("G"); M.say("08", .25); M.mark("H", .75); M.say("09", .7)
h = .05
while h < T["stop"]-.25: M.add(crunch(), h, .55 if h < 2 or T["D"] < h else .3); h += .52+.09*(int(h*7) % 3)
turn = T["08"]+.9; T["turn"] = turn
M.add(bones(), turn, .8); M.add(bones(), turn+.6, .8)
M.add(boom(), T["H"], .8); M.add(sting(), T["H"], .5); M.add(breath(3), T["H"]+.6, .12)
M.done([(0, .1), (T["D"], .14), (T["F"], .2), (T["stop"], .2), (T["stop"]+.05, 0), (T["07e"], 0), (T["G"]+.4, .2), (T["H"]-.12, .28), (T["H"]-.1, 0), (T["H"]-.01, 0), (T["H"], .3), (M.t, .26)], T["C"], (T["stop"]+.3, T["H"]-.2))
