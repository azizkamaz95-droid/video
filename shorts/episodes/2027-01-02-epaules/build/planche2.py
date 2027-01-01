import sys; sys.path.insert(0,'build')
from render import *
import render as R, planche as P, subprocess
words=R.words
seg=P.seg
S=[seg(0.1,2.5),seg(3.3,3.9),seg(27.2,28.8),seg(42.8,45.7),seg(58.2,59.7),seg(29.8,33.1),seg(68.6,71.3),seg(72.2,75.9),seg(83.3,85.3),seg(94.1,95.7)]
names=['hook','voici','c1','c2','c3','rep','secret','freq','cta','fin']
off=[];acc=0
for s,e in S: off.append(acc); acc+=e-s+0.12   # 120 ms de silence entre extraits
DUR=acc; print([(round(s,2),round(e,2)) for s,e in S],'total',round(DUR,2))
# subtitles per segment
subs=[]
for (s,e),o in zip(S,off):
    ws=[(R.conv.get(w['word'],w['word']),w['start'],w['end']) for w in words if s<=w['start']<e]
    g=[]
    for x in ws:
        g.append(x)
        if len(g)>=4 or x[0][-1] in '.?!':
            subs.append((' '.join(a[0] for a in g),o+g[0][1]-s,o+g[-1][2]-s+0.1)); g=[]
    if g: subs.append((' '.join(a[0] for a in g),o+g[0][1]-s,o+g[-1][2]-s+0.1))
cells=P.cells
CY=[290,646,1002]; CH=340
hl={'c1':0,'c2':1,'c3':2}
def active_cell(t):
    for n,o,(s,e) in zip(names,off,S):
        if o<=t<o+e-s+0.12 and n in hl: return hl[n]
    return None
def allhl(t):
    i=names.index('rep'); return off[i]<=t<off[i]+S[i][1]-S[i][0]+0.12
def draw3(t):
    cover=t<0
    if cover: t=1.0
    if t<off[1]:
        c=R.bgimg('acc',t,0,off[1],1.0,1.05); d=ImageDraw.Draw(c)
        text_c(d,(CX,310),'ÉPAULES LARGES',F(78),WH,stroke=6)
        R.stamp3d(c,9 if cover else t,CX,560,0 if cover else 0.3)
    else:
        c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
        a=active_cell(t); al=allhl(t); g=max(0,min((t-off[1])/0.4,1))
        for k,(num,title,col,mus,loop) in enumerate(cells):
            y=CY[k]; lt=t-off[1]+k*0.7   # décalage des boucles
            on=(a==k) or al
            d.rounded_rectangle((60,y,940,y+CH),radius=30,fill=(28,31,38),outline=(col if on else (70,76,90)),width=8 if on else 3)
            L=R.loops[loop]; fr=Image.fromarray(L[int(lt*FPS)%len(L)])
            if loop=='lat': fr=fr.crop((90,0,990,608)).resize((380,int(608*380/900)),Image.LANCZOS)
            else: fr=fr.crop((0,420,720,1120)).resize((350,340),Image.LANCZOS)
            bg=Image.new('RGB',(380,CH),P.bgs[loop]); bg.paste(fr,((380-fr.width)//2,(CH-fr.height)//2))
            m=Image.new('L',(380,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,379,CH-1),radius=24,fill=255); c.paste(bg,(68,y),m)
            d.rounded_rectangle((470,y+40,470+84,y+40+84),radius=20,fill=col); text_c(d,(512,y+84),num,F(62),(15,17,21))
            for i,l in enumerate(title): text_c(d,(572,y+(82 if len(title)==1 else 66+i*50)),l,F(36 if len(title)>1 else 44),WH if i==0 else col,stroke=2,anchor='lm')
            mm=R.medal[mus].resize((130,130),Image.LANCZOS); c.paste(mm,(640,y+150),mm) if False else c.paste(mm,(700,y+170),mm)
            text_c(d,(765,y+318),{'avant':'AVANT','milieu':'MILIEU','arriere':'ARRIÈRE'}[mus],F(26),col,anchor='mm')
            text_c(d,(560,y+225),'12 × 3',F(56),WH,stroke=0,anchor='mm')
            text_c(d,(560,y+285),'30 s de repos',F(30),(170,176,190),anchor='mm')
        if t<off[1]+0.4:
            pass
    if not cover:
        for s,a_,b in subs:
            if a_<=t<b:
                lines=[s]
                if len(s)>22:
                    sp=s.split(' '); mid=len(sp)//2; lines=[' '.join(sp[:mid]),' '.join(sp[mid:])]
                for i,l in enumerate(lines): text_c(d,(CX,1382+(i-(len(lines)-1)/2)*64),l,F(54),WH,stroke=7)
                break
    i=names.index('secret')
    return c
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='snap':
        for x in sys.argv[2:]: draw3(float(x)).save(f'/tmp/ep2/q_{x}.png')
        sys.exit()
    n=int(round((DUR+0.1)*FPS))
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','build/planche2_silent.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/FPS-0.1; p.stdin.write(draw3(t if t>=0 else -1).tobytes())
    p.stdin.close(); p.wait()
    fl=[];labs=[]
    for i,(s,e) in enumerate(S):
        fl.append(f'[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={e-s-0.008:.3f}:d=0.008,apad=pad_dur=0.12[a{i}]'); labs.append(f'[a{i}]')
    fl.append(''.join(labs)+f'concat=n={len(S)}:v=0:a=1,adelay=100|100[v]')
    ev=[('stamp.mp3',0.3,0.9),('whoosh.mp3',off[1]-0.15,0.4),('pop.mp3',off[1],0.5)]+[('tick.mp3',off[i],0.45) for i in (2,3,4)]+[('impact-montee.mp3',off[9],0.3)]
    cmd=['ffmpeg','-y','-v','error','-i','assets/voice/voix-elevenlabs.mp3']
    for f,t,v in ev: cmd+=['-i','/home/user/video/shorts/sfx/'+f]
    labs=['[v]']
    for i,(f,t,v) in enumerate(ev):
        dl=int((t+0.1)*1000); fl.append(f'[{i+1}:a]volume={v},adelay={dl}|{dl}[s{i}]'); labs.append(f'[s{i}]')
    fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0:duration=first[a]')
    cmd+=['-i','build/planche2_silent.mp4','-filter_complex',';'.join(fl),'-map',f'{len(ev)+1}:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','build/planche2_master.mp4']
    subprocess.run(cmd,check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i','build/planche2_master.mp4','-c:v','libx264','-b:v','1800k','-maxrate','2200k','-bufsize','4000k','-profile:v','high','-level','4.0','-r','30','-g','60','-bf','2','-c:a','aac','-b:a','160k','-ar','44100','-movflags','+faststart','renders/planche-epaules-2.mp4'],check=True)
