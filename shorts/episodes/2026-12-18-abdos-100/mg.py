# Motion-design scenes (HTML/SVG/GSAP) used in place of footage. All times are global (seconds in the voice).
A = "#35C7FF"
RED = "#FF4D4D"
BGCSS = ('.mgbg { position: absolute; inset: 0; background: radial-gradient(circle at 50% 28%, #16405e 0%, #0a1620 62%, #05090d 100%); }'
         '.mgbg::after { content: ""; position: absolute; inset: 0; opacity: .5; background-image: linear-gradient(rgba(53,199,255,.10) 2px, transparent 2px), linear-gradient(90deg, rgba(53,199,255,.10) 2px, transparent 2px); background-size: 90px 90px; }'
         '.mgt { position: absolute; font-family: "Montserrat", sans-serif; font-weight: 900; color: #fff; letter-spacing: -.03em; line-height: 1; white-space: nowrap; text-shadow: 0 10px 30px rgba(0,0,0,.6); }'
         '.mgc { position: absolute; border-radius: 40px; background: rgba(255,255,255,.08); border: 5px solid rgba(255,255,255,.28); font-family: "Montserrat", sans-serif; font-weight: 900; color: #fff; text-align: center; }')


def pop(sid, name, html, css, t, out=None, y=0):
    js = f'tl.fromTo("#{sid}-{name}",{{scale:.4,opacity:0,y:{y}}},{{scale:1,opacity:1,y:0,duration:.34,ease:"back.out(2.2)"}},at({t}));'
    if out:
        js += f'tl.fromTo("#{sid}-{name}",{{opacity:1}},{{opacity:0,duration:.2,ease:"none",immediateRender:false}},at({out}));'
    return (html.replace("<div ", f'<div id="{sid}-{name}" ', 1), f"#{sid}-{name} {{ {css} }}", js)


def merge(*p):
    return "".join(x[0] for x in p), "".join(x[1] for x in p), "".join(x[2] for x in p)


def bg(sid):
    return (f'<div class="mgbg" id="{sid}-bg"></div>', BGCSS, "")


def muscles(sid, a, b):
    P = [pop(sid, "c1", '<div class="mgc">TES ABDOS</div>', f"left: 90px; top: 190px; width: 900px; height: 190px; line-height: 190px; font-size: 96px; background: {A}; border-color: {A}; color: #0a1620;", 6.68),
         pop(sid, "e1", '<div class="mgt">=</div>', f"left: 0; width: 1080px; text-align: center; top: 395px; font-size: 110px; color: {A};", 7.72),
         pop(sid, "c2", '<div class="mgc">PECTORAUX</div>', "left: 90px; top: 520px; width: 900px; height: 190px; line-height: 190px; font-size: 96px;", 8.03),
         pop(sid, "e2", '<div class="mgt">=</div>', f"left: 0; width: 1080px; text-align: center; top: 725px; font-size: 110px; color: {A};", 8.5),
         pop(sid, "c3", '<div class="mgc">QUADRICEPS</div>', "left: 90px; top: 850px; width: 900px; height: 190px; line-height: 190px; font-size: 96px;", 8.67)]
    P[0] = (P[0][0], P[0][1], P[0][2])
    return merge(bg(sid), *P)


def progress(sid, a, b):
    bars, css, js = "", "", ""
    hs = [120, 220, 330, 450, 580]
    for i, h in enumerate(hs):
        x = 135 + i * 170
        bars += f'<div class="mgc" id="{sid}-b{i}"></div>'
        css += f"#{sid}-b{i} {{ left: {x}px; top: {960 - h}px; width: 130px; height: {h}px; border-radius: 22px 22px 6px 6px; border: 0; background: linear-gradient(180deg, {A}, #1b6e94); opacity: 1; transform-origin: 50% 100%; }}"
        js += f'tl.fromTo("#{sid}-b{i}",{{scaleY:0}},{{scaleY:1,duration:.5,ease:"back.out(1.6)"}},at({11.71 + i * 0.42:.2f}));'
    arrow = (f'<svg id="{sid}-ar" viewBox="0 0 1080 1080" style="position:absolute;left:0;top:0;width:1080px;height:1080px;overflow:visible">'
             f'<path d="M170 800 L880 330" pathLength="1" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1" id="{sid}-arp"/>'
             f'<path d="M800 330 L890 325 L860 410" pathLength="1" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1" stroke-dashoffset="1" id="{sid}-arh"/></svg>')
    js += f'tl.to("#{sid}-arp",{{strokeDashoffset:0,duration:.6,ease:"power2.out"}},at(14.76));tl.to("#{sid}-arh",{{strokeDashoffset:0,duration:.25,ease:"power2.out"}},at(15.3));'
    P = [pop(sid, "t", f'<div class="mgc">HYPERTROPHIE</div>', f"left: 90px; top: 150px; width: 900px; height: 130px; line-height: 130px; font-size: 80px; background: {A}; border-color: {A}; color: #0a1620;", 10.69),
         pop(sid, "p1", '<div class="mgc">TENSION MÉCANIQUE</div>', "left: 50px; top: 320px; width: 760px; height: 100px; line-height: 100px; font-size: 52px; border-radius: 26px; background: rgba(10,22,32,.9);", 12.59),
         pop(sid, "p2", '<div class="mgc">+ DIFFICULTÉ</div>', "left: 50px; top: 450px; width: 520px; height: 100px; line-height: 100px; font-size: 52px; border-radius: 26px; background: rgba(10,22,32,.9);", 14.29)]
    m = merge(bg(sid), *P)
    return m[0] + bars + arrow, m[1] + css, m[2] + js


