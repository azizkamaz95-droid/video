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
#grade{position:absolute;left:0;top:0;width:1080px;height:1920px;mix-blend-mode:multiply;z-index:20;background:radial-gradient(ellipse at 50% 45%,rgba(255,200,150,1) 0%,rgba(235,95,60,1) 55%,rgba(150,20,20,1) 100%)}
#grade2{position:absolute;left:0;top:0;width:1080px;height:1920px;mix-blend-mode:screen;z-index:21;background:linear-gradient(160deg,rgba(255,90,10,.30),rgba(0,0,0,0) 60%)}
.lt{position:absolute;left:0;width:1080px;text-align:center;font-family:Montserrat,sans-serif;font-weight:900;color:#fff;line-height:1;opacity:0;z-index:22;white-space:nowrap;filter:blur(3px)}
#redbg{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;z-index:30;background:radial-gradient(ellipse at 50% 50%,#d4141c 0%,#8c0a10 55%,#2a0204 100%)}
.lg{position:absolute;left:0;width:1080px;top:850px;text-align:center;font-family:Montserrat,sans-serif;font-weight:900;font-size:215px;letter-spacing:-5px;line-height:1;white-space:nowrap;transform:scaleX(.8);transform-origin:50% 50%;opacity:0;z-index:31}
#lg1{color:transparent;-webkit-background-clip:text;background-clip:text;background-size:900px 900px}
#lg2{background:linear-gradient(180deg,#ffffff 0%,#d9d9d9 45%,#9a9a9a 52%,#e6e6e6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 8px 22px rgba(0,0,0,.65))}
#sweep{position:absolute;top:760px;left:-300px;width:160px;height:380px;transform:skewX(-20deg);background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.85),rgba(255,255,255,0));z-index:33;opacity:0;mix-blend-mode:overlay}
#black{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000;z-index:40;opacity:1}
"""

# ------------ planning des coupes : de plus en plus courtes
cuts = []
t_ = 0.35
d_ = 0.55
while t_ < 6.0:
    cuts.append((t_, d_))
    t_ += d_
    d_ = max(0.1, d_ * 0.9)
CUT_END = t_

html_c = ""
js = ""
for i, (t0, d) in enumerate(cuts):
    if i in CLIPS:
        nm, ms = CLIPS[i]
        st = max(0, 0 - 0.1)
        inner = (f'<video class="clip" id="v{i}" src="assets/clips/{nm}.mp4" muted playsinline data-start="{r(t0)}" data-duration="{r(d + .05)}" '
                 f'data-media-start="{r(ms)}" data-track-index="3"></video>')
        tgt = f"#v{i}"
    else:
        nm = IMGS[i % len(IMGS)]
        inner = f'<img id="im{i}" src="assets/cut/{nm}.png" alt="" />'
        tgt = f"#im{i}"
    html_c += f'<div class="ct" id="ct{i}">{inner}</div>'
    # cadrage serré sur un détail + poussée / balayage rapide
    s0 = rs.uniform(1.5, 2.0) if i not in CLIPS else rs.uniform(1.15, 1.4)
    s1 = s0 * rs.uniform(1.1, 1.3)
    ox, oy = rs.randint(25, 75), rs.randint(25, 75)
    dx, dy = rs.uniform(-160, 160), rs.uniform(-200, 200)
    rot = rs.uniform(-5, 5)
    b0 = 3 + 7 * (d < .3)
    js += (f'tl.set("#ct{i}",{{opacity:1}},at({r(t0)}));tl.set("#ct{i}",{{opacity:0}},at({r(t0 + d)}));'
           f'tl.set("{tgt}",{{transformOrigin:"{ox}% {oy}%"}},0);'
           f'tl.fromTo("{tgt}",{{scale:{s0:.2f},x:{-dx:.0f},y:{-dy:.0f},rotation:{rot:.1f},filter:"blur({b0}px)"}},'
           f'{{scale:{s1:.2f},x:{dx:.0f},y:{dy:.0f},rotation:{-rot:.1f},filter:"blur({rs.choice([0, 0, 1])}px)",duration:{r(d + .02)},ease:"power1.inOut"}},at({r(t0)}));')

# fragments de lettres géantes qui passent à toute vitesse
frag = ""
for j, (tt, word, sz, ty, dxx) in enumerate(((1.9, "CALI", 1100, 300, -140), (3.0, "BODI", 1000, 1100, 120), (3.9, "CALIBODI", 900, 650, -260),
                                            (4.6, "CAL", 1300, 1250, 80), (5.2, "ODI", 1200, 200, -100), (5.65, "BODI", 1100, 800, 60))):
    frag += f'<div class="lt" id="lt{j}" style="top:{ty}px;font-size:{sz}px">{word}</div>'
    js += (f'tl.fromTo("#lt{j}",{{opacity:.8,x:{dxx},scale:1.0}},{{opacity:0,x:{-dxx},scale:1.25,duration:.16,ease:"power2.in",immediateRender:false}},at({tt}));')

# ------------ logo : les lettres se forment dans les fragments puis se solidifient
LG = "CALIBODI"
imgbg = f"assets/cut/{IMGS[3]}.png"
logo = (f'<div id="redbg"></div><div class="lg" id="lg1" style="background-image:url({imgbg})">{LG}</div>'
        f'<div class="lg" id="lg2">{LG}</div><div id="sweep"></div>')
js += 'tl.fromTo("#redbg",{opacity:0},{opacity:1,duration:1.3,ease:"power2.in"},at(5.7));'
js += 'tl.fromTo("#lg1",{opacity:0,scale:1.0,filter:"blur(22px)"},{opacity:1,filter:"blur(0px)",duration:1.0,ease:"power2.out"},at(6.2));'
js += 'tl.fromTo("#lg1",{backgroundPosition:"0px 0px"},{backgroundPosition:"-380px -220px",duration:1.6,ease:"none"},at(6.2));'
js += 'tl.fromTo("#lg2",{opacity:0},{opacity:1,duration:.7,ease:"power1.inOut"},at(7.0));'
js += 'tl.fromTo("#lg1,#lg2",{scaleX:.76,scaleY:.95},{scaleX:.8,scaleY:1,duration:2.0,ease:"power2.out",transformOrigin:"50% 50%"},at(6.2));'
js += 'tl.set("#sweep",{opacity:1},at(7.5));tl.fromTo("#sweep",{x:0},{x:1500,duration:.8,ease:"power2.inOut"},at(7.5));'
js += 'tl.to("#black",{opacity:0,duration:.35,ease:"none"},at(0.0));tl.to("#black",{opacity:1,duration:.5,ease:"power1.in"},at(9.0));'
js += 'tl.fromTo("#cam",{scale:1.0},{scale:1.1,duration:9.4,ease:"none"},at(0));'
t_ = 0.0
while t_ < 6.2:
    amp = 5 + 14 * min(1, t_ / 5)
    js += f'tl.to("#shake",{{x:{rs.uniform(-amp, amp):.1f},y:{rs.uniform(-amp, amp):.1f},rotation:{rs.uniform(-.7, .7):.2f},duration:.07,ease:"sine.inOut"}},at({t_:.2f}));'
    t_ += 0.07
js += 'tl.to("#shake",{x:0,y:0,rotation:0,duration:.4},at(6.25));'

s = newh(0.0, D)
rawo(s, f'<div id="shake"><div id="cam">{html_c}{frag}<div id="grade"></div><div id="grade2"></div>{logo}</div></div><div id="black"></div>', CSS, js)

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
