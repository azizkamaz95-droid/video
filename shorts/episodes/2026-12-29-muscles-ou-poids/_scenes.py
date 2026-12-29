
T = {}
SFX = []
scenes = []
CHAPTERS = [8.1, 16.5, 25.2, 40.6, 53.8, 69.0]


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def lclip(s, name, t, dur, mstart=0.0, top=380):
    i = s.nid("m")
    st = max(0, s.t0 - 0.1)
    s.outer.append(f'<video class="clip" id="{i}" src="assets/clips/{name}.mp4" muted playsinline data-start="{r(t - st)}" data-duration="{r(dur)}" '
                   f'data-media-start="{r(mstart)}" data-track-index="3" style="position:absolute;left:0;top:{top}px;width:1080px;height:608px;object-fit:cover"></video>')
    s.add_js(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.1,ease:"none"}},at({r(t)}));'
             f'tl.to("#{i}",{{opacity:0,duration:.08,ease:"none",immediateRender:false}},at({r(t + dur - 0.08)}));')


def cut(name, t0, t1, chips=(), texts=(), tint=False, tcol=None, z=(1.0, 1.1), wipe=False, top=250, height=1100, counter=None):
    s = newh(t0, t1)
    if wipe:
        s.wipe(t0 - 0.1)
    s.html.append(f'<img src="assets/pose/{name}.png" alt="" style="position:absolute;left:-73px;top:0;width:1227px;height:2182px;object-fit:cover;filter:blur(30px) brightness(.38) saturate(1.2)" />')
    if tint:
        s.pair(name, t0, tcol or t0 + 0.7, out=t1, top=top, height=height)
    else:
        s.shot(name, t0, t1, z[0], z[1], top=top, height=height)
    for c in chips:
        txt, tt, kind = c[0], c[1], c[2]
        size = c[3] if len(c) > 3 else 50
        s.chip(txt, tt, 1260, kind, size=size)
    for tx in texts:
        txt, tt, top_, size, col, out = tx
        s.text(txt, tt, top_, size, col, out=out)
    if counter:
        s.counter(*counter)
    return s





def bg(s, name):
    s.html.append(f'<img src="assets/pose/{name}.png" alt="" style="position:absolute;left:-73px;top:0;width:1227px;height:2182px;object-fit:cover;filter:blur(30px) brightness(.38) saturate(1.2)" />')


def seq(t0, t1, names, texts=(), chips=(), first_wipe=False, z=(1.0, 1.18)):
    """suite de plans rapides : une image par tranche égale, transition de couleur à chaque coupe"""
    n = len(names)
    d = (t1 - t0) / n
    for i, nm in enumerate(names):
        a = t0 + i * d
        b = t0 + (i + 1) * d + 0.1
        tx = [t for t in texts if a - 1e-6 <= t[1] < a + d]
        ch = [c for c in chips if a - 1e-6 <= c[1] < a + d]
        cut(nm, a, b, chips=ch, texts=tx, z=z, wipe=(first_wipe and i == 0))


# ======================= ACCROCHE (avant le générique) 0 – 8.1 : clip Flow
s = newh(0.0, 8.1)
bg(s, "A1")
lclip(s, "hook", 0.0, 8.0, mstart=0.0, top=420)
s.text("MUSCLE", 1.1, 125, 150, Y, out=2.2)
s.text("POIDS", 2.3, 125, 150, "#fff", out=3.3)
s.text("3 CHOSES", 3.5, 125, 130, Y, out=5.0)
s.chip("muscle ou poids ?", 0.4, 1260, "y")
s.chip("règle sur les calories", 5.0, 1260, "b", size=44)
s.chip("à ne jamais oublier", 6.5, 1260, "r")
SFX.append(("thump", 1.1, -13)); SFX.append(("thump", 2.3, -13)); SFX.append(("pop", 3.5, -13))

# ======================= UN : perdre du poids sans muscler 8.1 – 16.5
seq(8.1, 8.8, ["B3"], texts=[("1", 8.2, 125, 220, Y, 8.8)], first_wipe=True)
seq(8.8, 13.2, ["B3", "B2", "B1"],
    chips=[("sans musculation", 8.9, "b"), ("tu perds du muscle", 11.0, "r")])
seq(13.2, 16.5, ["B6", "B4", "B5"],
    chips=[("plus mince", 13.3, "y"), ("mais mou", 14.8, "r")])

# ======================= DEUX : le muscle dépense de l'énergie 16.5 – 25.2
seq(16.5, 17.3, ["C1"], texts=[("2", 16.6, 125, 220, Y, 17.3)], first_wipe=True)
seq(17.3, 18.9, ["C1"], chips=[("le muscle est utile", 17.4, "y")])
seq(18.9, 21.9, ["C2", "C3", "C4"], chips=[("même au repos", 19.0, "b"), ("plus que le gras", 20.2, "y")])
seq(21.9, 25.2, ["C6", "C5"], chips=[("plus de muscle", 22.0, "b"), ("plus de calories", 23.6, "y")])