def reps(sid, a, b):
    bars, css, js = "", "", ""
    for i in range(10):
        bars += f'<div class="mgc" id="{sid}-r{i}"></div>'
        css += f"#{sid}-r{i} {{ left: {100 + i * 90}px; top: 740px; width: 70px; height: 200px; border-radius: 14px; border: 0; background: {A}; transform-origin: 50% 100%; }}"
        js += f'tl.fromTo("#{sid}-r{i}",{{scaleY:0}},{{scaleY:1,duration:.3,ease:"back.out(1.8)"}},at({17.9 + i * 0.07:.2f}));'
    js += f'tl.to(["#{sid}-r0","#{sid}-r1","#{sid}-r2","#{sid}-r3","#{sid}-r4","#{sid}-r5","#{sid}-r6","#{sid}-r7","#{sid}-r8","#{sid}-r9"],{{opacity:0,duration:.2,ease:"none"}},at(21.2));'
    cnt = f'<div class="mgt" id="{sid}-n">0</div>'
    css += f"#{sid}-n {{ left: 0; width: 1080px; text-align: center; top: 170px; font-size: 330px; color: {A}; }}"
    js += (f'const c{sid}={{v:0}};tl.fromTo("#{sid}-n",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},at(17.35));'
           f'tl.to(c{sid},{{v:100,duration:.8,ease:"power2.out",onUpdate:()=>{{document.getElementById("{sid}-n").textContent=Math.round(c{sid}.v);}}}},at(17.4));')
    P = [pop(sid, "l1", '<div class="mgt">RÉPÉTITIONS</div>', "left: 0; width: 1080px; text-align: center; top: 520px; font-size: 100px;", 17.67),
         pop(sid, "l2", '<div class="mgc">MÊME STIMULUS</div>', f"left: 120px; top: 620px; width: 840px; height: 100px; line-height: 100px; font-size: 56px; border-radius: 26px; background: {A}; border-color: {A}; color: #0a1620;", 18.84, out=21.1)]
    P2 = [pop(sid, "ne", '<div class="mgt">≠</div>', f"left: 0; width: 1080px; text-align: center; top: 640px; font-size: 300px; color: {RED};", 21.25),
          pop(sid, "pg", '<div class="mgt">PROGRESSION</div>', "left: 0; width: 1080px; text-align: center; top: 930px; font-size: 100px;", 21.5)]
    m = merge(bg(sid), *P, *P2)
    return m[0] + cnt + bars, m[1] + css, m[2] + js


def split(sid, a, b):
    up = '<svg viewBox="0 0 100 100" width="170" height="170"><rect x="8" y="60" width="20" height="32" rx="4" fill="%s"/><rect x="40" y="40" width="20" height="52" rx="4" fill="%s"/><rect x="72" y="14" width="20" height="78" rx="4" fill="%s"/></svg>' % (A, A, A)
    ring = '<svg viewBox="0 0 100 100" width="170" height="170"><circle cx="50" cy="50" r="40" fill="none" stroke="%s" stroke-width="9"/><circle cx="50" cy="50" r="18" fill="%s"/></svg>' % (A, A)
    P = [pop(sid, "t", '<div class="mgt">2 OBJECTIFS</div>', "left: 0; width: 1080px; text-align: center; top: 170px; font-size: 120px;", 24.37),
         pop(sid, "L", f'<div class="mgc"><div style="margin-top:50px">{up}</div><div style="font-size:60px;margin-top:20px">DÉVELOPPER</div><div style="font-size:40px;color:{A};margin-top:18px">HYPERTROPHIE</div></div>', "left: 45px; top: 360px; width: 470px; height: 560px;", 25.49),
         pop(sid, "R", f'<div class="mgc"><div style="margin-top:50px">{ring}</div><div style="font-size:60px;margin-top:20px">STABILISER</div><div style="font-size:40px;color:{A};margin-top:18px">FONCTION</div></div>', "left: 565px; top: 360px; width: 470px; height: 560px;", 27.81)]
    return merge(bg(sid), *P)


