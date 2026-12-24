import numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 48000
N = int(11.2 * sr)
t = np.arange(N) / sr
rng = np.random.RandomState(7)
out = np.zeros(N)


def lp(x, f, o=2):
    b, a = butter(o, f / (sr / 2), "low"); return lfilter(b, a, x)


def hp(x, f, o=2):
    b, a = butter(o, f / (sr / 2), "high"); return lfilter(b, a, x)


def env(tt, a, d):
    return np.clip(tt / a, 0, 1) * np.exp(-np.maximum(tt - a, 0) / d)


# drone + nappe d'accords (la mineur), qui gonfle jusqu'à l'impact final
sw = np.clip(t / 8.6, 0, 1) ** 1.8
drone = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((55, 0), (55.3, 1), (82.4, 2), (110, 3)))
pad = sum(2 * ((f * t + p) % 1) - 1 for f, p in ((110, 0), (130.8, .2), (164.8, .5), (220, .7), (220.6, .9)))
pad = lp(pad, 900)
out += (0.16 * drone + 0.10 * pad) * sw
# riser : bruit filtré qui monte
x = rng.randn(N)
y = np.zeros(N); a = np.clip(0.01 + 0.5 * (t / 5.2) ** 2.5, 0.01, 0.6); a[t > 5.2] = 0.6
for i in range(1, N):
    y[i] = y[i - 1] + a[i] * (x[i] - y[i - 1])
out += 0.55 * hp(y, 200) * np.where(t < 5.25, (t / 5.25) ** 2.0, np.exp(-(t - 5.25) * 8))
# bruits de pages
for ft, fd in ((0.9, .85), (1.85, .65), (2.5, .5), (3.0, .4), (3.4, .34), (3.75, .3), (4.05, .26), (4.3, .26)):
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


for tb, am in ((5.3, .9), (6.4, .8), (7.5, .8), (8.6, 1.0), (9.3, .6)):
    boom(tb, am)
# scintillement final
n0 = int(8.6 * sr); L_ = N - n0; tt = np.arange(L_) / sr
sh = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 1.3) for f in (880, 1320, 1760, 2640)) * 0.05
out[n0:] += sh
# réverbération simple
for d_, g_ in ((0.09, .35), (0.17, .25), (0.29, .18)):
    k = int(d_ * sr); out[k:] += g_ * out[:-k].copy() * 0.5
out *= np.clip((11.2 - t) / 0.6, 0, 1)
out = out / np.max(np.abs(out)) * 0.9
wavfile.write("assets/audio/sfx.wav", sr, (out * 32767).astype(np.int16))
print("score ok")
