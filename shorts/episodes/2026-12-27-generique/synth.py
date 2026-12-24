import numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 48000
N = int(4.5 * sr)
t = np.arange(N) / sr
rng = np.random.RandomState(7)
out = np.zeros(N)


def lp(x, f, o=2):
    b, a = butter(o, f / (sr / 2), "low"); return lfilter(b, a, x)


def hp(x, f, o=2):
    b, a = butter(o, f / (sr / 2), "high"); return lfilter(b, a, x)


def env(tt, a, d):
    return np.clip(tt / a, 0, 1) * np.exp(-np.maximum(tt - a, 0) / d)


sw = np.clip(t / 4.3, 0, 1) ** 1.6
drone = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((55, 0), (55.3, 1), (82.4, 2), (110, 3)))
pad = lp(sum(2 * ((f * t + p) % 1) - 1 for f, p in ((110, 0), (130.8, .2), (164.8, .5), (220, .7))), 900)
out += (0.16 * drone + 0.10 * pad) * sw
x = rng.randn(N)
y = np.zeros(N); a = np.clip(0.01 + 0.5 * (t / 4.3) ** 2.5, 0.01, 0.6)
for i in range(1, N):
    y[i] = y[i - 1] + a[i] * (x[i] - y[i - 1])
out += 0.5 * hp(y, 200) * (t / 4.5) ** 2.0
# bruits de pages
for ft, fd in [(0.6, 0.8), (1.24, 0.672), (1.778, 0.564), (2.229, 0.474), (2.609, 0.398), (2.927, 0.335), (3.195, 0.281), (3.42, 0.236), (3.608, 0.198), (3.767, 0.167), (3.9, 0.14), (4.012, 0.12), (4.108, 0.12), (4.204, 0.12)]:
    n0 = int(ft * sr); L_ = int((fd + .15) * sr)
    tt = np.arange(L_) / sr
    s = hp(lp(rng.randn(L_), 5200), 700) * np.sin(np.pi * np.clip(tt / (fd + .1), 0, 1)) ** 1.4
    out[n0:n0 + L_] += 0.5 * s[:max(0, min(L_, N - n0))]


def boom(t0, amp, tail=1.4):
    n0 = int(t0 * sr); L_ = int(tail * sr); tt = np.arange(L_) / sr
    f = 40 + 90 * np.exp(-tt * 12)
    s = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 3.2)
    s += 0.5 * hp(lp(rng.randn(L_), 3000), 200) * np.exp(-tt * 22)
    out[n0:n0 + L_] += amp * s[:max(0, min(L_, N - n0))]


boom(0.6, .5)
# réverbération simple
for d_, g_ in ((0.09, .35), (0.17, .25), (0.29, .18)):
    k = int(d_ * sr); out[k:] += g_ * out[:-k].copy() * 0.5
out *= np.clip((4.5 - t) / 0.15, 0, 1)
out = out / np.max(np.abs(out)) * 0.9
wavfile.write("assets/audio/sfx.wav", sr, (out * 32767).astype(np.int16))
print("score ok")