def torso(sid, a, b, mode, t1, lab1, t2=None, lab2=None):
    tab = "".join(f'<rect class="tb" x="{x}" y="{y}" width="62" height="70" rx="16"/>' for y in (130, 215, 300, 385) for x in (134, 204))
    obl = '<path class="ob" d="M72 150 Q104 160 126 190 L126 480 Q96 450 84 380 Q70 270 72 150 Z"/><path class="ob" transform="translate(400 0) scale(-1 1)" d="M72 150 Q104 160 126 190 L126 480 Q96 450 84 380 Q70 270 72 150 Z"/>'
    svg = (f'<svg id="{sid}-sv" viewBox="0 0 400 560" style="position:absolute;left:280px;top:290px;width:520px;height:728px">'
           f'<path d="M58 30 Q200 -8 342 30 L372 150 Q352 340 304 520 L96 520 Q48 340 28 150 Z" fill="rgba(255,255,255,.07)" stroke="rgba(255,255,255,.35)" stroke-width="5"/>'
           f'{tab}{obl}</svg>')
    css = f"#{sid}-sv .tb {{ fill: rgba(255,255,255,.16); }} #{sid}-sv .ob {{ fill: rgba(255,255,255,.12); }}"
    js = f'tl.fromTo("#{sid}-sv",{{scale:.7,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:1,duration:.4,ease:"back.out(1.8)"}},at({a + 0.1}));'
    sel = f"#{sid}-sv .tb" if mode == "tb" else f"#{sid}-sv .ob"
    js += (f'tl.to("{sel}",{{fill:"{A}",duration:.25,ease:"power2.out",stagger:{0.05 if mode == "tb" else 0.15}}},at({t1}));'
           f'tl.fromTo("{sel}",{{scale:1,transformOrigin:"50% 50%"}},{{scale:1.07,duration:.3,ease:"sine.inOut",yoyo:true,repeat:5}},at({t1 + 0.3}));')
    P = [pop(sid, "l1", f'<div class="mgc">{lab1}</div>', f"left: 120px; top: 150px; width: 840px; height: 110px; line-height: 110px; font-size: 70px; border-radius: 28px; background: {A}; border-color: {A}; color: #0a1620;", t1)]
    if lab2:
        P.append(pop(sid, "l2", f'<div class="mgt">{lab2}</div>', "left: 0; width: 1080px; text-align: center; top: 275px; font-size: 56px;", t2))
    m = merge(bg(sid), *P)
    return m[0] + svg, m[1] + css, m[2] + js


def mg500(sid, a, b):
    cnt = f'<div class="mgt" id="{sid}-n">0</div><div id="{sid}-x" style="position:absolute;left:110px;top:430px;width:860px;height:30px;background:{RED};border-radius:15px;transform:rotate(-8deg);transform-origin:0 50%"></div>'
    css = f"#{sid}-n {{ left: 0; width: 1080px; text-align: center; top: 300px; font-size: 440px; color: #fff; }}"
    js = (f'const c{sid}={{v:0}};tl.fromTo("#{sid}-n",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},at(65.2));'
          f'tl.to(c{sid},{{v:500,duration:.6,ease:"power2.out",onUpdate:()=>{{document.getElementById("{sid}-n").textContent=Math.round(c{sid}.v);}}}},at(65.25));'
          f'tl.fromTo("#{sid}-x",{{scaleX:0}},{{scaleX:1,duration:.3,ease:"power3.out"}},at(65.9));')
    P = [pop(sid, "t", '<div class="mgt">PAS BESOIN DE</div>', "left: 0; width: 1080px; text-align: center; top: 170px; font-size: 100px;", 64.47),
         pop(sid, "r", '<div class="mgt">RÉPÉTITIONS</div>', f"left: 0; width: 1080px; text-align: center; top: 760px; font-size: 110px; color: {A};", 65.6)]
    m = merge(bg(sid), *P)
    return m[0] + cnt, m[1] + css, m[2] + js


def stimulus(sid, a, b):
    bar = (f'<div class="mgc" id="{sid}-bx" style="left:90px;top:640px;width:900px;height:90px;border-radius:45px"></div>'
           f'<div id="{sid}-fl" style="position:absolute;left:100px;top:650px;width:880px;height:70px;border-radius:35px;background:{A};transform-origin:0 50%"></div>')
    js = f'tl.fromTo("#{sid}-fl",{{scaleX:0}},{{scaleX:1,duration:1.2,ease:"power2.inOut"}},at(67.97));'
    P = [pop(sid, "v", '<div class="mgt">UN VÉRITABLE</div>', "left: 0; width: 1080px; text-align: center; top: 220px; font-size: 100px;", 67.41),
         pop(sid, "s", '<div class="mgt">STIMULUS</div>', f"left: 0; width: 1080px; text-align: center; top: 380px; font-size: 170px; color: {A};", 67.97)]
    m = merge(bg(sid), *P)
    return m[0] + bar, m[1], m[2] + js


MGS = {"muscles": muscles, "progress": progress, "reps": reps, "split": split,
       "torso1": lambda s, a, b: torso(s, a, b, "tb", 29.90, "GRAND DROIT", 32.38, "LES TABLETTES"),
       "torso2": lambda s, a, b: torso(s, a, b, "ob", 35.44, "LES OBLIQUES", 37.27, "ROTATION · FLEXION LATÉRALE"),
       "mg500": mg500, "stimulus": stimulus}
