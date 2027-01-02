import subprocess, numpy as np, cv2
from PIL import Image, ImageDraw
# loops
def frames(path,w,h,fps=30):
    p=subprocess.run(['ffmpeg','-v','error','-i',path,'-an','-vf',f'fps={fps},scale={w}:{h}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,h,w,3)
for name,f in ():
    F=frames('assets/clips-src/'+f,880,495); G=F[:,::8,::8].astype(np.float32).mean(3); best=None
    for a in range(0,int(2.6*30)):
        for L in range(int(3.3*30),int(5.2*30)):
            b=a+L
            if b+1>=len(G): break
            d=np.abs(G[a]-G[b]).mean()+0.5*np.abs(G[a+1]-G[b+1]).mean()
            if best is None or d<best[0]: best=(d,a,L)
    d,a,L=best; print(name,'diff %.2f start %.2f len %.2f'%(d,a/30,L/30)); np.save(f'build/{name}.npy',F[a:a+L])
# medallions from schema
bgr=cv2.imread('assets/pose/schema.png'); white=cv2.dilate(((bgr.min(2)>225)).astype(np.uint8)*255,np.ones((7,7),np.uint8))
bgr=cv2.inpaint(bgr,white,4,cv2.INPAINT_TELEA)
hsv=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV); h=hsv[...,0].astype(int)*2; s=hsv[...,1]; v=hsv[...,2]; m={'bas':(s>175)&(v>90)&(h>=8)&(h<=26),'milieu':(s>170)&(v>90)&(h>26)&(h<=60),'haut':(s>90)&(v>90)&(h>=190)&(h<=230)}
allm=m['bas']|m['milieu']|m['haut']; ys,xs=np.where(allm); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); print('bbox',x0,x1,y0,y1)
cx,cy,r=470,640,480
rgb=cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)
for k in m:
    b=rgb.copy(); b[allm&~m[k]]=(120,120,126)
    c=Image.fromarray(b).crop((cx-r,cy-r,cx+r,cy+r)).resize((400,400),Image.LANCZOS)
    mk=Image.new('L',(400,400),0); ImageDraw.Draw(mk).ellipse((0,0,399,399),fill=255)
    out=Image.new('RGBA',(400,400),(0,0,0,0)); out.paste(c,(0,0),mk); ImageDraw.Draw(out).ellipse((3,3,396,396),outline=(255,255,255,255),width=8); out.save(f'build/medal_{k}.png')
s2=Image.new('RGB',(1230,410),(15,17,21))
for i,k in enumerate(['bas','milieu','haut']):
    mm=Image.open(f'build/medal_{k}.png'); s2.paste(mm,(10+410*i,5),mm)
s2.save('/tmp/p3/med.png')
