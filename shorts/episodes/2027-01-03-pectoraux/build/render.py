import json, subprocess, numpy as np, math, sys
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; CX=500
BG=(15,17,21); OR=(237,116,23); YE=(249,173,1); BL=(77,163,255); WH=(255,255,255); GR=(40,44,52)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(s): return ImageFont.truetype(FB,s)
OFF=0.1; P='assets/pose/'
words=json.load(open('source/t.json'))['words']; DUR=json.load(open('source/t.json'))['duration']
def cover(name,zoom=1.0,anchor='c'):
    im=Image.open(P+name).convert('RGB'); w,h=im.size; s=max(W/w,H/h)*zoom
    return im.resize((int(w*s),int(h*s)),Image.LANCZOS)
IMG={k:cover(v) for k,v in dict(acc='accroche.png',sch='schema.png',ech='echauffement.png').items()}
fin=Image.open(P+'fin.png').convert('RGB'); s=max(W/fin.width,H/fin.height); fin=fin.resize((int(fin.width*s),int(fin.height*s)),Image.LANCZOS)
arr=np.array(fin).astype(float); hh=arr.shape[0]; g=np.ones(hh); g[int(hh*0.62):]=np.linspace(1,0,hh-int(hh*0.62)); arr=arr*g[:,None,None]+np.array(BG)*(1-g[:,None,None]); IMG['fin']=Image.fromarray(arr.astype(np.uint8))
def gym(name):
    im=Image.open(P+name).convert('RGB'); c=im.crop((0,430,941,1380)); return c.resize((int(941*430/950),430),Image.LANCZOS)
GYM={k:gym(v) for k,v in dict(decline='gym-decline.png',couche='gym-couche.png',incline='gym-incline.png').items()}
LOOP={k:np.load(f'build/{k}.npy') for k in ['inclinee','classique','declinee','sac','genoux']}
MED={k:Image.open(f'build/medal_{k}.png').resize((170,170),Image.LANCZOS) for k in ['bas','milieu','haut']}
conv={'3':'trois','10':'dix','45':'quarante-cinq','30':'trente','2':'deux','1:':'un:','2:':'deux:','3:':'trois:','kalibody.com.':'CaliBodi point com.'}
def back(x):
    x=min(max(x,0),1); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def text_c(d,xy,t,font,fill,stroke=0,sf=(0,0,0),anchor='mm'): d.text(xy,t,font=font,fill=fill,stroke_width=stroke,stroke_fill=sf,anchor=anchor)
def pill(d,cx,cy,t,font,fill,tc=(15,17,21),padx=40,pady=22):
    bb=d.textbbox((0,0),t,font=font); w=bb[2]-bb[0]+2*padx; h=bb[3]-bb[1]+2*pady
    d.rounded_rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),radius=h//2,fill=fill); d.text((cx,cy),t,font=font,fill=tc,anchor='mm')
def darken(im,a): return Image.blend(im,Image.new('RGB',im.size,BG),a)
def bgimg(key,t,t0,t1,z0=1.0,z1=1.05,dark=0):
    im=IMG[key]; k=min(max((t-t0)/(t1-t0),0),1); z=z0+(z1-z0)*k; w,h=im.size; cw,ch=int(W/z),int(H/z)
    x=(w-cw)//2; y=(h-ch)//2 if key not in ('fin','acc') else 0
    c=im.crop((x,y,x+cw,y+ch)).resize((W,H),Image.BILINEAR); return darken(c,dark) if dark else c
def T(q): return next(w['start'] for w in words if w['word']==q)
# ---- scene times (secondes de voix)
EX=[dict(n='1',title=['POMPE','INCLINÉE'],col=OR,med='bas',zone='BAS',zone_txt='travaille le bas des pectoraux',gym='decline',name='DÉVELOPPÉ DÉCLINÉ',loop='inclinee',t0=15.9,t1=32.0,chez=19.4,info=22.8),
    dict(n='2',title=['POMPE','CLASSIQUE'],col=YE,med='milieu',zone='MILIEU',zone_txt='travaille le milieu des pectoraux',gym='couche',name='DÉVELOPPÉ COUCHÉ',loop='classique',t0=32.0,t1=47.1,chez=35.5,info=39.1),
    dict(n='3',title=['POMPE','DÉCLINÉE'],col=BL,med='haut',zone='HAUT',zone_txt='travaille le haut des pectoraux',gym='incline',name='DÉVELOPPÉ INCLINÉ',loop='declinee',t0=47.1,t1=62.2,chez=50.6,info=54.0)]
