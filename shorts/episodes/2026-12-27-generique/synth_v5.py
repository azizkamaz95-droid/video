import numpy as np, json
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 48000; DUR = 9.6
N = int(DUR * sr); t = np.arange(N) / sr
rng = np.random.RandomState(7); out = np.zeros(N)
def lp(x,f,o=2): b,a=butter(o,f/(sr/2),"low"); return lfilter(b,a,x)
def hp(x,f,o=2): b,a=butter(o,f/(sr/2),"high"); return lfilter(b,a,x)
cuts = json.load(open("cuts.json"))
# drone + nappe qui gonflent jusqu'au logo
sw = np.clip(t/6.2,0,1)**1.7
drone = sum(np.sin(2*np.pi*f*t+p) for f,p in ((55,0),(55.3,1),(82.4,2),(110,3)))
pad = lp(sum(2*((f*t+p)%1)-1 for f,p in ((110,0),(130.8,.2),(164.8,.5),(220,.7))),900)
out += (0.16*drone+0.10*pad)*sw*np.where(t<6.2,1,np.exp(-(t-6.2)*.25))
# riser
x = rng.randn(N); y = np.zeros(N); a = np.clip(0.01+0.5*(t/6.0)**2.5,0.01,0.6)
for i in range(1,N): y[i]=y[i-1]+a[i]*(x[i]-y[i-1])
out += 0.5*hp(y,200)*np.where(t<6.1,(t/6.1)**2.0,np.exp(-(t-6.1)*6))
# petit « chuintement » à chaque coupe
for i,c in enumerate(cuts):
    n0=int(c*sr); L=int(0.12*sr); tt=np.arange(L)/sr
    s_=hp(lp(rng.randn(L),6000),900)*np.sin(np.pi*np.clip(tt/0.12,0,1))
    amp=0.05+0.13*i/len(cuts)
    out[n0:n0+L]+=amp*s_[:max(0,min(L,N-n0))]
def boom(t0,amp,tail=2.2):
    n0=int(t0*sr); L=int(tail*sr); tt=np.arange(L)/sr
    f=38+95*np.exp(-tt*12)
    s_=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*2.2)
    s_+=0.5*hp(lp(rng.randn(L),3000),200)*np.exp(-tt*20)
    out[n0:n0+L]+=amp*s_[:max(0,min(L,N-n0))]
boom(6.15,1.0); boom(7.0,.35)
n0=int(6.2*sr); L=N-n0; tt=np.arange(L)/sr
out[n0:]+=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*1.1) for f in (880,1320,1760,2640))*0.05
for d_,g_ in ((0.09,.35),(0.17,.25),(0.29,.18)):
    k=int(d_*sr); out[k:]+=g_*out[:-k].copy()*0.5
out*=np.clip((DUR-t)/0.6,0,1)
out=out/np.max(np.abs(out))*0.9
wavfile.write("assets/audio/sfx.wav",sr,(out*32767).astype(np.int16)); print("score ok")
