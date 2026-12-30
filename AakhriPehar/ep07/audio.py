import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from aud import *
M = Mix("07"); T = M.T; M.v["06"] = far(M.v["06"])
M.say("01", .25); M.mark("B"); M.say("02", .3); M.mark("C"); M.say("03", .15); M.mark("D"); M.say("04", .5); M.mark("E"); M.say("05", .15); M.mark("F"); M.say("06", .1)
M.mark("G"); M.say("07", .5); M.mark("H"); M.say("08", .7); M.mark("I", .55); M.say("09", .35); M.mark("J", 1.0)
M.mark("K"); M.say("10", .3); M.mark("L"); M.say("11", .3); M.mark("M", .5); M.mark("tie"); M.say("12", .55); M.mark("N", .4); M.say("13", .9)
M.mark("O"); M.say("14", .35); M.mark("Q", .8); M.say("15", .4); M.mark("Z", 2.1)
M.add(sting(), 0, .22); M.add(boom(), 0, .6); M.add(fire(T["08e"]-T["B"]), T["B"], .3); M.add(boom(), T["F"], .8); M.add(thump(44, 5, 1), T["G"], .5)
M.add(boom(), T["I"], .6); M.add(bones(), T["J"]-.15, .7); M.add(sting(), T["J"], .6); M.add(boom(), T["J"], .9)
M.add(fire(T["L"]-T["K"]), T["K"], .3); M.add(drag(1.2), T["K"]+.3, .3); M.add(thump(48, 7, .8), T["L"], .6); M.add(boom(), T["N"]-.5, .7)
def chidiya(f): q = np.arange(int(.16*SR))/SR; return np.sin(2*np.pi*(f*q+2600*q*q))*np.sin(np.pi*q/.16)**2
for i in range(11): M.add(chidiya(2500+350*(i*7 % 4)), T["N"]+.3+.42*i+.1*(i % 3), .07)
M.add(boom(), T["Q"], .8); M.add(bones(4), T["Q"]+.05, .4); M.add(thump(44, 5, 1), T["Z"], .7)
M.done([(0, .14), (T["B"], .1), (T["D"], .08), (T["E"], .12), (T["F"], .28), (T["H"], .24), (T["08e"], .26), (T["08e"]+.05, 0), (T["I"]-.01, 0), (T["I"], .16), (T["J"], .32), (T["K"], .24), (T["M"], .3), (T["N"]-.5, .3), (T["N"]-.45, 0), (T["O"], 0), (T["O"]+.5, .1), (T["Q"]-.3, .16), (T["Q"]-.25, 0), (T["Q"]-.01, 0), (T["Q"], .28), (M.t, .1)], None, (T["K"], T["N"]-.6))
