
T = {"outro": 9.0}
SFX = []
scenes = []
CHAPTERS = []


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


LAY = {0: [(20, 20, 460, 380), (20, 420, 222, 320), (258, 420, 222, 320)],
       1: [(20, 20, 222, 350), (258, 20, 222, 350), (20, 390, 460, 350)],
       2: [(20, 20, 460, 230), (20, 270, 460, 230), (20, 520, 460, 220)],
       3: [(20, 20, 460, 720)]}


def page(lay, imgs, side):
    out = ""
    for (x, y, w, h), n in zip(LAY[lay], imgs):
        out += f'<div class="pn" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="assets/pose/{n}.png" alt="" /></div>'
    out += f'<div class="{"spine-r" if side == "r" else "spine-l"}"></div>'
    return out


PAGES = [  # (avant = page de droite, dos = page de gauche après le tour)
    ((0, ["v14-n1-gains", "v15-m-bras", "v14-n1-os"]), (1, ["v14-n1-epaules", "v14-n1-vtaper", "v15-m-dos"])),
    ((2, ["v15-o-feu", "v14-n2-reaction", "v15-m-pecs"]), (0, ["v14-n1-ressort", "v15-m-abdos", "v14-n2-trois"])),
    ((1, ["v15-f-aube", "v14-n4-bras", "v14-n1-biceps"]), (3, ["v14-n2-rival"])),
    ((0, ["v15-m-epaules", "v15-o-or", "v15-m-avantbras"]), (2, ["v14-n2-sablier", "v15-f-orage", "v14-n3-disques"])),
    ((1, ["v15-f-lignes", "v14-n3-plan", "v15-m-bras"]), (0, ["v14-n2-fleche", "v14-n1-gains", "v15-f-flash"])),
    ((2, ["v15-o-rouge", "v14-n1-vtaper", "v15-f-fumee"]), (1, ["v15-m-pecs", "v14-n4-reservoir", "v14-n2-reaction"])),
    ((3, ["v14-n1-ressort"]), (0, ["v15-o-reflet", "v15-d-barre", "v15-d-grip"])),
]
F = [2.2, 2.75, 3.2, 3.6, 3.95, 4.25, 4.5]
FD = [.5, .45, .4, .35, .3, .28, .28]

CSS = """
#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 960px}
.glow{position:absolute;left:-250px;top:260px;width:1580px;height:1400px;background:radial-gradient(ellipse at center,rgba(249,173,1,.6) 0%,rgba(237,116,23,.3) 35%,rgba(0,0,0,0) 70%)}
#book{position:absolute;left:0;top:560px;width:1080px;height:760px;perspective:2600px}
#bk{position:absolute;left:0;top:0;width:1080px;height:760px}
.leaf{position:absolute;left:540px;top:0;width:500px;height:760px;transform-origin:0 50%;transform-style:preserve-3d}
.face{position:absolute;left:0;top:0;width:500px;height:760px;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden}
.back{transform:rotateY(180deg)}
.paper{background-color:#f1e6cb;background-image:radial-gradient(rgba(0,0,0,.12) 1.2px,transparent 1.7px);background-size:9px 9px}
.pn{position:absolute;border:5px solid #111;overflow:hidden;background:#000;box-shadow:4px 4px 0 rgba(0,0,0,.4)}
.pn img{width:100%;height:100%;object-fit:cover;display:block}
.spine-r{position:absolute;left:0;top:0;bottom:0;width:70px;background:linear-gradient(90deg,rgba(0,0,0,.5),rgba(0,0,0,0))}
.spine-l{position:absolute;right:0;top:0;bottom:0;width:70px;background:linear-gradient(270deg,rgba(0,0,0,.5),rgba(0,0,0,0))}
.fsh{position:absolute;left:0;top:0;width:500px;height:760px;background:#000;opacity:0}
.cov{background:radial-gradient(ellipse at 50% 35%,#2a1c08,#0b0906 70%);border:10px solid #F9AD01;box-sizing:border-box}
.ttl{position:absolute;left:0;width:500px;text-align:center;font-family:Montserrat,sans-serif;font-weight:900;text-transform:uppercase}
#fl,#fl2{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0;z-index:40}
.frm{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:25;box-shadow:inset 0 0 0 26px #f1e6cb,inset 0 0 0 34px #111;pointer-events:none}
"""


def leaves_html():
    h = ""
    cover_front = ('<div class="face cov"><div class="ttl" style="top:48px;font-size:76px;color:#F9AD01;letter-spacing:-.02em">CALIBODI</div>'
                   '<div class="pn" style="left:40px;top:170px;width:420px;height:430px;border-color:#F9AD01"><img src="assets/pose/v14-n1-vtaper.png" alt="" /></div>'
                   '<div class="ttl" style="top:640px;font-size:50px;color:#fff;letter-spacing:.22em">CALIX</div></div>')
    cover_back = ('<div class="face back cov"><img src="assets/brand/icon-512.png" alt="" style="position:absolute;left:130px;top:230px;width:240px;height:240px;border-radius:54px" />'
                  '<div class="ttl" style="top:520px;font-size:38px;color:#F9AD01;letter-spacing:.12em">LA SÉRIE</div><div class="spine-l"></div></div>')
    h += f'<div class="leaf" id="lf0" style="z-index:60">{cover_front}{cover_back}<div class="fsh" id="sa0"></div></div>'
    for k, (fr, bk) in enumerate(PAGES, start=1):
        h += (f'<div class="leaf" id="lf{k}" style="z-index:{50 - k}">'
              f'<div class="face paper">{page(fr[0], fr[1], "r")}<div class="fsh" id="sa{k}"></div></div>'
              f'<div class="face back paper">{page(bk[0], bk[1], "l")}<div class="fsh" id="sb{k}"></div></div></div>')
    h += f'<div class="leaf" id="lfb" style="z-index:1"><div class="face paper">{page(3, ["v14-n1-vtaper"], "r")}</div></div>'
    return h


