import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from aud import *
M = Mix("03"); T = M.T
for i in range(5): M.add(step_(), .1+.62*i, .75)
M.say("01", .25); M.mark("B"); M.say("02", .25); M.mark("C"); M.say("03", .3); M.mark("D"); M.say("04", .35)
M.mark("E", .1); M.mark("drop"); M.say("05", .3); M.mark("F"); M.say("06", .35); M.mark("G"); M.say("07", .8); M.mark("H", .75); M.say("08", .7)
for i in range(7): M.add(step_(.8), T["B"]+.2+.4*i, .5)
for i in range(6): M.add(noise(.05, "bandpass", [300, 1500])*env(int(.05*SR), 60), T["C"]+.2+.4*i, .35)
M.add(bones(5), T["D"]+1.4, .3); M.add(drip(), T["drop"]+.45, .55); M.add(drip(), T["F"]+1.0, .4)
M.add(boom(), T["H"], .8); M.add(sting(), T["H"], .5); M.add(bones(), T["H"]+.05, .8); M.add(breath(3), T["H"]+.7, .12)
M.done([(0, .1), (T["C"], .12), (T["D"], .16), (T["E"], .2), (T["G"], .26), (T["07e"], .28), (T["07e"]+.05, 0), (T["H"]-.01, 0), (T["H"], .3), (M.t, .26)], T["E"], (T["E"]+.6, T["07e"]))
