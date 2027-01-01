import sys; sys.path.insert(0,'build')
from render import *
import render as R, subprocess, json
words=R.words
def idx(t): return min(range(len(words)),key=lambda i:abs(words[i]['start']-t))
def seg(a,b):
    i,j=idx(a),idx(b); s=(words[i-1]['end']+words[i]['start'])/2 if i>0 else 0
    e=(words[j]['end']+words[j+1]['start'])/2 if j+1<len(words) else 96.76
    return (s,e)
S=[seg(0.1,6.3),seg(26.0,33.1),seg(41.8,49.3),seg(57.1,63.2),seg(72.2,75.9),seg(81.9,85.3),seg(94.1,95.7)]
# intro ends at 'matériel.'(6.3) ; others by their last word start
off=[];acc=0
for s,e in S: off.append(acc); acc+=e-s
DUR=acc; print([ (round(s,2),round(e,2)) for s,e in S],'total',round(DUR,2))
def newt(t):
    for (s,e),o in zip(S,off):
        if s<=t<e: return o+t-s
    return None
subs2=[]
for txt,a,b in R.subs:
    for (s,e),o in zip(S,off):
        if s<=a<e: subs2.append((txt,o+a-s,o+min(b,e)-s)); break
cells=[ # num,title,col,muscle,loop,appear idx
 ('1',['POMPE','PIQUÉE'],OR,'avant','pike'),('2',['ÉLÉVATIONS','LATÉRALES'],YE,'milieu','lat'),('3',["L'OISEAU"],BL,'arriere','oiseau')]
CY=[410,720,1030]; CH=280
appear=[off[1],off[2],off[3]]; endseg=[off[2],off[3],off[4]]
bgs={'pike':(5,8,6),'lat':(2,6,6),'oiseau':(4,6,5)}
def cellclip(name,lt):
    L=R.loops[name]; fr=Image.fromarray(L[int(lt*FPS)%len(L)])
    if name=='lat': fr=fr.crop((90,0,990,608)).resize((300,int(608*300/900)),Image.LANCZOS)
    else: fr=fr.crop((0,420,720,1120)).resize((288,280),Image.LANCZOS)
    return fr
