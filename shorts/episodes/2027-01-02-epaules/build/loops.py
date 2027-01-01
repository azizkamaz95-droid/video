import subprocess, numpy as np, json, sys
A='assets/clips-src/'
def frames(path, w, h, fps=30):
    p=subprocess.run(['ffmpeg','-v','error','-i',path,'-an','-vf',f'fps={fps},scale={w}:{h}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,h,w,3)
def best_loop(F, lo=3.2, hi=4.9, amax=3.0):
    G=F[:,::8,::8].astype(np.float32).mean(3); best=None
    for a in range(0,int(amax*30)):
        for L in range(int(lo*30),int(hi*30)):
            b=a+L
            if b+1>=len(G): break
            d=np.abs(G[a]-G[b]).mean()+0.5*np.abs(G[a+1]-G[b+1]).mean()
            if best is None or d<best[0]: best=(d,a,L)
    return best
if __name__=='__main__':
    for name,(f,w,h) in {'pike':('pompe-piquee.mp4',720,1280),'lat':('lateral-v3-16x9.mp4',1080,608),'oiseau':('oiseau-v2.mp4',720,1280)}.items():
        F=frames(A+f,w,h); d,a,L=best_loop(F)
        print(name,len(F),'diff %.2f start %.2f len %.2f'%(d,a/30,L/30))
        np.save(f'build/{name}.npy',F[a:a+L])
