T = {"outro": 9.0}
SFX = []
scenes = []
CHAPTERS = []
rs = random.Random(23)


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def rawo(s, html, css="", js=""):
    s.outer.append(html)
    if css:
        s.css.append(css)
    if js:
        s.add_js(js)


IMGS = sorted(f[:-4] for f in os.listdir(os.path.join(EP, "assets/cut")) if f.endswith(".png"))
rs.shuffle(IMGS)
CLIPS = {5: ("bc1", 2.2), 14: ("m3", 3.6), 24: ("bc5", 4.2)}   # index de coupe -> (clip, début dans le clip)

CSS = """
#shake,#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 960px}
.ct{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;opacity:0;background:#1a0302}
.ct img,.ct video{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
#bk{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:2200px;perspective-origin:50% 50%;z-index:5;overflow:hidden;background:#1a0302}
.pgs{position:absolute;left:0;top:0;width:1080px;height:1920px;background-size:1080px 1920px;background-repeat:no-repeat}
.lr{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d}
.lf{position:absolute;top:0;width:91px;height:1920px;transform-origin:0 50%;transform-style:preserve-3d}
.fc{position:absolute;left:0;top:0;width:91px;height:1920px;backface-visibility:hidden;-webkit-backface-visibility:hidden;background-size:1080px 1920px;background-repeat:no-repeat}
.bkf{transform:rotateY(180deg);background:#cfc2a0}
#shR{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000;opacity:0;z-index:90;pointer-events:none}
#grade{position:absolute;left:0;top:0;width:1080px;height:1920px;mix-blend-mode:multiply;z-index:20;background:radial-gradient(ellipse at 50% 45%,rgba(255,200,150,1) 0%,rgba(235,95,60,1) 55%,rgba(150,20,20,1) 100%)}
#grade2{position:absolute;left:0;top:0;width:1080px;height:1920px;mix-blend-mode:screen;z-index:21;background:linear-gradient(160deg,rgba(255,90,10,.30),rgba(0,0,0,0) 60%)}
.lt{position:absolute;left:0;width:1080px;text-align:center;font-family:Montserrat,sans-serif;font-weight:900;color:#fff;line-height:1;opacity:0;z-index:22;white-space:nowrap;filter:blur(3px)}
#redbg{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;z-index:30;background:radial-gradient(ellipse at 50% 50%,#d4141c 0%,#8c0a10 55%,#2a0204 100%)}
.lg{position:absolute;left:0;width:1080px;top:850px;text-align:center;font-family:Montserrat,sans-serif;font-weight:900;font-size:215px;letter-spacing:-5px;line-height:1;white-space:nowrap;transform:scaleX(.8);transform-origin:50% 50%;opacity:0;z-index:31}
#lg1{color:transparent;-webkit-background-clip:text;background-clip:text;background-size:900px 900px}
#lg2{background:linear-gradient(180deg,#ffffff 0%,#d9d9d9 45%,#9a9a9a 52%,#e6e6e6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 8px 22px rgba(0,0,0,.65))}
#sweep{position:absolute;top:760px;left:-300px;width:160px;height:380px;transform:skewX(-20deg);background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.85),rgba(255,255,255,0));z-index:33;opacity:0;mix-blend-mode:overlay}
#fl{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0;z-index:38}
#black{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000;z-index:40;opacity:1}
"""

# ------------ pages de BD pleine page qui se tournent de plus en plus vite
SL, SW = 12, 90
K = 14
FL, FD = [], []
t_, d_ = 0.3, 0.85
for k in range(K):
    FL.append(round(t_, 3)); FD.append(round(d_, 3))
    t_ += d_ * 0.8
    d_ = max(0.11, d_ * 0.86)
CUT_END = FL[-1] + FD[-1]


def chain(k, i):
    if i == SL:
        return ""
    fx = -(SW * i)
    inner = (f'<div class="fc" style="background-image:url(assets/pages/p{k}.png);background-position:{fx}px 0"></div>'
             f'<div class="fc bkf"></div>' + chain(k, i + 1))
    return f'<div class="lf" id="l{k}s{i}" style="left:{0 if i == 0 else SW}px">{inner}</div>'


