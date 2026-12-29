"""Trim the voice lines, lay them on a timeline, add synthesised sound. Writes mix.wav and timing.json."""
import json, pathlib, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, stft, istft
from scipy.io import wavfile
R = pathlib.Path(__file__).parent; SR = 44100
rng = np.random.default_rng(7)

def load(n):
    f = next(R.joinpath("voice").glob(n + ".*"))
    b = subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    x = np.frombuffer(b, np.float32).astype(float)
    h = SR // 100; e = np.array([np.abs(x[i:i+h]).max() for i in range(0, len(x), h)]); on = e > .012
    i = np.flatnonzero(on); a, z = max(i[0]-3, 0), min(i[-1]+10, len(e)); keep = []; q = 0
    for k in range(a, z):                      # long pauses shrink to 0.26 s
        q = 0 if on[k] else q + 1
        if q <= 26: keep.append(x[k*h:(k+1)*h])
    y = np.concatenate(keep); return y / np.abs(y).max() * .8

def filt(x, kind, f): return sosfilt(butter(3, f, kind, fs=SR, output="sos"), x)
def whisper(x):
    _, _, Z = stft(x, SR, nperseg=1024); m = np.abs(Z)
    k = np.ones(9)/9; m = np.apply_along_axis(lambda c: np.convolve(c, k, "same"), 0, m)
    _, y = istft(m*np.exp(2j*np.pi*rng.random(m.shape)), SR, nperseg=1024)
    y = filt(y, "highpass", 350)[:len(x)]; y = np.pad(y, (0, len(x)-len(y)))
    y = y/np.abs(y).max()*.85 + x*.22
    return y/np.abs(y).max()*.85

v = {k: load(k) for k in ("01","02","03","04","05","06","07","08")}; v["08"] = whisper(v["08"])
d = {k: len(x)/SR for k, x in v.items()}
T = {}; t = .12
T["01"] = t; t += d["01"] + .15; T["B"] = t
T["02"] = t; t += d["02"] + .1; T["B2"] = t
T["03"] = t; t += d["03"] + .25; T["C"] = t
T["04"] = t; t += d["04"] + .15; T["D"] = t
T["snap"] = t + 1.1; T["05"] = t = T["snap"] + .55; t += d["05"] + .2; T["E"] = t
T["06"] = t + .25; t = T["06"] + d["06"] + .2; T["F"] = t
T["07"] = t; T["slide"] = t + .35; t += d["07"]
T["turn"] = t + 1.15; T["08"] = T["turn"] + .55; t = T["08"] + d["08"] + .15; T["end"] = t
N = int(t*SR); mix = np.zeros(N); tt = np.arange(N)/SR
def add(x, at, g=1.):
    i = int(at*SR); n = min(len(x), N-i); mix[i:i+n] += x[:n]*g
def env(n, dec): return np.exp(-np.arange(n)/SR*dec)
for k in v: add(v[k], T[k], 1.0)
# crickets, stop dead at E
c = np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*31*tt) > .1)*(np.sin(2*np.pi*1.7*tt) > -.2)
c += .6*np.sin(2*np.pi*3700*tt)*(np.sin(2*np.pi*27*tt+1) > .2)*(np.sin(2*np.pi*1.1*tt+2) > 0)
c = filt(c, "bandpass", [3000, 6000]); g = np.where(tt < T["E"], 1., 0.); g[(tt > T["snap"]) & (tt < T["snap"]+.5)] = 0
mix += c*g*.022
# low drone; silent just before the turn
dr = sum(np.sin(2*np.pi*f*tt + 2*np.sin(2*np.pi*.13*tt+f)) for f in (55, 58.3, 82.6, 110.8))/4
g = np.interp(tt, [0,1,T["D"],T["D"]+.1,T["snap"],T["E"],T["F"],T["turn"]-1,T["turn"]-.95,T["turn"],T["turn"]+.02,T["end"]], [.1,.1,.12,.0,.0,.1,.22,.26,0,0,.3,.24])
mix += dr*g
# breathing, one cycle per 2 s, in step with the sheet
n = filt(rng.standard_normal(N), "bandpass", [350, 1500]); ph = (tt-T["E"])/2.0
b = np.where((tt > T["E"]) & (tt < T["turn"]-1), np.clip(np.sin(2*np.pi*ph), 0, 1)**1.5 + .55*np.clip(-np.sin(2*np.pi*ph), 0, 1)**2, 0)
mix += n*b*.075
def thump(f, dec, n=.5):
    q = np.arange(int(n*SR))/SR; return np.sin(2*np.pi*(f*q + 18*(1-np.exp(-q*30))/6))*np.exp(-q*dec)
add(thump(48, 7, .8), 0, .5)
# thread creak then snap
q = int(.9*SR); cr = filt(rng.standard_normal(q), "bandpass", [900, 2600])*(np.sin(2*np.pi*np.cumsum(np.linspace(9, 34, q))/SR) > .85)
add(cr, T["snap"]-.92, .16)
s = int(.12*SR); add(filt(rng.standard_normal(s), "highpass", 1200)*env(s, 70), T["snap"], .9); add(thump(150, 28, .2), T["snap"], .55)
# heartbeat
h = T["E"]+.3; gap = 1.0
while h < T["turn"]-1.05: add(thump(46, 14), h, .42); add(thump(42, 16), h+.2, .3); h += gap; gap = max(.55, gap*.94)
# cloth slide
s = int(1.1*SR); add(filt(rng.standard_normal(s), "bandpass", [1500, 7000])*np.sin(np.linspace(0, np.pi, s))**2, T["slide"], .09)
# neck: bone clicks then low hit
for o in (0, .05, .09, .16): s = int(.03*SR); add(filt(rng.standard_normal(s), "bandpass", [700, 4000])*env(s, 160), T["turn"]+o, 1.1)
add(thump(38, 3.2, 1.6), T["turn"], .75)
mix = np.tanh(mix*1.15); mix = mix/np.abs(mix).max()*.93; f = int(.02*SR); mix[-f:] *= np.linspace(1, 0, f)
wavfile.write(R/"mix.wav", SR, (mix*32767).astype(np.int16)); json.dump(T, open(R/"timing.json", "w"), indent=1)
print({k: round(x, 2) for k, x in T.items()})
