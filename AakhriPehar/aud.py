"""Shared sound kit for Parts 3 on: voice timeline plus code-made sounds. Each epNN/audio.py uses it."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent/"ep02"))
import audio_kit as K
from audio_kit import np, SR, filt, whisper, wavfile, rng
from lines import L
class Mix:
    def __init__(s, ep):
        s.R = pathlib.Path(__file__).parent/f"ep{ep}"; K.R = s.R; s.who = {n: w for n, w, _ in L[ep]}
        s.v = {n: whisper(K.load(n)) if w == "x" else K.load(n) for n, w, _ in L[ep]}; s.T = {}; s.t = .12; s.fx = []
    def mark(s, k, wait=0.): s.T[k] = round(s.t, 3); s.t += wait
    def say(s, n, gap=.2, g=1.): s.T[n] = round(s.t, 3); s.fx.append((s.v[n]*g, s.t)); s.t += len(s.v[n])/SR; s.T[n+"e"] = round(s.t, 3); s.t += gap
    def add(s, x, at, g=1.): s.fx.append((x*g, at))
    def done(s, drone, crickets=None, beat=None, tempo=.85):
        """drone: [(time, level)...]; crickets until this time; beat = (from, to) heartbeat that speeds up"""
        s.T["end"] = round(s.t, 3); N = int(s.t*SR); mix = np.zeros(N); tt = np.arange(N)/SR
        dr = sum(np.sin(2*np.pi*f*tt+2*np.sin(2*np.pi*.13*tt+f)) for f in (55, 58.3, 82.6, 110.8))/4
        mix += dr*np.interp(tt, *zip(*drone))
        if crickets:
            c = np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*31*tt) > .1)*(np.sin(2*np.pi*1.7*tt) > -.2)+.6*np.sin(2*np.pi*3700*tt)*(np.sin(2*np.pi*27*tt+1) > .2)*(np.sin(2*np.pi*1.1*tt+2) > 0)
            mix += filt(c, "bandpass", [3000, 6000])*(tt < crickets)*.022
        if beat:
            h, g = beat[0], tempo
            while h < beat[1]: s.add(thump(46, 14), h, .42); s.add(thump(42, 16), h+.18, .3); h += g; g = max(.5, g*.96)
        for x, at in s.fx: i = int(at*SR); n = min(len(x), N-i); mix[i:i+n] += x[:n]
        mix = np.tanh(mix*1.15); mix *= .93/np.abs(mix).max(); f = int(.02*SR); mix[-f:] *= np.linspace(1, 0, f)
        wavfile.write(s.R/"mix.wav", SR, (mix*32767).astype(np.int16)); json.dump(s.T, open(s.R/"timing.json", "w"), indent=1); print(s.R.name, s.T["end"], {k: round(x, 1) for k, x in s.T.items()})
def env(n, k): return np.exp(-np.arange(n)/SR*k)
def noise(d, kind, f): return filt(rng.standard_normal(int(d*SR)), kind, f)
def thump(f, k, n=.5): q = np.arange(int(n*SR))/SR; return np.sin(2*np.pi*(f*q+3*(1-np.exp(-q*30))))*np.exp(-q*k)
def boom(): return thump(38, 3.2, 1.6)
def sting():
    """Scrape of close high notes: the jump."""
    q = np.arange(int(1.3*SR))/SR; x = sum(np.sign(np.sin(2*np.pi*f*q*(1+.012*np.sin(2*np.pi*6*q)))) for f in (932, 988, 1047, 1397))/4
    return filt(x, "bandpass", [700, 5000])*np.exp(-q*2.6)*np.clip(q/.015, 0, 1)
def step_(g=1.): x = noise(.12, "bandpass", [120, 900]); return (x*env(len(x), 40)*.8+thump(70, 26, .12)[:len(x)]*.7)*g
def crunch():
    out = np.zeros(int(.26*SR))
    for _ in range(7): i = int(rng.uniform(0, .17)*SR); x = noise(.05, "bandpass", [600, 5200])*env(int(.05*SR), rng.uniform(70, 140)); out[i:i+len(x)] += x*rng.uniform(.5, 1.1)
    return out
def drip(): q = np.arange(int(.2*SR))/SR; return np.sin(2*np.pi*(900*q+1500*q*q))*np.exp(-q*26)
def breath(d, per=1.6):
    b = noise(d, "bandpass", [350, 1500]); q = np.arange(len(b))/SR
    return b*(np.clip(np.sin(2*np.pi*q/per), 0, 1)**1.5+.5*np.clip(-np.sin(2*np.pi*q/per), 0, 1)**2)
def bones(n=6):
    out = np.zeros(int(.7*SR))
    for k in range(n): i = int(k*.1*SR+rng.uniform(0, .03)*SR); x = noise(.03, "bandpass", [700, 4000]); out[i:i+len(x)] += x*env(len(x), 160)
    return out
def drag(d): x = noise(d, "bandpass", [200, 2200]); return x*np.sin(np.linspace(0, np.pi, len(x)))**.6*(.6+.4*np.sin(2*np.pi*5*np.arange(len(x))/SR))
def fire(d):
    x = noise(d, "bandpass", [80, 900])*.35
    for _ in range(int(d*14)): i = int(rng.uniform(0, d-.05)*SR); y = noise(.03, "highpass", 1500)*env(int(.03*SR), 150); x[i:i+len(y)] += y*rng.uniform(.3, 1.3)
    return x
def far(x):
    """A voice from inside the fire: thin, with echo."""
    y = filt(x, "bandpass", [350, 3200]); o = np.zeros(len(y)+int(.6*SR))
    for d, g in ((0, 1), (.13, .5), (.27, .3), (.42, .16)): i = int(d*SR); o[i:i+len(y)] += y*g
    return o/np.abs(o).max()*.85