# ======================= TROIS : la règle des 500 calories 25.2 – 40.6
seq(25.2, 25.9, ["D4"], texts=[("3", 25.3, 125, 220, Y, 25.9)], first_wipe=True)
seq(25.9, 28.6, ["D4", "E6"], chips=[("l'info la plus importante", 26.0, "y", 42)])
seq(28.6, 30.0, ["D1"], chips=[("ce dont ton corps a besoin", 28.8, "b", 40)])
seq(30.0, 31.7, ["D2"], chips=[("chaque jour", 30.1, "y")])
seq(31.7, 33.4, ["D3"], chips=[("jamais plus de", 31.8, "r")])
s = cut("D6", 33.4, 35.8, texts=[("500", 33.5, 140, 400, Y, None), ("CALORIES DE MOINS", 34.2, 620, 90, "#fff", None)], z=(1.0, 1.12), wipe=True)
SFX.append(("stamp", 33.6, -10))
s = cut("D3", 35.7, 38.1, texts=[("PAS PLUS !", 35.8, 140, 190, "#ED7417", None), ("500 CALORIES MAXIMUM", 36.4, 560, 74, Y, None)], z=(1.0, 1.12), wipe=False)
SFX.append(("thump", 35.9, -11))
s = cut("D5", 38.0, 40.7, texts=[("AU-DELÀ : MOINS DE MUSCLE", 38.1, 125, 72, "#ED7417", None)], chips=[("tu risques de perdre du muscle", 38.4, "r", 38)], z=(1.0, 1.12), wipe=False)
s.text("source : Murphy et Koehler, méta-analyse, 2022", 38.4, 1620, 34, "#fff", out=40.5)

# ======================= LA MÉTHODE 40.6 – 53.8
seq(40.6, 43.7, ["E4", "E5"], texts=[("2 ÉTAPES", 40.8, 125, 130, Y, 43.5)], first_wipe=True)
seq(43.7, 48.4, ["E1", "E2", "D2"], texts=[("1", 43.8, 125, 200, Y, 45.4)],
    chips=[("mange un peu moins", 44.0, "y"), ("500 calories max", 46.0, "r"), ("par jour", 47.4, "b")])
seq(48.4, 53.8, ["E3", "E6", "H6"], texts=[("2", 48.5, 125, 200, Y, 50.0)],
    chips=[("3 fois par semaine", 49.0, "y"), ("3 exercices simples", 50.6, "b"), ("chez toi", 52.5, "y")])

# ======================= LES 3 EXERCICES 53.8 – 69.0
# squat : clip sans coupe de couleur (un clip vidéo ne peut pas partager une scène avec la transition)
s = newh(53.8, 58.3)
bg(s, "F1")
lclip(s, "squat", 53.8, 4.5, mstart=0.0, top=420)
s.text("LE SQUAT", 54.0, 125, 120, Y, out=58.1)
s.chip("assieds-toi puis relève-toi", 54.6, 1260, "y", size=40)
s.chip("15 fois", 57.0, 1260, "b")
SFX.append(("pop", 54.0, -13))

s = newh(58.2, 62.3)
bg(s, "F4")
lclip(s, "pompes", 58.2, 4.1, mstart=0.0, top=420)
s.text("LES POMPES", 58.4, 125, 120, Y, out=62.1)
s.chip("mains sur la chaise", 59.2, 1260, "y")
s.chip("10 à 15 fois", 61.0, 1260, "b")
SFX.append(("pop", 58.4, -13))

s = cut("PL", 62.2, 66.6, texts=[("LA PLANCHE", 62.4, 125, 120, Y, 66.4)], chips=[("coudes au sol", 63.0, "y"), ("corps bien droit", 64.4, "b")], z=(1.0, 1.1), wipe=True)
s.counter(62.9, 65.9, 0, 30, 1085, 170, Y, " s", None)
SFX.append(("pop", 62.4, -13))
seq(66.5, 69.0, ["G4", "G5", "G6"], texts=[("3 SÉRIES", 66.6, 125, 130, Y, 68.9)], chips=[("de chaque exercice", 67.6, "b")])

# ======================= TRÈS MINCE 69.0 – 73.8
seq(69.0, 73.8, ["H1", "H4", "H3", "H2"], texts=[("TRÈS MINCE ?", 69.2, 125, 120, Y, 72.0)], chips=[("commence par le muscle", 70.8, "y"), ("sans réduire ce que tu manges", 72.3, "b", 38)], first_wipe=True)

# ======================= LA BALANCE PEUT MENTIR 73.8 – 82.2
seq(73.8, 75.9, ["I1"], texts=[("LA BALANCE ?", 73.9, 125, 120, "#ED7417", 75.7)], chips=[("pas seulement la balance", 74.4, "y", 42)], first_wipe=True)
seq(75.9, 77.8, ["I2"], chips=[("même poids", 76.2, "b"), ("moins de gras", 77.0, "y")])
# clip balance -> miroir (sans coupe de couleur)
s = newh(77.7, 82.3)
bg(s, "I3")
lclip(s, "miroir", 77.7, 4.6, mstart=0.0, top=420)
s.text("TON MIROIR", 79.9, 125, 120, Y, out=82.1)
s.chip("plus de muscle", 78.3, 1260, "y")
s.chip("ton miroir", 80.0, 1260, "y")
s.chip("tes vêtements", 81.1, 1260, "b")
SFX.append(("pop", 79.9, -13))

# ======================= LA FIN 82.2 – fin
seq(82.2, 83.6, ["J1"], chips=[("ton programme", 82.4, "y")], first_wipe=True)
cut("J3", 83.5, D, texts=[("CALIBODI", 84.0, 125, 150, Y, None)], chips=[("calibodi.com", 84.4, "b")], z=(1.0, 1.12), wipe=False)
SFX.append(("pop", 83.5, -13))

# whoosh moins fort : beaucoup de coupes
SFX[:] = [(n, t, (-15 if n == "whoosh" else v)) for (n, t, v) in SFX]
