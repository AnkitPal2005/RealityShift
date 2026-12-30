import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from aud import *
M = Mix("06"); T = M.T
M.say("01", .2); M.mark("B"); M.say("02", .3); M.mark("C"); M.say("03", .3); M.mark("D"); M.say("04", .4); M.mark("E"); M.say("05", .7); M.mark("F"); M.say("06", .5)
M.mark("G"); M.say("07", .7); M.mark("H", .75); M.say("08", .35); M.mark("I", .95)
M.add(thump(48, 7, .8), 0, .5); M.add(drag(1.5), T["B"]+.5, .35)
for i in range(6): M.add(step_(), T["C"]+.25+.62*i, .7) if T["C"]+.25+.62*i < T["D"] else None
T["s1"] = T["04"]+.15; T["s2"] = T["04"]+(T["04e"]-T["04"])*.34
M.add(step_(), T["s1"], 1.); M.add(step_(), T["s2"], 1.)
for i in range(3): M.add(step_(.7-.18*i), T["F"]+.15+.4*i, .8)
M.add(breath(T["07e"]-T["F"]-1.4, 1.5), T["F"]+1.4, .2)
M.add(boom(), T["H"], .8); M.add(sting(), T["H"], .5); M.add(breath(2.2), T["H"]+.6, .14); M.add(drag(.95), T["I"], .5); M.add(boom(), T["I"], .7)
M.done([(0, .1), (T["C"], .15), (T["E"], .2), (T["05e"], .1), (T["F"], .06), (T["G"], .1), (T["07e"], .06), (T["07e"]+.05, 0), (T["H"]-.01, 0), (T["H"], .3), (M.t, .28)], T["B"], (T["C"], T["07e"]))
