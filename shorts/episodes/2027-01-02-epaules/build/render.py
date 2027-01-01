import sys; sys.path.insert(0,'build')
import json, subprocess, numpy as np, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
CX=500
BG=(15,17,21); OR=(237,116,23); YE=(249,173,1); BL=(77,163,255); WH=(255,255,255)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(s): return ImageFont.truetype(FB,s)
OFF=0.1
DUR=96.76
P='assets/pose/'
def fit(name,mode='cover',zoom=1.0,dy=0):
    im=Image.open(P+name).convert('RGB'); w,h=im.size
    s=max(W/w,H/h)*zoom; im=im.resize((int(w*s),int(h*s)),Image.LANCZOS); return im
imgs={k:fit(v) for k,v in dict(acc='9b6476da.png',sch='af97fb48.png',car='5d0ef26f.png',ech='fbd92807.png',fin='c85a9a34.png').items()}
# fade bottom of fin
fin=imgs['fin']; arr=np.array(fin).astype(float); hh=arr.shape[0]
g=np.ones(hh); g[int(hh*0.62):]=np.linspace(1,0,hh-int(hh*0.62)); arr=arr*g[:,None,None]+np.array(BG)*(1-g[:,None,None]); imgs['fin']=Image.fromarray(arr.astype(np.uint8))
loops={k:np.load(f'build/{k}.npy') for k in ['pike','lat','oiseau']}
medal={k:Image.open(f'build/medal_{k}.png').resize((230,230),Image.LANCZOS) for k in ['avant','milieu','arriere']}
words=json.load(open('source/t.json'))['words']
# subtitles
conv={'2027,':'deux mille vingt-sept,','3':'trois','12':'douze','30':'trente','2':'deux','1:':'un:','2:':'deux:','3:':'trois:','kalibody.com.':'CaliBodi point com.','t-shirts.':'t-shirts.'}
ws=[(conv.get(w['word'],w['word']),w['start'],w['end']) for w in words]
# manual fix: "2 à 3 fois" stays words; "exercice 1:" etc.
subs=[];cur=[]
for i,(t,s,e) in enumerate(ws):
    cur.append((t,s,e))
    end=t[-1] in '.?!,:' or len(cur)>=5
    if end and (len(cur)>=2 or t[-1] in '.?!'):
        subs.append(cur);cur=[]
if cur: subs.append(cur)
subs=[(' '.join(x[0] for x in g),g[0][1],g[-1][2]+0.15) for g in subs]
def ease_out(x): x=min(max(x,0),1); return 1-(1-x)**3
def back(x):
    x=min(max(x,0),1); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def text_c(d,xy,t,font,fill,stroke=0,sf=(0,0,0),anchor='mm'):
    d.text(xy,t,font=font,fill=fill,stroke_width=stroke,stroke_fill=sf,anchor=anchor)
def pill(d,cx,cy,t,font,fill,tc=(15,17,21),padx=40,pady=22):
    bb=d.textbbox((0,0),t,font=font); w=bb[2]-bb[0]+2*padx; h=bb[3]-bb[1]+2*pady
    d.rounded_rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),radius=h//2,fill=fill); d.text((cx,cy),t,font=font,fill=tc,anchor='mm')
