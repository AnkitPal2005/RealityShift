import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from aud import *
M = Mix("05"); T = M.T
M.say("01", .2); M.mark("B"); M.say("02", .25); M.mark("C"); M.say("03", .35); M.mark("D"); M.say("04", .4); M.mark("E"); M.say("05", .25); M.mark("F"); M.say("06", .3)
M.mark("G"); M.say("07", .4); M.mark("H"); M.say("08", .55); M.mark("I", .7); M.say("09", .3); M.mark("J", 1.15)
M.add(thump(48, 7, .8), 0, .5); M.add(boom(), T["D"]+.9, .5); M.add(thump(44, 5, 1), T["E"], .5); M.add(breath(T["G"]-T["F"], 2), T["F"], .1)
M.add(boom(), T["I"], .8); M.add(sting(), T["I"], .5); M.add(bones(), T["I"]+.05, .6); M.add(drag(1.1), T["J"], .45); M.add(boom(), T["J"]+.1, .6)
M.done([(0, .1), (T["C"], .14), (T["D"], .18), (T["E"], .16), (T["G"], .24), (T["08e"], .2), (T["08e"]+.05, 0), (T["I"]-.01, 0), (T["I"], .3), (M.t, .28)], T["C"], (T["C"], T["08e"]), 1.)
