from PIL import Image, ImageDraw
import numpy as np, cv2
bgr=cv2.imread('assets/pose/af97fb48.png')
white=((bgr.min(2)>225)).astype(np.uint8)*255
white=cv2.dilate(white,np.ones((5,5),np.uint8))
bgr=cv2.inpaint(bgr,white,4,cv2.INPAINT_TELEA)
hsv=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV); h=hsv[...,0].astype(int)*2; s=hsv[...,1]; v=hsv[...,2]
col=(s>110)&(v>60)
m={'avant':col&(h>=8)&(h<=28),'milieu':col&(h>28)&(h<=60),'arriere':col&(h>=190)&(h<=230)}
allm=m['avant']|m['milieu']|m['arriere']
ys,xs=np.where(allm); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
cx,cy=(x0+x1)//2,(y0+y1)//2; r=int(max(x1-x0,y1-y0)*0.62)
rgb=cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)
for k in m:
    b=rgb.copy(); other=allm&~m[k]; b[other]=(120,120,126)
    c=Image.fromarray(b).crop((cx-r,cy-r,cx+r,cy+r)).resize((400,400),Image.LANCZOS)
    mask=Image.new('L',(400,400),0); ImageDraw.Draw(mask).ellipse((0,0,399,399),fill=255)
    out=Image.new('RGBA',(400,400),(0,0,0,0)); out.paste(c,(0,0),mask)
    ImageDraw.Draw(out).ellipse((3,3,396,396),outline=(255,255,255,255),width=8)
    out.save(f'build/medal_{k}.png')
s=Image.new('RGB',(1230,410),(15,17,21))
for i,k in enumerate(['avant','milieu','arriere']):
    mm=Image.open(f'build/medal_{k}.png');s.paste(mm,(10+410*i,5),mm)
s.save('/tmp/ep2/med.png')