# ---------- scène 1 : le livre (0 – 5.8)
s = newh(0.0, 5.8)
html = ('<div id="cam"><div class="glow"></div><div id="book"><div id="bk">' + leaves_html() + '</div></div></div><div id="fl"></div>')
js = ('tl.fromTo("#cam",{opacity:0},{opacity:1,duration:.5,ease:"none"},at(0));'
      'tl.fromTo(".glow",{opacity:.35},{opacity:1,duration:1.6,ease:"power1.inOut"},at(0));'
      'tl.fromTo("#cam",{scale:1.55},{scale:1.3,duration:1.0,ease:"none"},at(0));'
      'tl.set("#lf0",{zIndex:100},at(1.0));'
      'tl.fromTo("#lf0",{rotationY:0},{rotationY:-180,duration:.9,ease:"power2.inOut"},at(1.0));'
      'tl.fromTo("#sa0",{opacity:0},{opacity:.6,duration:.45,ease:"none"},at(1.0));'
      'tl.fromTo("#bk",{x:-250},{x:0,duration:.9,ease:"power2.inOut"},at(1.0));'
      'tl.fromTo("#cam",{scale:1.3},{scale:1.04,duration:.9,ease:"power2.inOut",immediateRender:false},at(1.0));'
      'tl.fromTo("#cam",{scale:1.04},{scale:1.13,duration:2.9,ease:"none",immediateRender:false},at(1.9));'
      'tl.fromTo("#cam",{scale:1.13,x:0},{scale:2.3,x:-575,duration:.75,ease:"power3.in",immediateRender:false},at(4.8));')
for k in range(1, 8):
    f, d = F[k - 1], FD[k - 1]
    js += (f'tl.set("#lf{k}",{{zIndex:{100 + k}}},at({f}));'
           f'tl.fromTo("#lf{k}",{{rotationY:0}},{{rotationY:-180,duration:{d},ease:"power2.inOut"}},at({f}));'
           f'tl.fromTo("#sa{k}",{{opacity:0}},{{opacity:.6,duration:{r(d / 2)},ease:"none"}},at({f}));'
           f'tl.fromTo("#sb{k}",{{opacity:.6}},{{opacity:0,duration:{r(d / 2)},ease:"none"}},at({r(f + d / 2)}));')
    SFX.append(("whoosh", f, -17))
js += 'tl.fromTo("#fl",{opacity:0},{opacity:1,duration:.3,ease:"power2.in"},at(5.5));'
rawo(s, html, CSS, js)
SFX.append(("whoosh_in", 0.9, -15))
SFX.append(("impact-montee", 4.2, -14))

# ---------- scènes 2–4 : les clips dans des cases (5.9 – 9.2)
for k, (name, t0, ms) in enumerate((("m2", 5.9, 3.0), ("m3", 7.0, 3.8), ("m1", 8.1, 3.3))):
    s = newh(t0, t0 + 1.1)
    rawo(s, vid(s, name, t0, 1.1, ms) + '<div class="frm"></div><div id="fl2"></div>', CSS,
         f'tl.fromTo("#fl2",{{opacity:1}},{{opacity:0,duration:.3,ease:"power2.out"}},at({t0}));')
    SFX.append(("thump", t0, -13))

# ---------- scène 5 : le logo (9.2 – fin)
s = newh(9.2, D)
rawo(s, ('<div id="cam"><img src="assets/pose/v15-f-flash.png" alt="" style="position:absolute;left:-60px;top:260px;width:1200px;height:1200px;object-fit:cover;opacity:.55" />'
         '<img id="lg" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:390px;top:640px;width:300px;height:300px;border-radius:66px;opacity:0" />'
         '<div class="ttl" id="lt" style="left:40px;width:1000px;top:980px;font-size:150px;color:#fff;-webkit-text-stroke:14px #000;paint-order:stroke fill;text-transform:none;opacity:0">CaliBodi</div>'
         '<div class="ttl" id="lc" style="left:40px;width:1000px;top:1160px;font-size:66px;color:#fff;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-transform:none;opacity:0">calibodi.com</div></div><div id="fl2"></div>'), CSS,
     'tl.fromTo("#fl2",{opacity:1},{opacity:0,duration:.35,ease:"power2.out"},at(9.2));'
     'tl.fromTo("#lg",{opacity:0,scale:0,rotation:-30},{opacity:1,scale:1,rotation:0,duration:.5,ease:"back.out(2.4)"},at(9.45));'
     'tl.fromTo("#lt",{opacity:0,scale:1.6},{opacity:1,scale:1,duration:.4,ease:"power3.out"},at(9.8));'
     'tl.fromTo("#lc",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power2.out"},at(10.2));')
SFX.append(("thump", 9.25, -12))
SFX.append(("shimmer", 9.5, -14))
