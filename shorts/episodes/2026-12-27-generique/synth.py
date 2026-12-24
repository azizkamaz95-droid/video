import numpy as np, json
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 48000
T = json.load(open("timing.json")); FL = T["flips"]; E = T["end"]; DUR = T["D"]
N = int(DUR * sr); t = np.arange(N) / sr
rng = np.random.RandomState(13); out = np.zeros(N)
def lp(x,f,o=2): b,a=butter(o,f/(sr/2),"low"); return lfilter(b,a,x)
def hp(x,f,o=2): b,a=butter(o,f/(sr/2),"high"); return lfilter(b,a,x)
def bp(x,f1,f2,o=2): b,a=butter(o,[f1/(sr/2),f2/(sr/2)],"band"); return lfilter(b,a,x)
def add(x,t0,g=1.0):
    n0=int(t0*sr); 
    if n0>=N: return
    seg=x[:max(0,N-n0)]; out[n0:n0+len(seg)]+=g*seg
# 1) sub-basse sourde qui gonfle + nappe dissonante (seconde mineure + triton) : l'angoisse
sw = np.clip(t/E,0,1)**1.5
sub = np.sin(2*np.pi*36*t)+0.6*np.sin(2*np.pi*36.7*t)+0.5*np.sin(2*np.pi*54*t)
clus = sum(np.sin(2*np.pi*f*t+rng.rand()*6) for f in (110,116.5,164.8,233.1,246.9))   # La, Si♭, Mi, Si♭, Si : cluster
clus = lp(clus,1400)*(0.6+0.4*np.sin(2*np.pi*0.35*t))
tail = np.where(t<E,1,np.exp(-(t-E)*0.55))
out += (0.22*sub+0.07*clus)*sw*tail
# 2) souffle / voix fantomatique : bruit filtré qui monte et descend
br = bp(rng.randn(N),300,900)*(0.5+0.5*np.sin(2*np.pi*0.18*t+1))
out += 0.10*br*sw*tail
# 3) battements de cœur qui s'accélèrent avec les pages
def thump(t0,g):
    L=int(.22*sr); tt=np.arange(L)/sr
    s=np.sin(2*np.pi*np.cumsum(62*np.exp(-tt*9)+38)/sr)*np.exp(-tt*16)
    add(s,t0,g)
tt0=0.15; per=1.05
while tt0<E:
    g=0.55+0.5*tt0/E
    thump(tt0,g); thump(tt0+0.17*per,g*.7)
    tt0+=per; per=max(.34,per*.88)
# 4) papier : froissement à chaque page, plus aigu quand ça accélère
for i,f in enumerate(FL):
    L=int(0.2*sr); tt=np.arange(L)/sr
    n=hp(lp(rng.randn(L),7000),1200)*np.sin(np.pi*np.clip(tt/.2,0,1))**1.3
    add(n,f,0.10+0.16*i/len(FL))
# 5) riser inversé métallique (grincement) vers le logo
x=rng.randn(N); y=np.zeros(N); a=np.clip(0.01+0.45*(t/E)**3,0.01,0.55)
for i in range(1,N): y[i]=y[i-1]+a[i]*(x[i]-y[i-1])
out += 0.45*hp(y,300)*np.where(t<E+0.1,(t/(E+0.1))**2.2,np.exp(-(t-E-0.1)*7))
vib = np.sin(2*np.pi*(2200+900*(t/E)**2*np.sin(2*np.pi*3*t))*t)*(t/E)**3*np.where(t<E,1,0)*0.025
out += vib
# 6) impact du logo : coup grave + « braaam » dissonant + écho
def boom(t0,amp,tl=2.8):
    L=int(tl*sr); tt=np.arange(L)/sr
    f=34+110*np.exp(-tt*10)
    s=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*1.8)
    s+=0.5*hp(lp(rng.randn(L),3500),150)*np.exp(-tt*18)
    br=sum(2*((fq*tt)%1)-1 for fq in (55,58.3,82.4,110,116.5))
    s+=0.12*lp(br,700)*np.exp(-tt*1.4)*np.clip(tt/.02,0,1)
    add(s,t0,amp)
boom(E+0.15,1.0)
n0=int((E+.2)*sr); L=N-n0; tt=np.arange(L)/sr
out[n0:]+=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*0.9) for f in (1760,1865,2637,2794))*0.012
# réverbération longue (caverne)
for d_,g_ in ((0.11,.38),(0.23,.3),(0.37,.24),(0.53,.18)):
    k=int(d_*sr); out[k:]+=g_*out[:-k].copy()*0.5
out*=np.clip((DUR-t)/0.7,0,1)*np.clip(t/0.15,0,1)
out=out/np.max(np.abs(out))*0.9
wavfile.write("assets/audio/sfx.wav",sr,(out*32767).astype(np.int16)); print("score ok",DUR)