# sous-titres
subs=[];g=[]
for w in words:
    g.append((conv.get(w['word'],w['word']),w['start'],w['end']))
    if len(g)>=4 or g[-1][0][-1] in '.?!:': 
        subs.append((' '.join(x[0] for x in g),g[0][1],g[-1][2]+0.15)); g=[]
if g: subs.append((' '.join(x[0] for x in g),g[0][1],g[-1][2]+0.15))
def panel(c,d,ex,t):
    lt=t-ex['t0']; col=ex['col']
    # titre
    d.rounded_rectangle((70,290,70+84,290+84),radius=22,fill=col); text_c(d,(112,334),ex['n'],F(60),(15,17,21))
    text_c(d,(175,320),' '.join(ex['title']),F(46),WH,stroke=3,anchor='lm'); text_c(d,(175,360),ex['zone_txt'],F(30),col,stroke=2,anchor='lm')
    sc=back((lt-0.2)/0.4)
    if lt>0.2:
        mm=MED[ex['med']].resize((max(1,int(120*sc)),)*2,Image.LANCZOS); c.paste(mm,(860-mm.width//2,332-mm.height//2),mm)
    # panneau salle
    gy=GYM[ex['gym']]; yy=395
    d.rounded_rectangle((100,yy-6,900,yy+430+6),radius=26,fill=(10,12,15),outline=(70,76,90),width=3)
    c.paste(gy,(CX-gy.width//2,yy))
    pill(d,250,yy+28,'À LA SALLE',F(30),GR,tc=WH,padx=22,pady=10)
    text_c(d,(CX,yy+410),ex['name'],F(28),(190,196,208))
    # panneau maison
    hy=845; on=t>=ex['chez']
    d.rounded_rectangle((100,hy-6,900,hy+430+6),radius=26,fill=(10,12,15),outline=(col if on else (70,76,90)),width=6 if on else 3)
    if on:
        k=t-ex['chez']; L=LOOP[ex['loop']]; fr=Image.fromarray(L[int(k*FPS)%len(L)]).resize((765,430),Image.LANCZOS)
        c.paste(fr,(CX-765//2,hy))
        pill(d,250,hy+28,'CHEZ TOI',F(30),col,padx=22,pady=10)
        if k<0.35:
            ov=Image.new('RGBA',(800,442),(255,255,255,int(140*(1-k/0.35)))); c.paste(ov,(100,hy-6),ov)
    else:
        text_c(d,(CX,hy+215),'?',F(150),(60,66,78))
    if t>=ex['info']:
        pill(d,CX,hy+400,'10 RÉP. × 3 SÉRIES · 45 s DE REPOS',F(30),col,padx=24,pady=11)
def draw(t):
    cov=t<0
    if cov: t=2.0
    c=None
    if t<4.9:
        c=bgimg('acc',t,0,4.9,1.0,1.05); d=ImageDraw.Draw(c)
        text_c(d,(CX,1110),'GROS PECTORAUX',F(86),WH,stroke=8); text_c(d,(CX,1215),'SANS LA SALLE',F(86),YE,stroke=8)
    elif t<11.0:
        c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); k=t-4.9
        pill(d,CX,320,'3 MACHINES DE SALLE',F(44),GR,tc=WH,padx=34,pady=18) if t>=4.9 else None
        for i,(key,colr) in enumerate((('decline',OR),('couche',YE),('incline',BL))):
            ta=5.0+i*0.35; 
            if t>=ta:
                sc=back((t-ta)/0.35); im=GYM[key].resize((int(300*sc)+1,int(300*sc*520/GYM[key].width*GYM[key].width/520)+1)) if False else GYM[key]
                th=im.resize((280,int(280*im.height/im.width)),Image.LANCZOS); x=70+i*300; y0=400
                d.rounded_rectangle((x-5,y0-5,x+285,y0+th.height+5),radius=18,fill=(10,12,15),outline=colr,width=4); c.paste(th,(x,y0))
        if t>=6.4: pill(d,CX,830,'3 POMPES À LA MAISON',F(44),YE,padx=34,pady=18)
        for i,(key,colr) in enumerate((('inclinee',OR),('classique',YE),('declinee',BL))):
            ta=6.6+i*0.4
            if t>=ta:
                L=LOOP[key]; fr=Image.fromarray(L[int((t-ta)*FPS)%len(L)]).resize((280,158),Image.LANCZOS); x=70+i*300; y0=900
                d.rounded_rectangle((x-5,y0-5,x+285,y0+163),radius=18,fill=(10,12,15),outline=colr,width=4); c.paste(fr,(x,y0))
        if t>=7.6: pill(d,CX,1190,'LES MÊMES MUSCLES',F(48),WH,padx=34,pady=18)
        if t>=9.0: pill(d,CX,1275,'LA DERNIÈRE EST LA PLUS DURE',F(36),OR,padx=30,pady=14)
    elif t<15.9:
        c=bgimg('ech',t,11.0,15.9,1.0,1.05); d=ImageDraw.Draw(c)
        pill(d,CX,310,'ÉCHAUFFEMENT',F(66),OR,padx=46)
        if t>=12.8: pill(d,CX,1130,'30 SECONDES · CERCLES DE BRAS',F(48),WH,padx=34)
        if t>=14.6: pill(d,CX,1215,'DANS LES 2 SENS',F(44),GR,tc=WH,padx=32,pady=16)
    elif t<62.2:
        c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
        ex=next(e for e in EX if e['t0']<=t<e['t1']); panel(c,d,ex,t)
    elif t<68.8:
        c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
        def card(key,y0=420):
            im=Image.open(P+key).convert('RGB').crop((0,330,941,1400)); im=im.resize((int(941*650/1070),650),Image.LANCZOS)
            d.rounded_rectangle((CX-im.width//2-8,y0-8,CX+im.width//2+8,y0+650+8),radius=26,fill=(10,12,15),outline=(70,76,90),width=3); c.paste(im,(CX-im.width//2,y0))
        if t<66.4:
            pill(d,CX,330,'TROP FACILE ?',F(60),YE,padx=44,pady=24)
            if t<64.0:
                card('bouteilles.png'); pill(d,CX,1135,"2 BOUTEILLES D'EAU",F(44),WH,padx=36,pady=18)
            elif t<65.0:
                card('sac-seul.png'); pill(d,CX,1135,'DANS UN SAC À DOS',F(44),WH,padx=36,pady=18)
            else:
                k=t-65.0; L=LOOP['sac']; fr=Image.fromarray(L[int(k*FPS)%len(L)]).resize((880,495),Image.LANCZOS)
                d.rounded_rectangle((52,520,948,1030),radius=26,fill=(10,12,15),outline=YE,width=6); c.paste(fr,(60,528))
                pill(d,CX,1105,'PORTE-LE SUR TON DOS',F(44),YE,padx=36,pady=18)
        else:
            k=t-66.5; L=LOOP['genoux']; fr=Image.fromarray(L[int(max(k,0)*FPS)%len(L)]).resize((880,495),Image.LANCZOS)
            pill(d,CX,330,'TROP DUR ?',F(60),OR,padx=44,pady=24)
            d.rounded_rectangle((52,520,948,1030),radius=26,fill=(10,12,15),outline=OR,width=6); c.paste(fr,(60,528))
            if t>=67.4: pill(d,CX,1105,'GENOUX AU SOL',F(48),OR,padx=40,pady=20)
    elif t<78.2:
        c=bgimg('sch',t,68.8,78.2,1.0,1.08,dark=0.55); d=ImageDraw.Draw(c)
        pill(d,CX,330,'LE SECRET ?',F(72),YE,padx=50,pady=28)
        if t>=69.8: pill(d,CX,520,'LA LENTEUR',F(86),WH,padx=50,pady=30)
        if t>=71.3: pill(d,CX,720,'DESCENDS EN 3 SECONDES',F(48),OR,padx=40,pady=22)
        if t>=73.4: pill(d,CX,1000,'TON MUSCLE SENT LA TENSION',F(42),GR,tc=WH,padx=36,pady=20)
    elif t<83.0:
        c=bgimg('acc',t,78.2,83.0,1.05,1.0,dark=0.6); d=ImageDraw.Draw(c)
        pill(d,CX,560,'2 À 3 FOIS PAR SEMAINE',F(62),YE,padx=44,pady=28)
        if t>=80.4: pill(d,CX,780,'MAL À L\'ÉPAULE OU AU POIGNET ?',F(40),(230,60,50),tc=WH,padx=36,pady=22)
        if t>=80.9: pill(d,CX,880,'ARRÊTE-TOI',F(60),(230,60,50),tc=WH,padx=44,pady=22)
    elif t<87.6:
        c=bgimg('fin',t,83.0,87.6,1.0,1.05); d=ImageDraw.Draw(c)
        if t>=83.6: pill(d,CX,310,'TU RÉUSSIS LES 3 POMPES PROPREMENT',F(38),YE,padx=32,pady=20)
        if t>=85.6: pill(d,CX,1180,'= TU AS VRAIMENT DE LA FORCE',F(46),WH,padx=36)
    elif t<89.8:
        c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
        sc=back((t-87.7)/0.4)
        if t>=87.7: text_c(d,(CX,620),'TA SALLE,',F(int(120*max(sc,0.05))),WH,stroke=7)
        if t>=88.8: text_c(d,(CX,820),"C'EST TON SALON",F(int(96*max(back((t-88.8)/0.4),0.05))),YE,stroke=7)
    elif t<101.3:
        c=bgimg('fin',t,89.8,101.3,1.0,1.0,dark=0.6); d=ImageDraw.Draw(c)
        for ta,txt,sub,colr,y in [(91.2,'PROGRAMME','le programme complet',YE,520),(94.6,'FACILE','version plus dure',OR,790),(98.0,'DIFFICILE','programme adapté',BL,1060)]:
            if t>=ta:
                s_=back((t-ta)/0.35); w_=int(800*max(s_,0.02)); h_=int(230*max(s_,0.02))
                d.rounded_rectangle((CX-w_//2,y-h_//2,CX+w_//2,y+h_//2),radius=40,fill=colr)
                if s_>0.8: text_c(d,(CX,y-30),txt,F(96),(15,17,21)); text_c(d,(CX,y+62),sub,F(42),(15,17,21))
        if t>=90.0: pill(d,CX,330,'ÉCRIS EN COMMENTAIRE',F(54),WH,padx=44)
    else:
        c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
        text_c(d,(CX,600),'ABONNE-TOI',F(110),YE,stroke=8)
        if t>=102.4: text_c(d,(CX,830),'CaliBodi',F(150),WH,stroke=8)
        if t>=102.9: text_c(d,(CX,1000),'calibodi.com',F(80),OR,stroke=5)
    if not cov:
        for s_,a,b in subs:
            if a<=t<b:
                lines=[s_]
                if len(s_)>22: sp=s_.split(' '); m=len(sp)//2; lines=[' '.join(sp[:m]),' '.join(sp[m:])]
                for i,l in enumerate(lines): text_c(d,(CX,1382+(i-(len(lines)-1)/2)*62),l,F(54),WH,stroke=7)
                break
    return c
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='snap':
        for x in sys.argv[2:]:
            im=draw(float(x)); dd=ImageDraw.Draw(im,'RGBA'); dd.rectangle((0,0,W,270),fill=(255,0,0,60)); dd.rectangle((0,1420,W,H),fill=(255,0,0,60)); dd.rectangle((960,0,W,H),fill=(255,0,0,60)); im.save(f'/tmp/p3/s_{x}.png')
        sys.exit()
    n=int(round((DUR+OFF)*FPS))
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','build/video_silent.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/FPS-OFF; p.stdin.write(draw(t if t>=0 else -1).tobytes())
    p.stdin.close(); p.wait()
