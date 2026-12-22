
T = {"outro": 189.4}
SFX = []
scenes = []
CHAPTERS = [38.7, 55.4, 69.4, 88.2, 94.9, 135.2, 168.5]
V = lambda n: "v10-" + n


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def sh(s, name, a, b, z0=1.0, z1=1.1, **kw):
    kw.setdefault("top", 330)
    kw.setdefault("height", 1000)
    return s.shot(V(name), a, b, z0, z1, **kw)


def seq(t0, t1, items):
    """items: [(image, fin)] enchaînés"""
    s = newh(t0, t1)
    a = t0
    for k, (name, b) in enumerate(items):
        z = (1.0, 1.12) if k % 2 == 0 else (1.12, 1.0)
        sh(s, name, a, b, z[0], z[1])
        a = b
    return s


seq(0.0, 11.3, [("h-an10", 2.8), ("e-chaines", 5.7), ("b-main", 7.7), ("j-revele", 11.3)])
seq(11.3, 23.6, [("h-m1", 14.9), ("f-marche", 17.1), ("a-cour", 20.5), ("f-cantine", 23.6)])
s = newh(23.6, 31.7); s.clip("r4", 23.6, 8.0, mstart=0.0, top=0)
seq(31.7, 44.8, [("a-larme", 33.9), ("a-miroir", 38.7), ("a-decision", 42.4), ("e-miroir-brise", 44.8)])
s = seq(44.8, 55.4, [("g-pompe", 47.1), ("a-zero", 50.9), ("d-mains", 54.2), ("e-zero-geant", 55.4)])
s.text("ZÉRO", 54.2, 130, 220, "#fff", out=55.3)
SFX.append(("thump", 54.2, -14))
seq(55.4, 69.4, [("g-calendrier", 58.9), ("g-genoux", 63.1), ("g-pompe", 64.9), ("g-croix", 67.0), ("g-vide", 69.4)])
s = newh(69.4, 77.5); s.clip("r2", 69.4, 8.0, mstart=0.0, top=0)
SFX.append(("battement-lent", 71.0, -22, 5.0))
seq(77.5, 88.2, [("a-pluie", 79.1), ("d-poing", 80.2), ("e-miroir-brise", 84.1), ("d-mains", 85.6), ("g-compte", 88.2)])
s = newh(88.2, 95.0); sh(s, "h-m6", 88.2, 89.6, 1.0, 1.06); s.clip("r5", 89.6, 5.4, mstart=0.0, top=0)
s = newh(94.9, 103.1); s.clip("r1", 95.0, 8.0, mstart=0.0, top=0)
SFX.append(("battement-lent", 99.7, -22, 4.5))
seq(103.1, 115.4, [("i-bottes", 105.6), ("i-fige", 107.0), ("b-theo", 108.4), ("j-question", 113.9), ("d-oeil", 115.4)])
seq(115.4, 126.6, [("b-assis", 118.2), ("j-parle", 121.1), ("j-revele", 123.7), ("b-pardon", 126.6)])
seq(126.6, 135.2, [("c-enfance", 131.8), ("c-masque", 135.2)])
seq(135.2, 150.4, [("h-main", 137.1), ("e-route", 140.5), ("d-larme", 143.5), ("b-main", 146.3), ("c-six-heures", 150.4)])
s = newh(150.4, 157.1); s.clip("r7", 150.4, 6.6, mstart=0.0, top=0)
s = newh(157.0, 165.1); s.clip("r3", 157.0, 8.0, mstart=0.0, top=0)
s.text("ZÉRO", 157.9, 130, 220, "#fff", out=159.0)
SFX.append(("thump", 157.9, -14))
s = seq(165.0, 168.5, [("d-epaule", 167.0), ("c-reviens", 168.5)])
s.text("REVIENS DEMAIN", 167.0, 1250 - 600, 90, Y, out=168.4)
SFX.append(("shimmer", 167.0, -18))
seq(168.5, 178.1, [("e-main", 172.9), ("e-zero-geant", 175.7), ("e-porte", 178.1)])
s = newh(178.1, 183.0)
s.wipe(178.0)
sh(s, "i-neon", 178.1, 183.0, 1.0, 1.1)
t_app = tw("l'application")
s.raw('<img id="app-ic" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:380px;top:300px;width:320px;height:320px;border-radius:70px;opacity:0" />', "",
      f'tl.fromTo("#app-ic",{{opacity:0,scale:0,rotation:-25}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(t_app - 0.1)}));tl.to("#app-ic",{{opacity:0,duration:.2,ease:"none",immediateRender:false}},at(182.9));')
SFX.append(("notification", t_app, -14))
seq(183.0, 189.4, [("j-partage", 189.4)])

s = newh(189.2, D)
s.wipe(189.15)
s.raw('<img id="o-logo" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:400px;top:520px;width:280px;height:280px;border-radius:62px;opacity:0" />', "",
      f'tl.fromTo("#o-logo",{{opacity:0,scale:0,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(T["outro"] + 0.25)}));')
s.text("CaliBodi", T["outro"] + 0.55, 850, 150, "#fff", keep=True)
s.chip("calibodi.com", T["outro"] + 0.85, 1040, "y", size=84, keep=True)
SFX.append(("shimmer", T["outro"] + 0.2, -16))

