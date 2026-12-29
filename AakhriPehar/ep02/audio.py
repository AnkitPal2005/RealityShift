import json
from audio_kit import *
v = {f"{i:02d}": load(f"{i:02d}") for i in range(1, 11)}; v["10"] = whisper(v["10"])
q = np.arange(len(v["07"]))/SR; v["07"] = v["07"]*(1-.35*(.5+.5*np.sin(2*np.pi*7.5*q)))      # Maa trembles
d = {k: len(x)/SR for k, x in v.items()}; T = {}; t = .12
def say(k, gap):
    global t
    T[k] = t; t += d[k]+gap
say("01", .15); T["B"] = t; T["B2"] = t+d["02"]*.5; say("02", .15); T["C"] = t; say("03", .3); T["D"] = t; say("04", .15)
T["E"] = t; say("05", .35); T["pull"] = t; t += .85; say("06", .3); T["F"] = t; say("07", .5); T["G"] = t; T["hand"] = t+.35; t += .9
say("08", .2); T["H"] = t; say("09", .55); T["I"] = t; t += .5; say("10", .15); T["end"] = t
N = int(t*SR); mix = np.zeros(N); tt = np.arange(N)/SR
def add(x, at, g=1.): i = int(at*SR); n = min(len(x), N-i); mix[i:i+n] += x[:n]*g
def env(n, k): return np.exp(-np.arange(n)/SR*k)
def noise(s, kind, f): return filt(rng.standard_normal(int(s*SR)), kind, f)
def thump(f, k, n=.5): q = np.arange(int(n*SR))/SR; return np.sin(2*np.pi*(f*q+3*(1-np.exp(-q*30))))*np.exp(-q*k)
for k in v: add(v[k], T[k])
c = np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*31*tt) > .1)*(np.sin(2*np.pi*1.7*tt) > -.2)+.6*np.sin(2*np.pi*3700*tt)*(np.sin(2*np.pi*27*tt+1) > .2)*(np.sin(2*np.pi*1.1*tt+2) > 0)
mix += filt(c, "bandpass", [3000, 6000])*(tt < T["E"])*.022
dr = sum(np.sin(2*np.pi*f*tt+2*np.sin(2*np.pi*.13*tt+f)) for f in (55, 58.3, 82.6, 110.8))/4
mix += dr*np.interp(tt, [0, T["D"], T["E"], T["pull"]-.3, T["pull"]-.25, T["pull"], T["pull"]+.05, T["F"], T["G"], T["G"]+.05, T["H"], T["I"], T["I"]+.05, T["end"]], [.1, .13, .2, .22, 0, 0, .2, .16, .2, 0, 0, .12, .24, .3])
add(thump(48, 7, .8), 0, .5); add(thump(44, 5, 1), T["C"]+.4, .5)
s = noise(.55, "bandpass", [900, 8000]); add(s*np.sin(np.linspace(0, np.pi, len(s)))**.7*np.linspace(1, .3, len(s)), T["pull"], .5); add(thump(55, 5, 1), T["pull"]+.12, .6)
add(noise(.05, "bandpass", [1500, 5000]), T["F"]+.1, .25)                                              # kundi
for i in range(9): x = noise(.05, "bandpass", [400, 2500]); add(x*env(len(x), 60), T["F"]+.5+i*.17+.05*(i % 2), .28)   # something climbing
h, g = T["pull"]+1, .85
while h < T["end"]-.4:
    if not T["hand"]-.2 < h < T["hand"]+.8: add(thump(46, 14), h, .42); add(thump(42, 16), h+.18, .3)
    h += g; g = max(.5, g*.96)
b = noise(T["end"]-T["I"], "bandpass", [350, 1500]); q = np.arange(len(b))/SR; add(b*np.clip(np.sin(2*np.pi*q/1.6), 0, 1)**1.5, T["I"], .12)
add(thump(38, 3.2, 1.6), T["I"], .7)
mix = np.tanh(mix*1.15); mix *= .93/np.abs(mix).max(); f = int(.02*SR); mix[-f:] *= np.linspace(1, 0, f)
wavfile.write(R/"mix.wav", SR, (mix*32767).astype(np.int16)); json.dump(T, open(R/"timing.json", "w"), indent=1); print({k: round(x, 2) for k, x in T.items()})