def draw2(t):
    cover=t<0
    if cover: t=1.0
    t2=t
    if t2<off[1]:
        c=R.bgimg('acc',t2,0,off[1],1.0,1.06)
        d=ImageDraw.Draw(c)
        text_c(d,(CX,310),'ÉPAULES LARGES',F(78),WH,stroke=6)
        R.stamp3d(c,9 if cover else t2,CX,560,0 if cover else 0.3)
        if t2>=3.3 and not cover:
            for ta,txt,col in [(3.4,'3 EXERCICES',OR),(4.2,'CHEZ TOI',YE),(5.0,'SANS MATÉRIEL',BL)]:
                if t2>=ta: pill(d,CX,1000+{3.4:0,4.2:110,5.0:220}[ta],txt,F(int(60*max(back((t2-ta)/0.3),0.05))),col,padx=40,pady=22)
    else:
        c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
        pill(d,CX,320,'ÉPAULES LARGES · 3 EXERCICES',F(40),WH,padx=40,pady=22)
        for k,(num,title,col,mus,loop) in enumerate(cells):
            ta=appear[k]
            if t2<ta: 
                d.rounded_rectangle((60,CY[k],940,CY[k]+CH),radius=30,fill=(22,25,31),outline=(45,50,60),width=3); continue
            lt=t2-ta; sc=back(lt/0.35)
            active = ta<=t2<endseg[k]
            d.rounded_rectangle((60,CY[k],940,CY[k]+CH),radius=30,fill=(28,31,38),outline=col if active else (70,76,90),width=8 if active else 3)
            fr=cellclip(loop,lt); bg=Image.new('RGB',(300,CH),bgs[loop]); 
            bg.paste(fr,((300-fr.width)//2,(CH-fr.height)//2)); m=Image.new('L',(300,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,299,CH-1),radius=22,fill=255)
            c.paste(bg,(70,CY[k]+0),m) if False else c.paste(bg,(72,CY[k]+0),m)
            d.rounded_rectangle((392,CY[k]+30,392+80,CY[k]+30+80),radius=20,fill=col); text_c(d,(432,CY[k]+72),num,F(60),(15,17,21))
            for i,l in enumerate(title): text_c(d,(492,CY[k]+58+i*0 if len(title)==1 else CY[k]+48+i*46),l,F(37 if len(title)>1 else 48),WH if i==0 else col,stroke=2,anchor='lm')
            mm=R.medal[mus].resize((110,110),Image.LANCZOS); c.paste(mm,(785,CY[k]+20),mm)
            text_c(d,(840,CY[k]+145),{'avant':'AVANT','milieu':'MILIEU','arriere':'ARRIÈRE'}[mus],F(28),col,anchor='mm')
            pill(d,640,CY[k]+195,'12 RÉP. × 3 SÉRIES',F(34),col,padx=24,pady=12)
            pill(d,640,CY[k]+245,'30 s DE REPOS',F(30),(45,50,60),tc=WH,padx=22,pady=10)
        if t2>=off[5]:
            c=darken(c,0.7 if t2<off[6] else 0.9); d=ImageDraw.Draw(c)
            if t2<off[6]:
                k=back((t2-off[5]-0.6)/0.35)
                w_=int(800*max(k,0.02)); h_=int(260*max(k,0.02)); d.rounded_rectangle((CX-w_//2,720-h_//2,CX+w_//2,720+h_//2),radius=40,fill=YE)
                if k>0.8: text_c(d,(CX,690),'PROGRAMME',F(100),(15,17,21)); text_c(d,(CX,780),'écris-le en commentaire',F(42),(15,17,21))
            else:
                text_c(d,(CX,600),'ABONNE-TOI',F(110),YE,stroke=8); text_c(d,(CX,830),'CaliBodi',F(150),WH,stroke=8); text_c(d,(CX,1000),'calibodi.com',F(80),OR,stroke=5)
        elif t2>=off[4]:
            c=darken(c,0.6); d=ImageDraw.Draw(c)
            pill(d,CX,640,'2 À 3 FOIS PAR SEMAINE',F(60),YE,padx=44,pady=28)
            pill(d,CX,850,"MAL À L'ÉPAULE ? ARRÊTE-TOI",F(50),(230,60,50),tc=WH,padx=40,pady=24)
    if not cover:
        for s,a,b in subs2:
            if a<=t2<b+0.0:
                lines=[s]
                if len(s)>22:
                    sp=s.split(' '); mid=len(sp)//2; lines=[' '.join(sp[:mid]),' '.join(sp[mid:])]
                for i,l in enumerate(lines): text_c(d,(CX,1360+(i-(len(lines)-1)/2)*68),l,F(58),WH,stroke=7)
                break
    return c
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='snap':
        for x in sys.argv[2:]: draw2(float(x)).save(f'/tmp/ep2/p_{x}.png')
        sys.exit()
    n=int(round((DUR+0.1)*FPS))
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','build/planche_silent.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/FPS-0.1; p.stdin.write(draw2(t if t>=0 else -1).tobytes())
    p.stdin.close(); p.wait()
    # audio: cut voice segments
    fl=[];labs=[]
    for i,(s,e) in enumerate(S):
        fl.append(f'[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={e-s-0.008:.3f}:d=0.008[a{i}]'); labs.append(f'[a{i}]')
    fl.append(''.join(labs)+f'concat=n={len(S)}:v=0:a=1,adelay=100|100[v]')
    ev=[('stamp.mp3',0.3,0.9),('whoosh.mp3',off[1]-0.1,0.4),('pop.mp3',off[1],0.5),('pop.mp3',off[2],0.5),('pop.mp3',off[3],0.5),('pop.mp3',off[5]+0.6,0.5),('impact-montee.mp3',off[6],0.3)]
    cmd=['ffmpeg','-y','-v','error','-i','assets/voice/voix-elevenlabs.mp3']
    for f,t,v in ev: cmd+=['-i','/home/user/video/shorts/sfx/'+f]
    labs=['[v]']
    for i,(f,t,v) in enumerate(ev):
        dl=int((t+0.1)*1000); fl.append(f'[{i+1}:a]volume={v},adelay={dl}|{dl}[s{i}]'); labs.append(f'[s{i}]')
    fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0:duration=first[a]')
    cmd+=['-i','build/planche_silent.mp4','-filter_complex',';'.join(fl),'-map',f'{len(ev)+1}:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','build/planche_master.mp4']
    subprocess.run(cmd,check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i','build/planche_master.mp4','-c:v','libx264','-b:v','1800k','-maxrate','2200k','-bufsize','4000k','-profile:v','high','-level','4.0','-r','30','-g','60','-bf','2','-c:a','aac','-b:a','160k','-ar','44100','-movflags','+faststart','renders/planche-epaules.mp4'],check=True)
