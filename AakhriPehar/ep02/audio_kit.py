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

