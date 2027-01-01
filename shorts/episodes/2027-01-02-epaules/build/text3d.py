from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np
def make3d(text='2027',size=300,depth=46,path='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
    f=ImageFont.truetype(path,size); CW,CH=1080,560
    mask=Image.new('L',(CW,CH),0); ImageDraw.Draw(mask).text((CW//2-depth//2,CH//2-depth//2),text,font=f,fill=255,anchor='mm')
    out=Image.new('RGBA',(CW,CH),(0,0,0,0))
    # glow
    glow=mask.filter(ImageFilter.GaussianBlur(28)); g=Image.new('RGBA',(CW,CH),(255,150,20,0)); g.putalpha(glow.point(lambda v:int(v*0.55)))
    # extrusion toward bottom-right, dark orange -> deep brown
    for i in range(depth,0,-1):
        k=i/depth; col=(int(150-90*k),int(60-40*k),int(5),255)
        lay=Image.new('RGBA',(CW,CH),col); m=ImageChops.offset(mask,i,i); 
        out.paste(lay,(0,0),m)
    # black outline of extrusion silhouette
    sil=Image.new('L',(CW,CH),0)
    for i in range(0,depth+1,3): sil=ImageChops.lighter(sil,ImageChops.offset(mask,i,i))
    edge=sil.filter(ImageFilter.MaxFilter(13))
    ol=Image.new('RGBA',(CW,CH),(0,0,0,255)); res=Image.new('RGBA',(CW,CH),(0,0,0,0)); res.paste(ol,(0,0),edge); res.alpha_composite(out)
    # front face gradient
    a=np.zeros((CH,CW,3),np.uint8); ys=np.linspace(0,1,CH)[:,None]
    top=np.array([255,236,90]); bot=np.array([245,110,10])
    a[:]=(top*(1-ys)[...,None]+bot*ys[...,None]).astype(np.uint8)
    face=Image.fromarray(a).convert('RGBA'); face.putalpha(mask)
    # inner bevel: darker rim via eroded mask
    er=mask.filter(ImageFilter.MinFilter(15)); rim=ImageChops.subtract(mask,er).filter(ImageFilter.GaussianBlur(2))
    rimL=Image.new('RGBA',(CW,CH),(190,70,0,255)); rimL.putalpha(rim.point(lambda v:int(v*0.8)))
    face.alpha_composite(rimL)
    # glossy highlight on upper half
    hl=Image.new('L',(CW,CH),0); ImageDraw.Draw(hl).rectangle((0,CH//2-size//2-10,CW,CH//2-size//2+size*0.34),fill=110)
    hl=ImageChops.multiply(hl,er); hi=Image.new('RGBA',(CW,CH),(255,255,255,255)); hi.putalpha(hl); face.alpha_composite(hi)
    res.alpha_composite(face)
    final=Image.new('RGBA',(CW,CH),(0,0,0,0)); final.alpha_composite(g); final.alpha_composite(res)
    return final
if __name__=='__main__':
    im=make3d(); im.save('build/2027_3d.png'); bg=Image.new('RGB',im.size,(15,17,21)); bg.paste(im,(0,0),im); bg.save('/tmp/ep2/3d.png')