html_c = '<div id="bk"><div class="pgs" style="background-image:url(assets/pages/p%d.png);z-index:0"></div>' % K
html_c += "".join(f'<div class="lr" id="lr{k}" style="z-index:{80 - k}">{chain(k, 0)}</div>' for k in range(K))
html_c += '<div id="shR"></div></div>'
cuts = [(f, d) for f, d in zip(FL, FD)]
js = ""
for k in range(K):
    f, d = FL[k], FD[k]
    js += (f'tl.set("#lr{k}",{{zIndex:{100 + k}}},at({f}));'
           f'tl.fromTo("#l{k}s0",{{rotationY:0}},{{rotationY:-165,duration:{d},ease:"power1.inOut"}},at({f}));'
           f'tl.fromTo("#shR",{{opacity:0}},{{opacity:.65,duration:{r(d / 2)},ease:"sine.out"}},at({f}));'
           f'tl.to("#shR",{{opacity:0,duration:{r(d / 2)},ease:"sine.in"}},at({r(f + d / 2)}));')
    for i in range(1, SL):
        pk = (5.2 if d > .4 else 4.0) * (0.35 + 0.65 * i / (SL - 1))
        js += (f'tl.fromTo("#l{k}s{i}",{{rotationY:0}},{{rotationY:{pk:.2f},duration:{r(d * .5)},ease:"sine.out"}},at({f}));'
               f'tl.to("#l{k}s{i}",{{rotationY:0,duration:{r(d * .5)},ease:"sine.in"}},at({r(f + d * .5)}));')

frag = ""

# ------------ logo : les lettres se forment dans les fragments puis se solidifient
LG = "CALIBODI"
imgbg = f"assets/cut/{IMGS[3]}.png"
logo = (f'<div id="redbg"></div><div class="lg" id="lg1" style="background-image:url({imgbg})">{LG}</div>'
        f'<div class="lg" id="lg2">{LG}</div><div id="sweep"></div>')
js += f'tl.fromTo("#redbg",{{opacity:0}},{{opacity:1,duration:.9,ease:"power2.in"}},at({CUT_END - 0.3:.2f}));'
Ls = CUT_END + 0.15
js += f'tl.fromTo("#lg1",{{opacity:0,scale:1.0,filter:"blur(22px)"}},{{opacity:1,filter:"blur(0px)",duration:.9,ease:"power2.out"}},at({Ls:.2f}));'
js += f'tl.fromTo("#lg1",{{backgroundPosition:"0px 0px"}},{{backgroundPosition:"-380px -220px",duration:1.6,ease:"none"}},at({Ls:.2f}));'
js += f'tl.fromTo("#lg2",{{opacity:0}},{{opacity:1,duration:.7,ease:"power1.inOut"}},at({Ls + .8:.2f}));'
js += f'tl.fromTo("#lg1,#lg2",{{scaleX:.76,scaleY:.95}},{{scaleX:.8,scaleY:1,duration:2.0,ease:"power2.out",transformOrigin:"50% 50%"}},at({Ls:.2f}));'
js += f'tl.set("#sweep",{{opacity:1}},at({Ls + 1.3:.2f}));tl.fromTo("#sweep",{{x:0}},{{x:1500,duration:.8,ease:"power2.inOut"}},at({Ls + 1.3:.2f}));'
js += f'tl.fromTo("#fl",{{opacity:.75}},{{opacity:0,duration:.35,ease:"power2.out",immediateRender:false}},at({Ls:.2f}));'
js += 'tl.to("#black",{opacity:0,duration:.3,ease:"none"},at(0.0));'
js += f'tl.to("#black",{{opacity:1,duration:.5,ease:"power1.in"}},at({D - 0.55:.2f}));'
js += f'tl.fromTo("#cam",{{scale:1.0}},{{scale:1.08,duration:{D:.2f},ease:"none"}},at(0));'
t_ = 0.0
while t_ < CUT_END + 0.1:
    amp = 5 + 12 * min(1, t_ / CUT_END)
    js += f'tl.to("#shake",{{x:{rs.uniform(-amp, amp):.1f},y:{rs.uniform(-amp, amp):.1f},rotation:{rs.uniform(-.5, .5):.2f},duration:.07,ease:"sine.inOut"}},at({t_:.2f}));'
    t_ += 0.07
js += f'tl.to("#shake",{{x:0,y:0,rotation:0,duration:.4}},at({CUT_END + 0.15:.2f}));'
open(os.path.join(EP, "timing.json"), "w").write(json.dumps({"flips": FL, "end": CUT_END, "D": D}))

s = newh(0.0, D)
rawo(s, f'<div id="shake"><div id="cam">{html_c}{frag}<div id="grade"></div><div id="grade2"></div>{logo}</div></div><div id="fl"></div><div id="black"></div>', CSS, js)

# ------------ pellicule (vignette + grain)
fxjs = ""
t_ = 0.0
while t_ < D:
    fxjs += f'tl.set("#gr",{{backgroundPosition:"{rs.randint(0, 255)}px {rs.randint(0, 255)}px"}},{t_:.3f});'
    t_ += 0.083
fxstyle = ('#vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 50%,rgba(0,0,0,.6) 100%)}'
           '#gr{position:absolute;inset:0;background-image:url(assets/pages/grain.png);background-size:256px 256px;opacity:.4}')
open(os.path.join(EP, "compositions/fx.html"), "w").write(
    sub("fx", D, fxstyle, '        <div id="vg"></div><div id="gr"></div>', "            " + fxjs))

open(os.path.join(EP,"cuts.json"),"w").write(json.dumps([c[0] for c in cuts]))
