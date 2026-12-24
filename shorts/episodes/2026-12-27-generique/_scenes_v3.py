
T = {"outro": 9.0}
SFX = []
scenes = []
CHAPTERS = []
rs = random.Random(11)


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


def vid(s, name, t, dur, mstart):
    st = max(0, s.t0 - 0.1)
    return (f'<video class="clip" id="{s.nid("m")}" src="assets/clips/{name}.mp4" muted playsinline data-start="{r(t - st)}" data-duration="{r(dur)}" '
            f'data-media-start="{r(mstart)}" data-track-index="3" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>')


SL, SW, PWD, PHT = 16, 32, 512, 780
CSS = """
#shake,#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 960px}
.glow{position:absolute;left:-300px;top:200px;width:1680px;height:1500px;background:radial-gradient(ellipse at center,rgba(249,173,1,.5) 0%,rgba(237,116,23,.22) 38%,rgba(0,0,0,0) 70%)}
#book{position:absolute;left:0;top:570px;width:1080px;height:780px}
#bk{position:absolute;left:0;top:0;width:1080px;height:780px;perspective:1500px;perspective-origin:50% 50%}
.lr{position:absolute;left:540px;top:0;width:0;height:0;transform-style:preserve-3d}
.lf{position:absolute;top:0;width:33px;height:780px;transform-origin:0 50%;transform-style:preserve-3d}
.fc{position:absolute;left:0;top:0;width:33px;height:780px;backface-visibility:hidden;-webkit-backface-visibility:hidden;background-size:512px 780px;background-repeat:no-repeat}
.bkf{transform:rotateY(180deg)}
.pgs{position:absolute;top:0;width:512px;height:780px;background-size:512px 780px;background-repeat:no-repeat}
#shR{position:absolute;left:540px;top:0;width:512px;height:780px;background:#000;opacity:0;z-index:90}
#fl,#fl2{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0;z-index:40}
"""
FL = [0.6, 1.24, 1.778, 2.229, 2.609, 2.927, 3.195, 3.42, 3.608, 3.767, 3.9, 4.012, 4.108, 4.204]
FD = [0.8, 0.672, 0.564, 0.474, 0.398, 0.335, 0.281, 0.236, 0.198, 0.167, 0.14, 0.12, 0.12, 0.12]
K = 14


def chain(k, i):
    if i == SL:
        return ""
    fx, bx = -(SW * i), -(PWD - SW * (i + 1))
    inner = (f'<div class="fc" style="background-image:url(assets/pages/r{k - 1}.png);background-position:{fx}px 0"></div>'
             f'<div class="fc bkf" style="background-image:url(assets/pages/b{k}.png);background-position:{bx}px 0"></div>' + chain(k, i + 1))
    return f'<div class="lf" id="l{k}s{i}" style="left:{0 if i == 0 else SW}px">{inner}</div>'


leaves = "".join(f'<div class="lr" id="lr{k}" style="z-index:{80 - k}">{chain(k, 0)}</div>' for k in range(1, K + 1))
base = ('<div class="pgs" style="left:28px;background-image:url(assets/pages/b0.png);z-index:0"></div>'
        f'<div class="pgs" style="left:540px;background-image:url(assets/pages/r{K}.png);z-index:1"></div>')
html = ('<div id="shake"><div id="cam"><div class="glow"></div><div id="book"><div id="bk">' + base + leaves + '<div id="shR"></div></div></div></div></div>')
END = FL[-1] + FD[-1]
js = 'tl.fromTo("#shake",{opacity:0},{opacity:1,duration:.3,ease:"none"},at(0));tl.fromTo(".glow",{opacity:.3},{opacity:1,duration:1.5,ease:"power1.inOut"},at(0));'
js += f'tl.fromTo("#cam",{{scale:1.78,x:-285,rotation:-2}},{{scale:2.3,x:-560,rotation:0,duration:{END:.2f},ease:"power1.in"}},at(0));'
t_ = 0.0
while t_ < END:
    js += f'tl.to("#shake",{{x:{rs.uniform(-7, 7):.1f},y:{rs.uniform(-6, 6):.1f},rotation:{rs.uniform(-.5, .5):.2f},duration:.11,ease:"sine.inOut"}},at({t_:.2f}));'
    t_ += 0.11
for k in range(1, K + 1):
    f, d = FL[k - 1], FD[k - 1]
    js += (f'tl.set("#lr{k}",{{zIndex:{100 + k}}},at({f}));'
           f'tl.fromTo("#l{k}s0",{{rotationY:0}},{{rotationY:-180,duration:{d},ease:"power2.inOut"}},at({f}));')
    if d > .2:
        js += (f'tl.fromTo("#shR",{{opacity:0}},{{opacity:.5,duration:{r(d / 2)},ease:"sine.out"}},at({f}));'
               f'tl.to("#shR",{{opacity:0,duration:{r(d / 2)},ease:"sine.in"}},at({r(f + d / 2)}));')
    for i in range(1, SL):
        pk = (3.8 if d > .4 else 3.0) * (0.35 + 0.65 * i / (SL - 1))
        js += (f'tl.fromTo("#l{k}s{i}",{{rotationY:0}},{{rotationY:{pk:.2f},duration:{r(d * .45)},ease:"sine.out"}},at({f}));'
               f'tl.to("#l{k}s{i}",{{rotationY:0,duration:{r(d * .55)},ease:"sine.in"}},at({r(f + d * .45)}));')
s = newh(0.0, D)
rawo(s, html, CSS, js)

fxjs = ""
t_ = 0.0
while t_ < D:
    fxjs += f'tl.set("#gr",{{backgroundPosition:"{rs.randint(0, 255)}px {rs.randint(0, 255)}px"}},{t_:.3f});'
    t_ += 0.083
fxstyle = ('#vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 45%,rgba(0,0,0,.72) 100%)}'
           '#gr{position:absolute;inset:0;background-image:url(assets/pages/grain.png);background-size:256px 256px;opacity:.55}')
open(os.path.join(EP, "compositions/fx.html"), "w").write(
    sub("fx", D, fxstyle, '        <div id="vg"></div><div id="gr"></div>', "            " + fxjs))