def stampimg(canvas,t,cx,cy,text,font,fill,t0,shake=True):
    # text stamp: scale 2.4->1 in .18s
    if t<t0: return
    k=(t-t0)/0.18; sc=2.4-1.4*min(k,1) if k<1 else 1+0.04*max(0,1-(t-t0-0.18)/0.25)
    lay=Image.new('RGBA',(1000,420),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.text((500,210),text,font=font,fill=(0,0,0,255),stroke_width=22,stroke_fill=(0,0,0,255),anchor='mm')
    d.text((500,210),text,font=font,fill=fill,anchor='mm')
    lay=lay.resize((int(1000*sc),int(420*sc)),Image.LANCZOS)
    dx=dy=0
    if shake and 0.18<t-t0<0.5: dx=int(14*math.sin((t-t0)*90)*(1-(t-t0-0.18)/0.32)); dy=int(10*math.cos((t-t0)*70)*(1-(t-t0-0.18)/0.32))
    canvas.paste(lay,(cx-lay.width//2+dx,cy-lay.height//2+dy),lay)
from text3d import make3d
SP3=make3d('2027',size=330,depth=50)
def stamp3d(canvas,t,cx,cy,t0):
    if t<t0: return
    k=t-t0; sc=2.6-1.6*min(k/0.2,1) if k<0.2 else 1+0.05*max(0,1-(k-0.2)/0.3)
    ang=-5+ (10*(1-min(k/0.5,1))) + 1.5*math.sin(k*2.2)
    im=SP3.rotate(ang,resample=Image.BICUBIC,expand=False)
    im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    dx=dy=0
    if 0.2<k<0.6: f=1-(k-0.2)/0.4; dx=int(16*math.sin(k*95)*f); dy=int(12*math.cos(k*80)*f)
    fl=YE
    if 0.2<k<0.3:
        pass
    y=cy+int(6*math.sin(k*2.5))
    canvas.paste(im,(cx-im.width//2+dx,y-im.height//2+dy),im)
def darken(im,a):
    return Image.blend(im,Image.new('RGB',im.size,BG),a)
def bgimg(key,t,t0,t1,z0=1.0,z1=1.06,dark=0):
    im=imgs[key]; k=(t-t0)/(t1-t0); k=min(max(k,0),1); z=z0+(z1-z0)*k
    w,h=im.size; cw,ch=int(W/z),int(H/z)
    x=(w-cw)//2; y=(h-ch)//2 if key!='fin' else 0
    if key=='fin': y=int((h-ch)*0.0)
    c=im.crop((x,y,x+cw,y+ch)).resize((W,H),Image.BILINEAR)
    return darken(c,dark) if dark else c
def clip_frame(name,t):
    L=loops[name]; return Image.fromarray(L[int(t*FPS)%len(L)])
def chip(d,cx,cy,t,col,font,tc=(15,17,21)):
    pill(d,cx,cy,t,font,col,tc)
def exercise(c,d,t,t0,t1,num,title,col,muscle,announce,label2,extra,loopname,pos,sizes):
    lt=t-t0
    clip=clip_frame(loopname,lt)
    if loopname!='lat':
        clip=clip.crop((0,420,720,1120)).resize((650,632),Image.LANCZOS); pos=(175,490)
    # soft edge mask
    cw,chh=clip.size
    mask=Image.new('L',clip.size,255); md=ImageDraw.Draw(mask)
    bw=40 if loopname=='lat' else 60
    for i in range(bw):
        a=int(255*i/bw); md.rectangle((i,i,cw-1-i,chh-1-i),outline=a)
    c.paste(clip,pos,mask)
    # title
    k=back((lt)/0.35)
    bx=70; by=340
    d.rounded_rectangle((bx,by-55,bx+130,by+55),radius=28,fill=col)
    text_c(d,(bx+65,by+2),num,F(84),(15,17,21))
    text_c(d,(bx+165,by+2),title[0],F(56 if len(title)<2 else 54),WH,stroke=4,anchor='lm')
    if len(title)>1: text_c(d,(bx+165,by+70),title[1],F(52),col,stroke=3,anchor='lm')
    # medallion
    m=medal[muscle]; sc=back((lt-0.2)/0.4)
    if lt>0.2:
        mm=m.resize((max(1,int(170*sc)),)*2,Image.LANCZOS); c.paste(mm,(875-mm.width//2,385-mm.height//2),mm)
        text_c(d,(875,485),{'avant':'AVANT','milieu':'MILIEU','arriere':'ARRIÈRE'}[muscle],F(38),col,stroke=3,anchor='mm')
    if t>=announce:
        a=ease_out((t-announce)/0.3)
        pill(d,CX,1170,'12 RÉP. × 3 SÉRIES',F(48),col,padx=30,pady=18) if not any(a<=t<b for a,b,_ in extra) else None
        pill(d,CX,1235,label2,F(38),(40,44,52),tc=WH,padx=28,pady=14)
    if extra:
        for (ta,tb,txt) in extra:
            if ta<=t<tb: pill(d,CX,1170,txt,F(42),WH,padx=30,pady=16); 
def draw(t):
    tt=t
    cover= t<0
    if cover: t=1.5
    c=None
    if t<3.3:
        c=bgimg('acc',t,0,3.3,1.0,1.04)
    elif t<7.8:
        c=bgimg('acc',t,3.3,7.8,1.04,1.1)
    elif t<14.3: c=bgimg('car',t,7.8,14.3,1.0,1.07)
    elif t<21.1: c=bgimg('sch',t,14.3,21.1,1.0,1.0)
    elif t<26.0: c=bgimg('ech',t,21.1,26.0,1.0,1.05)
    elif t<41.8: c=Image.new('RGB',(W,H),(5,8,6))
    elif t<57.1: c=Image.new('RGB',(W,H),(2,6,6))
    elif t<68.6: c=Image.new('RGB',(W,H),(4,6,5))
    elif t<76.8: c=bgimg('car',t,68.6,76.8,1.08,1.0,dark=0.55)
    elif t<81.9: c=bgimg('fin',t,76.8,81.9,1.0,1.06)
    elif t<94.1: c=bgimg('fin',t,81.9,94.1,1.0,1.0,dark=0.6)
    else: c=Image.new('RGB',(W,H),BG)
    d=ImageDraw.Draw(c)
    fnt=F(60)
    if t<3.3:
        text_c(d,(CX,310),'ÉPAULES LARGES',F(78),WH,stroke=6)
        if cover: stampimg(c,9,CX,430,'2027',F(330),YE,0) if False else None
        st=0.3 if not cover else -5
        stamp3d(c,t if not cover else 9,CX,560,st if not cover else 0)
        if t>=2.9 and not cover: pass
    elif t<7.8:
        for (ta,txt,col) in [(3.5,'3 EXERCICES',OR),(4.7,'CHEZ TOI',YE),(6.1,'PRESQUE SANS MATÉRIEL',BL)]:
            if t>=ta:
                s=back((t-ta)/0.3); 
                y=310+{3.5:0,4.7:125,6.1:250}[ta]
                pill(d,CX,y,txt,F(int(66*max(s,0.05))),col,padx=46,pady=24)
    elif t<14.3:
        if t>=8.0: pill(d,CX,310,'LES ÉPAULES = LA CARRURE',F(56),YE,padx=40)
        for (ta,txt) in [(10.0,'HAUT DU CORPS PLUS LARGE'),(11.5,'TAILLE PLUS FINE'),(12.6,'T-SHIRTS QUI TOMBENT BIEN')]:
            if t>=ta: pill(d,CX,1010+{10.0:0,11.5:95,12.6:190}[ta],txt,F(46),(40,44,52),tc=WH,padx=34,pady=18)
    elif t<21.1:
        if t>=14.3: pill(d,CX,310,'3 PARTIES',F(58),WH,padx=40)
        for ta,(x,y,txt,col,tip) in {15.9:(185,835,'AVANT',OR,(95,902)),16.8:(700,535,'MILIEU',YE,(711,604)),17.5:(830,800,'ARRIÈRE',BL,(1036,863))}.items():
            if t>=ta:
                s_=back((t-ta)/0.3); pill(d,x,y,txt,F(int(50*max(s_,0.05))),col,padx=24,pady=18)
        if t>=18.5:
            pill(d,CX,1180,'LE MILIEU = LA LARGEUR',F(52),YE,padx=40)
    elif t<26.0:
        pill(d,CX,310,'ÉCHAUFFEMENT',F(66),OR,padx=46)
        if t>=22.7: pill(d,CX,1130,'30 SECONDES · CERCLES DE BRAS',F(50),WH,padx=36)
        if t>=24.4: pill(d,CX,1215,'DANS LES 2 SENS',F(46),(40,44,52),tc=WH,padx=34,pady=18)
    elif t<41.8:
        exercise(c,d,t,26.0,41.8,'1',('POMPE PIQUÉE',),OR,'avant',29.8,'30 s DE REPOS ENTRE LES SÉRIES',[(39.4,41.8,'TROP DUR ? DESCENDS MOINS BAS')],'pike',(180,230),None)
    elif t<57.1:
        exercise(c,d,t,41.8,57.1,'2',('ÉLÉVATIONS','LATÉRALES'),YE,'milieu',46.7,'30 s DE REPOS',[(50.2,52.0,'1 BOUTEILLE D\'EAU PLEINE PAR MAIN')],'lat',(0,500),None)
    elif t<68.6:
        exercise(c,d,t,57.1,68.6,'3',('L\'OISEAU',),BL,'arriere',60.5,'30 s DE REPOS',[(64.0,66.0,'DOS DROIT · BRAS COMME DES AILES')],'oiseau',(180,230),None)
    elif t<76.8:
        if 68.6<=t<72.2:
            pill(d,CX,700,'LE SECRET ?',F(76),YE,padx=50,pady=30)
            if t>=69.6: pill(d,CX,880,'VA LENTEMENT',F(66),WH,padx=44,pady=26)
            if t>=70.6: pill(d,CX,1040,'SURTOUT À LA DESCENTE',F(52),(40,44,52),tc=WH,padx=40,pady=22)
        else:
            pill(d,CX,560,'2 À 3 FOIS PAR SEMAINE',F(60),YE,padx=44,pady=28)
            if t>=74.7: pill(d,CX,780,'MAL À L\'ÉPAULE ? ARRÊTE-TOI',F(50),(230,60,50),tc=WH,padx=40,pady=24)
    elif t<81.9:
        if t>=77.0: pill(d,CX,310,'3 EXERCICES RÉUSSIS PROPREMENT',F(44),YE,padx=36)
        if t>=79.1: pill(d,CX,1760,'= TU AS VRAIMENT DE LA FORCE',F(54),WH,stroke if False else (0),padx=40) if False else pill(d,CX,1180,'= TU AS VRAIMENT DE LA FORCE',F(46),WH,padx=36)
    elif t<94.1:
        for ta,txt,sub,col,y in [(82.5,'PROGRAMME','le programme complet',YE,520),(86.1,'FACILE','version plus dure',OR,790),(90.0,'DIFFICILE','programme adapté',BL,1060)]:
            if t>=ta:
                s=back((t-ta)/0.35); 
                w_=int(860*max(s,0.02)); h_=int(230*max(s,0.02))
                d.rounded_rectangle((CX-w_//2,y-h_//2,CX+w_//2,y+h_//2),radius=40,fill=col)
                if s>0.8:
                    text_c(d,(CX,y-30),txt,F(96),(15,17,21)); text_c(d,(CX,y+62),sub,F(44),(15,17,21))
        if t>=82.0: pill(d,CX,330,'ÉCRIS EN COMMENTAIRE',F(56),WH,padx=44)
    else:
        text_c(d,(CX,600),'ABONNE-TOI',F(110),YE,stroke=8)
        if t>=94.9: text_c(d,(CX,830),'CaliBodi',F(150),WH,stroke=8)
        if t>=95.5: text_c(d,(CX,1000),'calibodi.com',F(80),OR,stroke=5)
    # subtitles
    if not cover:
        for s,a,b in subs:
            if a<=t<b:
                lines=[s]
                if len(s)>22:
                    sp=s.split(' '); mid=len(sp)//2; lines=[' '.join(sp[:mid]),' '.join(sp[mid:])]
                for i,l in enumerate(lines):
                    text_c(d,(CX,1345+ (i-(len(lines)-1)/2)*68),l,F(58),WH,stroke=7,anchor='mm')
                break
    if DEBUG:
        ov=ImageDraw.Draw(c,'RGBA'); ov.rectangle((0,0,W,270),fill=(255,0,0,70)); ov.rectangle((0,1420,W,H),fill=(255,0,0,70)); ov.rectangle((960,0,W,H),fill=(255,0,0,70))
    return c
DEBUG=False
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='snap':
        DEBUG=True
        for x in sys.argv[2:]:
            draw(float(x)).save(f'/tmp/ep2/s_{x}.png')
        sys.exit()
    n=int(round((DUR+OFF)*FPS))
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','build/video_silent.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/FPS-OFF
        p.stdin.write(draw(t if t>=0 else -1).tobytes())
    p.stdin.close(); p.wait()
